"""Extractor multimodal e incremental de fuentes locales (00_fuentes/).

Soporta:
- PDF (pymupdf): texto con marcadores `--- PÁGINA N ---` + detección automática de
  páginas escaneadas, con imágenes densas o fórmulas fragmentadas -> PNG en 00_fuentes_img/
- DOCX (python-docx): párrafos y tablas en orden de lectura + aviso de fórmulas OMML/imágenes
- PPTX (python-pptx): diapositivas con marcadores `--- DIAPOSITIVA N ---`, tablas y notas
- Imágenes (.png/.jpg/.jpeg/.webp/.bmp/.tif): copia a 00_fuentes_img/ + stub de inspección visual
- TXT / MD: normalización UTF-8

Mantiene `01_plan/estado.json` (hashes SHA-256) y `01_plan/fuentes_manifest.json`
para trazabilidad y actualizaciones incrementales (`/06-actualizar`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from common import configure_utf8_stdio, resolve_subject_dir

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
TEXT_EXTS = {".txt", ".md", ".markdown"}
SUPPORTED_EXTS = {".pdf", ".docx", ".pptx"} | IMAGE_EXTS | TEXT_EXTS


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def discover_sources(subject_dir: Path) -> dict[str, dict[str, Any]]:
    """Lista todos los archivos fuente en bibliografia/ y examenes/."""
    sources_root = subject_dir / "00_fuentes"
    found: dict[str, dict[str, Any]] = {}
    for branch in ("bibliografia", "examenes"):
        branch_dir = sources_root / branch
        if not branch_dir.is_dir():
            continue
        for file_path in sorted(branch_dir.rglob("*")):
            if not file_path.is_file():
                continue
            if file_path.name == ".gitkeep" or file_path.name.startswith("."):
                continue
            rel = file_path.relative_to(sources_root).as_posix()
            stat = file_path.stat()
            found[rel] = {
                "rel_path": rel,
                "branch": branch,
                "abs_path": file_path,
                "ext": file_path.suffix.lower(),
                "size_bytes": stat.st_size,
                "mtime": int(stat.st_mtime),
                "sha256": sha256_file(file_path),
            }
    return found


def load_estado(subject_dir: Path) -> dict[str, Any]:
    estado_path = subject_dir / "01_plan" / "estado.json"
    if estado_path.is_file():
        try:
            return json.loads(estado_path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {
        "schema_version": 1,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "updated_at": None,
        "has_exams": False,
        "files": {},
    }


def compute_diff(
    current: dict[str, dict[str, Any]],
    previous_files: dict[str, dict[str, Any]],
    subject_dir: Path,
) -> dict[str, list[str]]:
    added: list[str] = []
    modified: list[str] = []
    removed: list[str] = []
    unchanged: list[str] = []

    for rel, info in current.items():
        prev = previous_files.get(rel)
        if prev is None:
            added.append(rel)
        else:
            out_txt = prev.get("txt_rel")
            out_exists = bool(out_txt and (subject_dir / out_txt).is_file())
            if prev.get("sha256") != info["sha256"] or not out_exists:
                modified.append(rel)
            else:
                unchanged.append(rel)

    for rel in sorted(previous_files.keys()):
        if rel not in current:
            removed.append(rel)

    return {
        "added": sorted(added),
        "modified": sorted(modified),
        "removed": sorted(removed),
        "unchanged": sorted(unchanged),
    }


def _page_needs_vision(page: Any, text: str) -> tuple[bool, list[str]]:
    """Evalúa heurísticas de calidad de extracción para detectar escaneos o fórmulas rotas."""
    reasons: list[str] = []
    non_ws = len(re.sub(r"\s+", "", text))
    if non_ws < 80:
        reasons.append(f"texto escaso ({non_ws} chars)")

    bad_chars = sum(1 for ch in text if ch == "\ufffd" or 0xE000 <= ord(ch) <= 0xF8FF)
    if non_ws > 0 and (bad_chars / non_ws) > 0.02:
        reasons.append(f"caracteres corruptos/PUA ({bad_chars})")

    # Cobertura de imágenes raster embebidas
    page_area = max(page.rect.width * page.rect.height, 1.0)
    img_area = 0.0
    try:
        for img_info in page.get_image_info(xrefs=False):
            bbox = img_info.get("bbox")
            if bbox and len(bbox) == 4:
                w = max(0.0, bbox[2] - bbox[0])
                h = max(0.0, bbox[3] - bbox[1])
                img_area += w * h
    except Exception:
        pass
    if (img_area / page_area) > 0.45:
        reasons.append(f"imagen dominante ({int(min(img_area / page_area, 1.0) * 100)}%)")

    # Fragmentación matemática (muchas líneas de 1-2 caracteres)
    non_empty_lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if len(non_empty_lines) >= 15:
        tiny_lines = sum(1 for ln in non_empty_lines if len(ln) <= 2)
        if (tiny_lines / len(non_empty_lines)) > 0.45:
            reasons.append("fórmulas o columnas muy fragmentadas")

    return bool(reasons), reasons


def extract_pdf(
    src_path: Path,
    txt_out: Path,
    img_dir: Path,
    rel_stem_clean: str,
    subject_dir: Path,
) -> dict[str, Any]:
    import pymupdf

    doc = pymupdf.open(src_path)
    page_count = len(doc)
    parts: list[str] = [
        f"# Fuente: {src_path.name}",
        f"# Páginas totales: {page_count}",
        "",
    ]
    visual_pages: list[dict[str, Any]] = []

    for idx in range(page_count):
        page_num = idx + 1
        page = doc[idx]
        text = page.get_text("text") or ""
        needs_vision, reasons = _page_needs_vision(page, text)

        parts.append(f"--- PÁGINA {page_num} ---")
        if needs_vision:
            img_out = img_dir / f"{rel_stem_clean}_p{page_num:03d}.png"
            img_out.parent.mkdir(parents=True, exist_ok=True)
            pix = page.get_pixmap(dpi=180)
            pix.save(str(img_out))
            img_rel = img_out.relative_to(subject_dir).as_posix()
            reason_str = "; ".join(reasons)
            parts.append(
                f"[⚠️ PÁGINA {page_num} REQUIERE INSPECCIÓN VISUAL ({reason_str}): ver {img_rel}]"
            )
            visual_pages.append(
                {
                    "page": page_num,
                    "image": img_rel,
                    "reasons": reasons,
                }
            )
        if text.strip():
            parts.append(text.strip())
        parts.append("")

    doc.close()
    txt_out.parent.mkdir(parents=True, exist_ok=True)
    txt_out.write_text("\n".join(parts), encoding="utf-8")
    return {
        "pages": page_count,
        "visual_pages": visual_pages,
        "notes": [],
    }


def _iter_docx_blocks(doc: Any):
    """Itera párrafos y tablas de un DOCX en orden exacto de lectura."""
    from docx.oxml.table import CT_Tbl
    from docx.oxml.text.paragraph import CT_P
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    parent_elm = doc.element.body
    for child in parent_elm.iterchildren():
        if isinstance(child, CT_P):
            yield Paragraph(child, doc)
        elif isinstance(child, CT_Tbl):
            yield Table(child, doc)


def extract_docx(src_path: Path, txt_out: Path) -> dict[str, Any]:
    import docx

    doc = docx.Document(str(src_path))
    parts: list[str] = [f"# Fuente: {src_path.name}", ""]
    notes: list[str] = []

    xml_str = doc.element.xml
    math_count = xml_str.count("oMath")
    img_count = xml_str.count("<w:drawing>") + xml_str.count("<v:imagedata")
    if math_count:
        notes.append(f"Contiene {math_count} bloque(s) de ecuaciones OMML (revisar fidelidad).")
    if img_count:
        notes.append(f"Contiene {img_count} imagen(es) incrustada(s).")

    if notes:
        for n in notes:
            parts.append(f"[⚠️ NOTA DOCX: {n}]")
        parts.append("")

    for block in _iter_docx_blocks(doc):
        if hasattr(block, "text") and not hasattr(block, "rows"):
            txt = block.text.strip()
            if txt:
                style_name = (block.style.name or "").lower() if block.style else ""
                if style_name.startswith("heading"):
                    lvl = re.sub(r"[^0-9]", "", style_name) or "2"
                    hashes = "#" * min(max(int(lvl), 1), 6)
                    parts.append(f"{hashes} {txt}")
                else:
                    parts.append(txt)
        elif hasattr(block, "rows"):
            rows_data: list[list[str]] = []
            for row in block.rows:
                rows_data.append(
                    [" ".join(cell.text.split()).replace("|", "\\|") for cell in row.cells]
                )
            if rows_data:
                cols = max(len(r) for r in rows_data)
                header = rows_data[0] + [""] * (cols - len(rows_data[0]))
                parts.append("")
                parts.append("| " + " | ".join(header) + " |")
                parts.append("| " + " | ".join(["---"] * cols) + " |")
                for r in rows_data[1:]:
                    padded = r + [""] * (cols - len(r))
                    parts.append("| " + " | ".join(padded) + " |")
                parts.append("")

    txt_out.parent.mkdir(parents=True, exist_ok=True)
    txt_out.write_text("\n".join(parts) + "\n", encoding="utf-8")
    return {"pages": None, "visual_pages": [], "notes": notes}


def extract_pptx(src_path: Path, txt_out: Path) -> dict[str, Any]:
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE

    prs = Presentation(str(src_path))
    parts: list[str] = [
        f"# Fuente: {src_path.name}",
        f"# Diapositivas totales: {len(prs.slides)}",
        "",
    ]
    notes: list[str] = []

    for idx, slide in enumerate(prs.slides, start=1):
        parts.append(f"--- DIAPOSITIVA {idx} ---")
        has_visual = False
        for shape in slide.shapes:
            if shape.shape_type in (MSO_SHAPE_TYPE.PICTURE, MSO_SHAPE_TYPE.CHART):
                has_visual = True
            if shape.has_text_frame:
                txt = shape.text_frame.text.strip()
                if txt:
                    parts.append(txt)
            if shape.has_table:
                tbl = shape.table
                rows_data = [
                    [" ".join(c.text.split()).replace("|", "\\|") for c in row.cells]
                    for row in tbl.rows
                ]
                if rows_data:
                    cols = max(len(r) for r in rows_data)
                    header = rows_data[0] + [""] * (cols - len(rows_data[0]))
                    parts.append("")
                    parts.append("| " + " | ".join(header) + " |")
                    parts.append("| " + " | ".join(["---"] * cols) + " |")
                    for r in rows_data[1:]:
                        padded = r + [""] * (cols - len(r))
                        parts.append("| " + " | ".join(padded) + " |")
                    parts.append("")
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            note_txt = slide.notes_slide.notes_text_frame.text.strip()
            if note_txt:
                parts.append(f"[Notas del presentador]: {note_txt}")
        if has_visual:
            parts.append(
                f"[⚠️ DIAPOSITIVA {idx} CONTIENE IMÁGENES/GRÁFICOS — verificar si aportan diagramas clave]"
            )
            notes.append(f"Diapositiva {idx} contiene imagen/gráfico.")
        parts.append("")

    txt_out.parent.mkdir(parents=True, exist_ok=True)
    txt_out.write_text("\n".join(parts), encoding="utf-8")
    return {"pages": len(prs.slides), "visual_pages": [], "notes": notes}


def extract_image(
    src_path: Path,
    txt_out: Path,
    img_out: Path,
    subject_dir: Path,
) -> dict[str, Any]:
    img_out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_path, img_out)
    img_rel = img_out.relative_to(subject_dir).as_posix()
    txt_out.parent.mkdir(parents=True, exist_ok=True)
    txt_out.write_text(
        f"# Fuente visual: {src_path.name}\n\n"
        f"[📷 IMAGEN ORIGINAL — INSPECCIONAR CON VISIÓN MULTIMODAL: ver {img_rel}]\n",
        encoding="utf-8",
    )
    return {
        "pages": 1,
        "visual_pages": [
            {
                "page": 1,
                "image": img_rel,
                "reasons": ["imagen directa (foto/escaneo)"],
            }
        ],
        "notes": [],
    }


def extract_text_file(src_path: Path, txt_out: Path) -> dict[str, Any]:
    try:
        content = src_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        content = src_path.read_text(encoding="latin-1", errors="replace")
    txt_out.parent.mkdir(parents=True, exist_ok=True)
    txt_out.write_text(
        f"# Fuente: {src_path.name}\n\n{content.strip()}\n",
        encoding="utf-8",
    )
    return {"pages": None, "visual_pages": [], "notes": []}


def remove_stale_outputs(prev_entry: dict[str, Any], subject_dir: Path) -> None:
    txt_rel = prev_entry.get("txt_rel")
    if txt_rel:
        p = subject_dir / txt_rel
        if p.is_file():
            p.unlink()
    for vp in prev_entry.get("visual_pages", []):
        img_rel = vp.get("image")
        if img_rel:
            p = subject_dir / img_rel
            if p.is_file():
                p.unlink()


def run_extraction(
    subject_dir: Path,
    force: bool = False,
    diff_only: bool = False,
    as_json: bool = False,
) -> int:
    current = discover_sources(subject_dir)
    estado = load_estado(subject_dir)
    prev_files: dict[str, dict[str, Any]] = estado.get("files", {})

    diff = compute_diff(current, prev_files, subject_dir)
    if force:
        diff["modified"] = sorted(set(diff["modified"]) | set(diff["unchanged"]))
        diff["unchanged"] = []

    if diff_only:
        payload = {
            "subject": subject_dir.name,
            "has_exams": any(v["branch"] == "examenes" for v in current.values()),
            "diff": diff,
        }
        if as_json:
            print(json.dumps(payload, indent=2, ensure_ascii=False))
        else:
            print(f"=== Diff de fuentes: {subject_dir.name} ===")
            print(f"  Agregados  ({len(diff['added'])}): {diff['added']}")
            print(f"  Modificados({len(diff['modified'])}): {diff['modified']}")
            print(f"  Eliminados ({len(diff['removed'])}): {diff['removed']}")
            print(f"  Sin cambios({len(diff['unchanged'])})")
        return 0

    txt_root = subject_dir / "00_fuentes_txt"
    img_root = subject_dir / "00_fuentes_img"
    txt_root.mkdir(parents=True, exist_ok=True)
    img_root.mkdir(parents=True, exist_ok=True)

    # 1. Limpiar outputs obsoletos de archivos eliminados o modificados
    for rel in diff["removed"] + diff["modified"]:
        if rel in prev_files:
            remove_stale_outputs(prev_files[rel], subject_dir)

    new_files_state: dict[str, dict[str, Any]] = {}
    for rel in diff["unchanged"]:
        new_files_state[rel] = prev_files[rel]

    to_process = sorted(diff["added"] + diff["modified"])
    errors: list[str] = []

    for rel in to_process:
        info = current[rel]
        src_path: Path = info["abs_path"]
        ext: str = info["ext"]
        rel_path_obj = Path(rel)
        txt_out = txt_root / rel_path_obj.with_suffix(".txt")
        img_branch_dir = img_root / rel_path_obj.parent

        try:
            if ext == ".pdf":
                meta = extract_pdf(
                    src_path, txt_out, img_branch_dir, rel_path_obj.stem, subject_dir
                )
            elif ext == ".docx":
                meta = extract_docx(src_path, txt_out)
            elif ext == ".pptx":
                meta = extract_pptx(src_path, txt_out)
            elif ext in IMAGE_EXTS:
                img_out = img_root / rel_path_obj
                meta = extract_image(src_path, txt_out, img_out, subject_dir)
            elif ext in TEXT_EXTS:
                meta = extract_text_file(src_path, txt_out)
            else:
                txt_out.parent.mkdir(parents=True, exist_ok=True)
                txt_out.write_text(
                    f"# Fuente no soportada automáticamente: {src_path.name} ({ext})\n",
                    encoding="utf-8",
                )
                meta = {
                    "pages": None,
                    "visual_pages": [],
                    "notes": [f"Extensión '{ext}' no soportada automáticamente."],
                }
        except Exception as exc:
            errors.append(f"{rel}: {exc}")
            continue

        new_files_state[rel] = {
            "branch": info["branch"],
            "ext": ext,
            "size_bytes": info["size_bytes"],
            "mtime": info["mtime"],
            "sha256": info["sha256"],
            "txt_rel": txt_out.relative_to(subject_dir).as_posix(),
            "pages": meta["pages"],
            "visual_pages": meta["visual_pages"],
            "notes": meta["notes"],
            "extracted_at": datetime.now().isoformat(timespec="seconds"),
        }

    has_exams = any(v["branch"] == "examenes" for v in new_files_state.values())
    now_iso = datetime.now().isoformat(timespec="seconds")

    estado["updated_at"] = now_iso
    estado["has_exams"] = has_exams
    estado["files"] = dict(sorted(new_files_state.items()))

    plan_dir = subject_dir / "01_plan"
    plan_dir.mkdir(parents=True, exist_ok=True)
    (plan_dir / "estado.json").write_text(
        json.dumps(estado, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # Manifiesto compacto orientado al agente
    manifest = {
        "updated_at": now_iso,
        "subject_dir": subject_dir.name,
        "has_exams": has_exams,
        "delta": diff,
        "bibliografia": [],
        "examenes": [],
        "visual_inspection_queue": [],
    }
    for rel, entry in sorted(new_files_state.items()):
        summary = {
            "source": rel,
            "txt": entry["txt_rel"],
            "pages": entry["pages"],
            "visual_pages_count": len(entry.get("visual_pages", [])),
            "notes": entry.get("notes", []),
        }
        manifest[entry["branch"]].append(summary)
        for vp in entry.get("visual_pages", []):
            manifest["visual_inspection_queue"].append(
                {
                    "source": rel,
                    "branch": entry["branch"],
                    "page": vp["page"],
                    "image": vp["image"],
                    "reasons": vp["reasons"],
                }
            )

    (plan_dir / "fuentes_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    if as_json:
        print(json.dumps(manifest, indent=2, ensure_ascii=False))
    else:
        print(f"=== Extracción completada: {subject_dir.name} ===")
        print(
            f"  Procesados: {len(to_process)} | Sin cambios: {len(diff['unchanged'])} | Eliminados: {len(diff['removed'])}"
        )
        print(
            f"  Bibliografía: {len(manifest['bibliografia'])} archivo(s) | Exámenes: {len(manifest['examenes'])} archivo(s)"
        )
        print(
            f"  Páginas/imágenes para inspección visual: {len(manifest['visual_inspection_queue'])}"
        )
        if errors:
            print("  ERRORES:", file=sys.stderr)
            for err in errors:
                print(f"    - {err}", file=sys.stderr)

    return 1 if errors else 0


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Extrae texto e imágenes de inspección desde 00_fuentes/ de forma incremental."
    )
    parser.add_argument("subject", help="Ruta o slug de la materia (ej. materias/01_analisis).")
    parser.add_argument(
        "--force", action="store_true", help="Re-extrae todos los archivos ignorando caché."
    )
    parser.add_argument(
        "--diff",
        action="store_true",
        help="Solo informa archivos agregados/modificados/eliminados sin escribir cambios.",
    )
    parser.add_argument("--json", action="store_true", help="Emite salida en formato JSON.")
    args = parser.parse_args()

    try:
        subject_dir = resolve_subject_dir(args.subject)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    return run_extraction(subject_dir, force=args.force, diff_only=args.diff, as_json=args.json)


if __name__ == "__main__":
    raise SystemExit(main())
