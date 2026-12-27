"""Validador determinista de referencias cruzadas, SVGs, LaTeX y estructura."""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

from common import (
    FIG_ANCHOR_RE,
    FORMULA_CLOSE_RE,
    FORMULA_OPEN_RE,
    GENERIC_ANCHOR_RE,
    HEADING_ANCHOR_RE,
    IMAGE_RE,
    INTERNAL_LINK_RE,
    SOURCE_LINE_RE,
    configure_utf8_stdio,
    is_valid_anchor_id,
    iter_content_markdown_files,
    resolve_subject_dir,
    strip_fenced_code_preserve_lines,
)


def validate_svg_file(svg_path: Path) -> tuple[list[str], list[str]]:
    """Valida que un SVG sea XML válido, tenga viewBox positivo y fuentes legibles."""
    errors: list[str] = []
    warnings: list[str] = []
    try:
        tree = ET.parse(svg_path)
        root = tree.getroot()
    except Exception as exc:
        return [f"SVG inválido XML ({svg_path.name}): {exc}"], warnings

    tag_local = root.tag.split("}")[-1].lower()
    if tag_local != "svg":
        errors.append(f"{svg_path.name}: el elemento raíz no es <svg> (encontrado: {tag_local}).")
        return errors, warnings

    viewbox = root.attrib.get("viewBox") or root.attrib.get("viewbox")
    vb_w = 0.0
    if not viewbox:
        errors.append(f"{svg_path.name}: falta el atributo obligatorio 'viewBox'.")
    else:
        nums = re.findall(r"[-+]?(?:\d+\.?\d*|\.\d+)", viewbox)
        if len(nums) != 4:
            errors.append(f"{svg_path.name}: viewBox mal formado ('{viewbox}').")
        else:
            vb_w, vb_h = float(nums[2]), float(nums[3])
            if vb_w <= 0 or vb_h <= 0:
                errors.append(f"{svg_path.name}: viewBox tiene dimensiones <= 0 ('{viewbox}').")

    # Advertir sobre tipografías diminutas
    if vb_w > 0:
        for elem in root.iter():
            local = elem.tag.split("}")[-1].lower()
            if local == "text":
                fs_raw = elem.attrib.get("font-size", "")
                if not fs_raw and "style" in elem.attrib:
                    m = re.search(r"font-size\s*:\s*([0-9.]+)", elem.attrib["style"])
                    if m:
                        fs_raw = m.group(1)
                m_num = re.match(r"^\s*([0-9.]+)", fs_raw)
                if m_num:
                    fs_val = float(m_num.group(1))
                    if fs_val < 8.0 and (fs_val / vb_w) < 0.012:
                        warnings.append(
                            f"{svg_path.name}: texto con font-size muy chico ({fs_raw}) relativo a viewBox."
                        )
                        break

    return errors, warnings


def validate_subject(subject_dir: Path, strict: bool = False) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    md_files = iter_content_markdown_files(subject_dir)
    if not md_files:
        errors.append("No se encontraron archivos .md en 02_fases/, 03_examenes_resueltos/ o 04_indices/.")
        return errors, warnings

    declared_ids: dict[str, list[str]] = defaultdict(list)
    used_links: list[tuple[str, int, str]] = []
    referenced_svgs: set[Path] = set()
    assets_dir = (subject_dir / "assets").resolve()

    # Verificar coherencia de exámenes condicionales
    estado_path = subject_dir / "01_plan" / "estado.json"
    has_exams_flag: bool | None = None
    if estado_path.is_file():
        try:
            has_exams_flag = bool(json.loads(estado_path.read_text(encoding="utf-8")).get("has_exams"))
        except Exception:
            pass

    exams_out_dir = subject_dir / "03_examenes_resueltos"
    if has_exams_flag is False and exams_out_dir.is_dir():
        exam_mds = [p for p in exams_out_dir.glob("*.md") if p.is_file()]
        for ep in exam_mds:
            txt = ep.read_text(encoding="utf-8", errors="replace").strip()
            if len(txt) < 120:
                errors.append(
                    f"{ep.relative_to(subject_dir).as_posix()}: archivo vacío/placeholder cuando no hay exámenes en 00_fuentes/examenes/."
                )

    for md_path in md_files:
        rel = md_path.relative_to(subject_dir).as_posix()
        raw = md_path.read_text(encoding="utf-8-sig", errors="replace")
        masked = strip_fenced_code_preserve_lines(raw)
        lines = masked.splitlines()
        raw_lines = raw.splitlines()

        in_formula = False
        formula_open_line = 0
        details_depth = 0
        display_math_toggles = 0

        # Estructura por tema (para modo --strict)
        topics_in_file: list[dict] = []
        active_topic: dict | None = None

        for idx, line in enumerate(lines, start=1):
            raw_line = raw_lines[idx - 1]

            # 1. Bloques ::: formula
            fm_open = FORMULA_OPEN_RE.match(line.strip())
            if fm_open:
                if in_formula:
                    errors.append(f"{rel}:{idx}: bloque '::: formula' anidado sin cerrar el anterior (línea {formula_open_line}).")
                in_formula = True
                formula_open_line = idx
            elif FORMULA_CLOSE_RE.match(line.strip()):
                if not in_formula:
                    warnings.append(f"{rel}:{idx}: cierre ':::' sin bloque '::: formula' abierto.")
                in_formula = False

            # 2. Balanceo de <details>
            opens = len(re.findall(r"<details\b", line, flags=re.IGNORECASE))
            closes = len(re.findall(r"</details>", line, flags=re.IGNORECASE))
            details_depth += opens - closes
            if details_depth < 0:
                errors.append(f"{rel}:{idx}: etiqueta '</details>' sin apertura previa.")
                details_depth = 0

            # 3. Balanceo de $$ (ignorando código en línea `...`)
            no_inline_code = re.sub(r"`[^`]+`", "", line)
            display_math_toggles += len(re.findall(r"(?<!\\)\$\$", no_inline_code))

            # 4. Declaraciones de anclas {#...}
            for m in GENERIC_ANCHOR_RE.finditer(no_inline_code):
                aid = m.group(1)
                declared_ids[aid].append(f"{rel}:{idx}")
                if not is_valid_anchor_id(aid):
                    msg = f"{rel}:{idx}: ID '{{#{aid}}}' no sigue la convención (#tema-, #form-, #fig-, #ej-, #final-, #kw- en minúsculas/guiones)."
                    if strict:
                        errors.append(msg)
                    else:
                        warnings.append(msg)

            # 5. Seguimiento de temas (para chequeo estructural)
            hm = HEADING_ANCHOR_RE.match(line)
            if hm:
                aid = hm.group(3)
                if aid.startswith("tema-"):
                    active_topic = {
                        "id": aid,
                        "line": idx,
                        "has_source": False,
                        "figs": 0,
                        "ejs": 0,
                    }
                    topics_in_file.append(active_topic)
                elif aid.startswith("ej-") and active_topic is not None:
                    active_topic["ejs"] += 1
                elif len(hm.group(1)) <= 2:
                    active_topic = None

            if active_topic is not None and SOURCE_LINE_RE.match(raw_line):
                active_topic["has_source"] = True

            # 5b. Advertir si se filtró texto repetitivo de verificación Python/SymPy en la prosa
            if md_path.parent.name in ("02_fases", "03_examenes_resueltos"):
                if re.search(
                    r"(?i)(?:\*\*verificaci[oó]n\s*\([^)]*(?:python|sympy|numpy|scipy)|"
                    r"(?:con|en|mediante)\s+sympy\s+se\s+(?:obtuvo|verific[oó]|comprob[oó])|"
                    r"verificad[oa]s?\s+(?:con|en|mediante)\s+(?:python|sympy|numpy|scipy))",
                    no_inline_code,
                ):
                    warnings.append(
                        f"{rel}:{idx}: mención explícita de verificación Python/SymPy en el texto "
                        "(omitirla en la prosa; el compilador ya inserta el sello discreto global)."
                    )

            # 6. Enlaces internos [texto](#ancla)
            for lm in INTERNAL_LINK_RE.finditer(no_inline_code):
                used_links.append((rel, idx, lm.group(2)))

            # 7. Referencias a imágenes / SVGs
            fig_anchored_positions = {m.start() for m in FIG_ANCHOR_RE.finditer(no_inline_code)}
            for im in IMAGE_RE.finditer(no_inline_code):
                img_target = im.group(2).strip()
                if img_target.startswith(("http://", "https://", "data:")):
                    warnings.append(f"{rel}:{idx}: imagen externa '{img_target}' (rompe autocontenido offline).")
                    continue
                if img_target.lower().endswith(".svg"):
                    resolved = (md_path.parent / img_target).resolve()
                    if not resolved.is_file():
                        errors.append(f"{rel}:{idx}: SVG faltante '{img_target}' (esperado en {resolved}).")
                    else:
                        referenced_svgs.add(resolved)
                        if assets_dir not in resolved.parents:
                            warnings.append(f"{rel}:{idx}: SVG fuera de assets/ ('{img_target}').")
                    if im.start() not in fig_anchored_positions:
                        msg = f"{rel}:{idx}: referencia SVG '{img_target}' sin ancla '{{#fig-...}}'."
                        if strict:
                            errors.append(msg)
                        else:
                            warnings.append(msg)
                    elif active_topic is not None:
                        active_topic["figs"] += 1

        if in_formula:
            errors.append(f"{rel}:{formula_open_line}: bloque '::: formula' abierto sin cierre ':::'.")
        if details_depth != 0:
            errors.append(f"{rel}: etiquetas '<details>' desbalanceadas (quedaron {details_depth} sin cerrar).")
        if display_math_toggles % 2 != 0:
            errors.append(f"{rel}: delimitadores '$$' desbalanceados ({display_math_toggles} ocurrencias).")

        # Chequeo de estructura obligatoria por tema
        if md_path.parent.name == "02_fases":
            for t in topics_in_file:
                if not t["has_source"]:
                    msg = f"{rel}:{t['line']}: tema '#{t['id']}' sin nota de trazabilidad '> 📚 **Fuente:** ...'."
                    (errors if strict else warnings).append(msg)
                if t["figs"] == 0:
                    msg = f"{rel}:{t['line']}: tema '#{t['id']}' sin figura SVG asociada ('{{#fig-...}}')."
                    (errors if strict else warnings).append(msg)
                if t["ejs"] == 0:
                    msg = f"{rel}:{t['line']}: tema '#{t['id']}' sin ejercicio práctico ('{{#ej-...}}')."
                    (errors if strict else warnings).append(msg)

    # 8. IDs duplicados
    for aid, locs in sorted(declared_ids.items()):
        if len(locs) > 1:
            errors.append(f"ID duplicado '#{aid}' en: {', '.join(locs)}")

    # 9. Enlaces internos rotos
    for rel, line_no, target in used_links:
        if target not in declared_ids:
            errors.append(f"{rel}:{line_no}: enlace interno roto '#{target}' (ancla inexistente).")

    # 10. Validación XML/viewBox de cada SVG referenciado y detección de huérfanos
    for svg_path in sorted(referenced_svgs):
        s_err, s_warn = validate_svg_file(svg_path)
        errors.extend(s_err)
        warnings.extend(s_warn)

    if assets_dir.is_dir():
        all_svgs = {p.resolve() for p in assets_dir.glob("*.svg") if p.is_file()}
        orphans = sorted(all_svgs - referenced_svgs)
        for orph in orphans:
            errors.append(f"SVG huérfano en assets/: '{orph.name}' no está referenciado en ningún .md.")

    return errors, warnings


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Valida anclas, duplicados, SVGs, LaTeX y estructura de una materia."
    )
    parser.add_argument("subject", help="Ruta o slug de la materia.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Promueve reglas de estructura obligatoria (Fuente, figura, ejercicio, prefijos ID) a errores.",
    )
    args = parser.parse_args()

    try:
        subject_dir = resolve_subject_dir(args.subject)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    errors, warnings = validate_subject(subject_dir, strict=args.strict)

    print(f"=== Validación: {subject_dir.name} (strict={args.strict}) ===")
    if warnings:
        print(f"  Advertencias ({len(warnings)}):")
        for w in warnings:
            print(f"    [WARN] {w}")
    if errors:
        print(f"  Errores ({len(errors)}):", file=sys.stderr)
        for e in errors:
            print(f"    [ERROR] {e}", file=sys.stderr)
        return 1

    print("  OK: 0 errores detectados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
