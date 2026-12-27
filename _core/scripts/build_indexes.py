"""Indexador determinista para el motor de Resúmenes de Ingeniería.

Descarga el trabajo mecánico de /04-integracion:
1. Extrae todas las anclas (#tema-, #form-, #fig-, #ej-, #final-, #kw-).
2. Genera `01_plan/registro_referencias.md` desde la verdad en disco.
3. Genera `01_plan/formulas_index.json` y `01_plan/figuras_index.json`.
4. Calcula el grafo inverso de exámenes finales y (con `--sync-backlinks`)
   actualiza `> 📝 **Evaluado en finales:** ...` al pie de cada tema en `02_fases/`.
5. Genera `01_plan/mapa_semantico.json` (compacto) con alertas de posible duplicación
   para que el LLM audite materias largas sin saturar su ventana de contexto.
6. Con `--write-auto-indices`, crea/actualiza bloques AUTO en `04_indices/99_glosario_e_indice.md`
   preservando intacto el glosario `#kw-` y mapa conceptual curados por el agente.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

from common import (
    EVAL_LINE_RE,
    FIG_ANCHOR_RE,
    FORMULA_CLOSE_RE,
    FORMULA_OPEN_RE,
    HEADING_ANCHOR_RE,
    HEADING_PLAIN_RE,
    INTERNAL_LINK_RE,
    KW_ITEM_RE,
    SOURCE_LINE_RE,
    configure_utf8_stdio,
    iter_content_markdown_files,
    resolve_subject_dir,
    strip_accents,
    strip_fenced_code_preserve_lines,
)

STOPWORDS_ES = {
    "de", "del", "la", "las", "el", "los", "y", "e", "o", "u", "en", "a", "al",
    "por", "para", "con", "sin", "sobre", "un", "una", "unos", "unas", "su",
    "sus", "que", "se", "es", "son", "como", "mas", "unidad", "tema", "introduccion",
}


def _tokenize_title(text: str) -> set[str]:
    clean = strip_accents(text).lower()
    tokens = re.findall(r"[a-z0-9]{3,}", clean)
    return {t for t in tokens if t not in STOPWORDS_ES}


def _clean_summary_text(lines: list[str]) -> str:
    """Extrae un resumen corto (~220 chars) de los primeros párrafos de teoría."""
    collected: list[str] = []
    skip_formula = False
    skip_details = False
    for ln in lines:
        s = ln.strip()
        if FORMULA_OPEN_RE.match(s):
            skip_formula = True
            continue
        if skip_formula:
            if FORMULA_CLOSE_RE.match(s):
                skip_formula = False
            continue
        if s.startswith("<details"):
            skip_details = True
            continue
        if skip_details:
            if "</details>" in s:
                skip_details = False
            continue
        if (
            not s
            or s.startswith("#")
            or s.startswith("**Palabras clave:")
            or s.startswith("![")
            or s.startswith("*")
            or s.startswith(">")
            or s.startswith("|")
            or s.startswith("$$")
        ):
            continue
        collected.append(re.sub(r"\s+", " ", s))
        joined = " ".join(collected)
        if len(joined) >= 220:
            return joined[:217].rstrip() + "..."
    return " ".join(collected)[:220]


def parse_subject(subject_dir: Path) -> dict[str, Any]:
    files = iter_content_markdown_files(subject_dir)
    anchors: list[dict[str, Any]] = []
    topics: list[dict[str, Any]] = []
    formulas: list[dict[str, Any]] = []
    figures: list[dict[str, Any]] = []
    exercises: list[dict[str, Any]] = []
    finals: list[dict[str, Any]] = []
    glossary: list[dict[str, Any]] = []

    child_to_topic: dict[str, str] = {}

    for md_path in files:
        rel_path = md_path.relative_to(subject_dir).as_posix()
        raw_text = md_path.read_text(encoding="utf-8-sig", errors="replace")
        masked = strip_fenced_code_preserve_lines(raw_text)
        raw_lines = raw_text.splitlines()
        masked_lines = masked.splitlines()

        unit_title = md_path.stem
        for ln in masked_lines:
            hm = HEADING_PLAIN_RE.match(ln)
            if hm and len(hm.group(1)) == 1:
                unit_title = re.sub(r"\s*\{#[^}]+\}\s*$", "", hm.group(2)).strip()
                break

        current_topic: dict[str, Any] | None = None
        current_final: dict[str, Any] | None = None
        i = 0
        n = len(masked_lines)

        while i < n:
            line = masked_lines[i]
            raw_line = raw_lines[i]

            # 1. Bloques de fórmula ::: formula {#form-...}
            fm = FORMULA_OPEN_RE.match(line.strip())
            if fm:
                form_id = fm.group(1)
                start_line = i + 1
                block_lines: list[str] = []
                i += 1
                while i < n and not FORMULA_CLOSE_RE.match(masked_lines[i].strip()):
                    block_lines.append(raw_lines[i])
                    i += 1
                body_md = "\n".join(block_lines).strip()
                # Detectar título en la primera línea en negrita
                title = form_id
                for bl in block_lines:
                    bm = re.match(r"^\s*\*\*(.+?)\*\*\s*$", bl)
                    if bm:
                        title = bm.group(1).strip()
                        break
                f_entry = {
                    "id": form_id,
                    "title": title,
                    "unit": unit_title,
                    "topic_id": current_topic["id"] if current_topic else None,
                    "topic_title": current_topic["title"] if current_topic else None,
                    "file": rel_path,
                    "line": start_line,
                    "body_md": body_md,
                }
                formulas.append(f_entry)
                anchors.append(
                    {
                        "id": form_id,
                        "kind": "form",
                        "title": title,
                        "file": rel_path,
                        "line": start_line,
                    }
                )
                if current_topic:
                    current_topic["formulas"].append(form_id)
                    child_to_topic[form_id] = current_topic["id"]
                i += 1
                continue

            # 2. Encabezados con ancla {#...}
            hm = HEADING_ANCHOR_RE.match(line)
            if hm:
                level = len(hm.group(1))
                title = hm.group(2).strip()
                aid = hm.group(3).strip()
                kind = aid.split("-", 1)[0] if "-" in aid else "other"

                anchors.append(
                    {
                        "id": aid,
                        "kind": kind,
                        "title": title,
                        "file": rel_path,
                        "line": i + 1,
                    }
                )

                if aid.startswith("tema-"):
                    if current_topic is not None:
                        current_topic["_end_line"] = i
                    current_topic = {
                        "id": aid,
                        "title": title,
                        "unit": unit_title,
                        "file": rel_path,
                        "line": i + 1,
                        "_start_line": i,
                        "_end_line": n,
                        "keywords": [],
                        "prerequisites": [],
                        "formulas": [],
                        "figures": [],
                        "exercises": [],
                        "source": None,
                        "outgoing_links": [],
                        "summary": "",
                        "word_count": 0,
                        "evaluated_in": [],
                    }
                    topics.append(current_topic)
                    current_final = None
                elif aid.startswith("ej-"):
                    ej_entry = {
                        "id": aid,
                        "title": title,
                        "unit": unit_title,
                        "topic_id": current_topic["id"] if current_topic else None,
                        "file": rel_path,
                        "line": i + 1,
                    }
                    exercises.append(ej_entry)
                    if current_topic:
                        current_topic["exercises"].append(aid)
                        child_to_topic[aid] = current_topic["id"]
                elif aid.startswith("final-"):
                    if current_final is not None:
                        current_final["_end_line"] = i
                    current_final = {
                        "id": aid,
                        "title": title,
                        "file": rel_path,
                        "line": i + 1,
                        "_start_line": i,
                        "_end_line": n,
                        "source": None,
                        "cited_anchors": [],
                        "cited_topics": [],
                    }
                    finals.append(current_final)
                    current_topic = None
                elif level <= 2:
                    if current_topic is not None:
                        current_topic["_end_line"] = i
                        current_topic = None
                    if current_final is not None:
                        current_final["_end_line"] = i
                        current_final = None

                i += 1
                continue

            # 3. Figuras con ancla ![alt](path){#fig-...}
            for fig_m in FIG_ANCHOR_RE.finditer(line):
                alt = fig_m.group(1).strip()
                img_path = fig_m.group(2).strip()
                fig_id = fig_m.group(3).strip()
                caption = alt
                # Buscar leyenda en cursiva en la línea siguiente
                if i + 1 < n:
                    next_ln = raw_lines[i + 1].strip()
                    cap_m = re.match(r"^\*(.+)\*$", next_ln)
                    if cap_m:
                        caption = cap_m.group(1).strip()
                fig_entry = {
                    "id": fig_id,
                    "alt": alt,
                    "caption": caption,
                    "path": img_path,
                    "unit": unit_title,
                    "topic_id": current_topic["id"] if current_topic else None,
                    "file": rel_path,
                    "line": i + 1,
                }
                figures.append(fig_entry)
                anchors.append(
                    {
                        "id": fig_id,
                        "kind": "fig",
                        "title": caption or alt or fig_id,
                        "file": rel_path,
                        "line": i + 1,
                    }
                )
                if current_topic:
                    current_topic["figures"].append(fig_id)
                    child_to_topic[fig_id] = current_topic["id"]

            # 4. Términos de glosario {#kw-...}
            kw_m = KW_ITEM_RE.match(line)
            if kw_m:
                term = kw_m.group(1).strip()
                kw_id = kw_m.group(2).strip()
                glossary.append(
                    {
                        "id": kw_id,
                        "term": term,
                        "file": rel_path,
                        "line": i + 1,
                    }
                )
                anchors.append(
                    {
                        "id": kw_id,
                        "kind": "kw",
                        "title": term,
                        "file": rel_path,
                        "line": i + 1,
                    }
                )

            # 5. Metadatos de tema activo
            if current_topic is not None:
                if line.strip().startswith("**Palabras clave:**"):
                    parts = line.split("|")
                    kw_part = re.sub(r"^\*\*Palabras clave:\*\*\s*", "", parts[0].strip())
                    current_topic["keywords"] = [
                        k.strip() for k in kw_part.split(",") if k.strip()
                    ]
                    if len(parts) > 1:
                        current_topic["prerequisites"] = [
                            m.group(2) for m in INTERNAL_LINK_RE.finditer(parts[1])
                        ]
                sm = SOURCE_LINE_RE.match(raw_line)
                if sm:
                    current_topic["source"] = sm.group(1).strip()

            if current_final is not None:
                sm = SOURCE_LINE_RE.match(raw_line)
                if sm:
                    current_final["source"] = sm.group(1).strip()

            i += 1

        # Post-procesar rangos de líneas para resúmenes, word_count y enlaces salientes
        for t in topics:
            if t["file"] != rel_path:
                continue
            seg_raw = raw_lines[t["_start_line"] + 1 : t["_end_line"]]
            seg_masked = masked_lines[t["_start_line"] + 1 : t["_end_line"]]
            seg_text = "\n".join(seg_masked)
            t["summary"] = _clean_summary_text(seg_raw)
            t["word_count"] = len(re.findall(r"\b\w+\b", seg_text))
            t["outgoing_links"] = sorted(
                {
                    m.group(2)
                    for m in INTERNAL_LINK_RE.finditer(seg_text)
                    if not m.group(2).startswith("final-")
                }
            )

        for fin in finals:
            if fin["file"] != rel_path:
                continue
            seg_masked = "\n".join(masked_lines[fin["_start_line"] + 1 : fin["_end_line"]])
            fin["cited_anchors"] = sorted(
                {m.group(2) for m in INTERNAL_LINK_RE.finditer(seg_masked)}
            )

    # Resolver grafo inverso: finales -> temas
    topic_by_id = {t["id"]: t for t in topics}
    for fin in finals:
        linked_topics: set[str] = set()
        for aid in fin["cited_anchors"]:
            if aid in topic_by_id:
                linked_topics.add(aid)
            elif aid in child_to_topic:
                linked_topics.add(child_to_topic[aid])
        fin["cited_topics"] = sorted(linked_topics)
        for tid in fin["cited_topics"]:
            topic_by_id[tid]["evaluated_in"].append(
                {"id": fin["id"], "title": fin["title"]}
            )

    # Detectar candidatos de posible duplicación semántica entre temas
    duplicate_hints: list[dict[str, Any]] = []
    for idx_a in range(len(topics)):
        ta = topics[idx_a]
        tok_a = _tokenize_title(ta["title"]) | {
            strip_accents(k).lower() for k in ta["keywords"]
        }
        if not tok_a:
            continue
        for idx_b in range(idx_a + 1, len(topics)):
            tb = topics[idx_b]
            tok_b = _tokenize_title(tb["title"]) | {
                strip_accents(k).lower() for k in tb["keywords"]
            }
            if not tok_b:
                continue
            inter = tok_a & tok_b
            union = tok_a | tok_b
            score = len(inter) / len(union)
            if score >= 0.35 and len(inter) >= 2:
                duplicate_hints.append(
                    {
                        "topic_a": ta["id"],
                        "topic_b": tb["id"],
                        "overlap_score": round(score, 2),
                        "shared_terms": sorted(inter),
                    }
                )

    # Limpiar claves privadas
    for t in topics:
        t.pop("_start_line", None)
        t.pop("_end_line", None)
    for fin in finals:
        fin.pop("_start_line", None)
        fin.pop("_end_line", None)

    return {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "anchors": anchors,
        "topics": topics,
        "formulas": formulas,
        "figures": figures,
        "exercises": exercises,
        "finals": finals,
        "glossary": glossary,
        "duplicate_hints": duplicate_hints,
    }


def write_registro_referencias(subject_dir: Path, data: dict[str, Any]) -> None:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for a in data["anchors"]:
        grouped[a["kind"]].append(a)

    labels = [
        ("tema", "Temas (`#tema-`)"),
        ("form", "Fórmulas y Teoremas (`#form-`)"),
        ("fig", "Figuras SVG (`#fig-`)"),
        ("ej", "Ejercicios Prácticos (`#ej-`)"),
        ("final", "Exámenes Finales (`#final-`)"),
        ("kw", "Glosario (`#kw-`)"),
    ]
    lines: list[str] = [
        "# Registro Vivo de Referencias y Anclas",
        "",
        f"> Generado automáticamente por `build_indexes.py` ({data['generated_at']}).",
        "",
    ]
    for kind, heading in labels:
        items = grouped.get(kind, [])
        lines.append(f"## {heading} ({len(items)})")
        lines.append("")
        if not items:
            lines.append("*Sin registros todavía.*")
            lines.append("")
            continue
        lines.append("| Ancla | Título / Descripción | Archivo |")
        lines.append("| --- | --- | --- |")
        for item in items:
            safe_title = item["title"].replace("|", "\\|")
            lines.append(f"| `#{item['id']}` | {safe_title} | `{item['file']}:{item['line']}` |")
        lines.append("")

    plan_dir = subject_dir / "01_plan"
    plan_dir.mkdir(parents=True, exist_ok=True)
    (plan_dir / "registro_referencias.md").write_text("\n".join(lines), encoding="utf-8")


def sync_exam_backlinks(subject_dir: Path, data: dict[str, Any]) -> int:
    """Actualiza la línea `> 📝 **Evaluado en finales:**` al final de cada tema."""
    topic_map = {t["id"]: t for t in data["topics"]}
    files_changed = 0

    fases_dir = subject_dir / "02_fases"
    if not fases_dir.is_dir():
        return 0

    for md_path in sorted(fases_dir.glob("*.md")):
        original = md_path.read_text(encoding="utf-8", errors="replace")
        lines = original.splitlines()
        masked = strip_fenced_code_preserve_lines(original).splitlines()

        # Encontrar rangos de cada #tema- en este archivo
        topic_ranges: list[tuple[str, int, int]] = []
        current_tid: str | None = None
        current_start = 0
        for idx, ln in enumerate(masked):
            hm = HEADING_ANCHOR_RE.match(ln)
            if hm and hm.group(3).startswith("tema-"):
                if current_tid is not None:
                    topic_ranges.append((current_tid, current_start, idx))
                current_tid = hm.group(3)
                current_start = idx
        if current_tid is not None:
            topic_ranges.append((current_tid, current_start, len(lines)))

        # Aplicar reemplazos de atrás hacia adelante para no desplazar índices
        modified = False
        for tid, start, end in reversed(topic_ranges):
            t_info = topic_map.get(tid)
            if not t_info:
                continue
            evals = t_info.get("evaluated_in", [])
            if evals:
                links_md = ", ".join(f"[{e['title']}](#{e['id']})" for e in evals)
                new_line = f"> 📝 **Evaluado en finales:** {links_md}"
            else:
                new_line = "> 📝 **Evaluado en finales:** Sin registros en finales cargados."

            # Buscar si ya existe la línea dentro del rango
            found_idx: int | None = None
            source_idx: int | None = None
            for k in range(start, end):
                if EVAL_LINE_RE.match(lines[k]):
                    found_idx = k
                elif SOURCE_LINE_RE.match(lines[k]):
                    source_idx = k

            if found_idx is not None:
                if lines[found_idx] != new_line:
                    lines[found_idx] = new_line
                    modified = True
            else:
                insert_pos = (source_idx + 1) if source_idx is not None else end
                lines.insert(insert_pos, new_line)
                modified = True

        if modified:
            md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            files_changed += 1

    return files_changed


def _escape_table_cell(text: str) -> str:
    """Escapa '|' en celdas Markdown preservando barras simples como \\vert dentro de $...$."""
    def _fix_math(m: re.Match[str]) -> str:
        inner = m.group(0)
        # Solo agregar espacio tras \vert si le sigue una letra, nunca antes del cierre $
        inner = re.sub(r"\|(?=[A-Za-z])", r"\\vert ", inner)
        inner = inner.replace("|", r"\vert")
        return inner

    out = re.sub(r"(?<!\\)\$[^$\n]+?(?<!\\)\$", _fix_math, text)
    return out.replace("|", "\\|")


def _replace_marker_block(text: str, marker: str, new_body: str) -> str:
    start_tag = f"<!-- AUTO:{marker}:START -->"
    end_tag = f"<!-- AUTO:{marker}:END -->"
    pattern = re.compile(
        re.escape(start_tag) + r".*?" + re.escape(end_tag),
        flags=re.DOTALL,
    )
    replacement = f"{start_tag}\n{new_body.strip()}\n{end_tag}"
    if pattern.search(text):
        return pattern.sub(lambda _: replacement, text, count=1)
    return text.rstrip() + "\n\n" + replacement + "\n"


def write_auto_indices(subject_dir: Path, data: dict[str, Any]) -> Path:
    indices_dir = subject_dir / "04_indices"
    indices_dir.mkdir(parents=True, exist_ok=True)
    target = indices_dir / "99_glosario_e_indice.md"

    if target.is_file():
        content = target.read_text(encoding="utf-8", errors="replace")
    else:
        content = (
            "# Índice Maestro, Formulario y Glosario\n\n"
            "## Índice Temático\n\n"
            "<!-- AUTO:TEMAS:START -->\n<!-- AUTO:TEMAS:END -->\n\n"
            "## Formulario Resumen\n\n"
            "<!-- AUTO:FORMULAS:START -->\n<!-- AUTO:FORMULAS:END -->\n\n"
            "## Índice de Figuras\n\n"
            "<!-- AUTO:FIGURAS:START -->\n<!-- AUTO:FIGURAS:END -->\n\n"
            "## Mapa de Exámenes Finales por Unidad\n\n"
            "<!-- AUTO:EXAMENES:START -->\n<!-- AUTO:EXAMENES:END -->\n\n"
            "## Glosario de Palabras Clave\n\n"
            "<!-- Completar en /04-integracion con términos ordenados alfabéticamente usando {#kw-slug} -->\n\n"
            "## Mapa Conceptual de Integración\n\n"
            "<!-- Completar en /04-integracion conectando las unidades principales de la materia -->\n"
        )

    # 1. Temas
    if data["topics"]:
        temas_lines = ["| Unidad | Tema | Palabras clave | Finales asociados |", "| --- | --- | --- | --- |"]
        for t in data["topics"]:
            kws = ", ".join(t["keywords"]) if t["keywords"] else "—"
            evals = (
                ", ".join(f"[{e['title']}](#{e['id']})" for e in t["evaluated_in"])
                if t["evaluated_in"]
                else "—"
            )
            temas_lines.append(
                f"| {t['unit'].replace('|', '\\|')} | [{t['title'].replace('|', '\\|')}](#{t['id']}) | {kws.replace('|', '\\|')} | {evals} |"
            )
        temas_md = "\n".join(temas_lines)
    else:
        temas_md = "*Sin temas registrados.*"

    # 2. Fórmulas
    if data["formulas"]:
        form_lines = ["| Fórmula / Teorema | Unidad | Tema origen |", "| --- | --- | --- |"]
        for f in data["formulas"]:
            topic_link = (
                f"[{f['topic_title'].replace('|', '\\|')}](#{f['topic_id']})"
                if f["topic_id"]
                else "—"
            )
            form_lines.append(
                f"| [{f['title'].replace('|', '\\|')}](#{f['id']}) | {f['unit'].replace('|', '\\|')} | {topic_link} |"
            )
        formulas_md = "\n".join(form_lines)
    else:
        formulas_md = "*Sin bloques de fórmulas (`::: formula {#form-...}`) registrados.*"

    # 3. Figuras
    if data["figures"]:
        fig_lines = ["| Figura | Descripción | Unidad |", "| --- | --- | --- |"]
        for fig in data["figures"]:
            desc = _escape_table_cell(fig["caption"] or fig["alt"] or fig["id"])
            fig_lines.append(
                f"| [`#{fig['id']}`](#{fig['id']}) | {desc} | {_escape_table_cell(fig['unit'])} |"
            )
        figuras_md = "\n".join(fig_lines)
    else:
        figuras_md = "*Sin figuras SVG registradas.*"

    # 4. Exámenes
    if data["finals"]:
        ex_lines = ["| Ejercicio de Final | Temas vinculados | Fuente |", "| --- | --- | --- |"]
        topic_titles = {t["id"]: t["title"] for t in data["topics"]}
        for fin in data["finals"]:
            t_links = (
                ", ".join(
                    f"[{topic_titles.get(tid, tid).replace('|', '\\|')}](#{tid})"
                    for tid in fin["cited_topics"]
                )
                if fin["cited_topics"]
                else "—"
            )
            src = (fin["source"] or "—").replace("|", "\\|")
            ex_lines.append(
                f"| [{fin['title'].replace('|', '\\|')}](#{fin['id']}) | {t_links} | {src} |"
            )
        examenes_md = "\n".join(ex_lines)
    else:
        examenes_md = "*Sin exámenes finales cargados para esta materia.*"

    content = _replace_marker_block(content, "TEMAS", temas_md)
    content = _replace_marker_block(content, "FORMULAS", formulas_md)
    content = _replace_marker_block(content, "FIGURAS", figuras_md)
    content = _replace_marker_block(content, "EXAMENES", examenes_md)

    target.write_text(content.rstrip() + "\n", encoding="utf-8")
    return target


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Indexador determinista: anclas, fórmulas, figuras, backlinks y mapa_semantico.json."
    )
    parser.add_argument("subject", help="Ruta o slug de la materia.")
    parser.add_argument(
        "--sync-backlinks",
        action="store_true",
        help="Actualiza `Evaluado en finales` en todos los archivos de 02_fases/.",
    )
    parser.add_argument(
        "--write-auto-indices",
        action="store_true",
        help="Genera/actualiza las secciones AUTO en 04_indices/99_glosario_e_indice.md.",
    )
    args = parser.parse_args()

    try:
        subject_dir = resolve_subject_dir(args.subject)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    data = parse_subject(subject_dir)
    plan_dir = subject_dir / "01_plan"
    plan_dir.mkdir(parents=True, exist_ok=True)

    write_registro_referencias(subject_dir, data)
    (plan_dir / "formulas_index.json").write_text(
        json.dumps(data["formulas"], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (plan_dir / "figuras_index.json").write_text(
        json.dumps(data["figures"], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    semantic_map = {
        "generated_at": data["generated_at"],
        "counts": {
            "topics": len(data["topics"]),
            "formulas": len(data["formulas"]),
            "figures": len(data["figures"]),
            "exercises": len(data["exercises"]),
            "finals": len(data["finals"]),
            "glossary": len(data["glossary"]),
        },
        "duplicate_hints": data["duplicate_hints"],
        "topics": data["topics"],
        "finals": data["finals"],
    }
    (plan_dir / "mapa_semantico.json").write_text(
        json.dumps(semantic_map, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    changed_backlinks = 0
    if args.sync_backlinks:
        changed_backlinks = sync_exam_backlinks(subject_dir, data)

    written_index = None
    if args.write_auto_indices:
        written_index = write_auto_indices(subject_dir, data)

    print(f"=== Indexación completada: {subject_dir.name} ===")
    print(
        f"  Temas: {len(data['topics'])} | Fórmulas: {len(data['formulas'])} | "
        f"Figuras: {len(data['figures'])} | Ejercicios: {len(data['exercises'])} | "
        f"Finales: {len(data['finals'])} | Glosario: {len(data['glossary'])}"
    )
    print(f"  Alertas de posible duplicación: {len(data['duplicate_hints'])}")
    if args.sync_backlinks:
        print(f"  Archivos actualizados con backlinks de finales: {changed_backlinks}")
    if written_index:
        print(f"  Índices automáticos escritos en: {written_index.relative_to(subject_dir).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
