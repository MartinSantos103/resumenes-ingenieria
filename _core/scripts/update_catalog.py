"""Actualiza el catálogo navegable de materias compiladas en el README.md raíz."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

from common import (
    MATERIAS_DIR,
    REPO_ROOT,
    configure_utf8_stdio,
    get_subject_title,
)

START_MARKER = "<!-- AUTO:CATALOGO_START -->"
END_MARKER = "<!-- AUTO:CATALOGO_END -->"


def _github_rel_link(path: Path, label: str) -> str:
    rel_posix = path.relative_to(REPO_ROOT).as_posix()
    encoded = quote(rel_posix, safe="/-_.~")
    return f"[{label}](./{encoded})"


def scan_compiled_subjects() -> list[dict]:
    entries: list[dict] = []
    if not MATERIAS_DIR.is_dir():
        return entries

    for subject_dir in sorted(MATERIAS_DIR.iterdir(), key=lambda p: p.name.lower()):
        if not subject_dir.is_dir() or subject_dir.name.startswith("."):
            continue
        dist_dir = subject_dir / "dist"
        if not dist_dir.is_dir():
            continue

        resumen_pdfs = sorted(dist_dir.glob("Resumen_*.pdf"))
        formulas_pdfs = sorted(dist_dir.glob("Formulas_*.pdf"))
        resumen_htmls = sorted(dist_dir.glob("Resumen_*.html"))

        if not (resumen_pdfs or formulas_pdfs or resumen_htmls):
            continue

        all_files = resumen_pdfs + formulas_pdfs + resumen_htmls
        latest_mtime = max(f.stat().st_mtime for f in all_files)
        updated_str = datetime.fromtimestamp(latest_mtime).strftime("%Y-%m-%d %H:%M")

        entries.append(
            {
                "title": get_subject_title(subject_dir),
                "folder": subject_dir.name,
                "resumen_pdf": resumen_pdfs[0] if resumen_pdfs else None,
                "formulas_pdf": formulas_pdfs[0] if formulas_pdfs else None,
                "resumen_html": resumen_htmls[0] if resumen_htmls else None,
                "updated": updated_str,
            }
        )

    entries.sort(key=lambda e: e["title"].lower())
    return entries


def render_catalog_markdown(entries: list[dict]) -> str:
    if not entries:
        return (
            "*Todavía no hay materias compiladas. El catálogo se actualizará automáticamente "
            "tras ejecutar `/05-compilar` sobre tu primera materia.*"
        )

    lines = [
        "| Materia | Resumen PDF | Hoja de Fórmulas | Resumen HTML | Última compilación |",
        "| --- | :---: | :---: | :---: | :---: |",
    ]
    for e in entries:
        title_safe = e["title"].replace("|", "\\|")
        pdf_cell = _github_rel_link(e["resumen_pdf"], "📄 PDF") if e["resumen_pdf"] else "—"
        form_cell = (
            _github_rel_link(e["formulas_pdf"], "🧮 Fórmulas PDF")
            if e["formulas_pdf"]
            else "—"
        )
        html_cell = _github_rel_link(e["resumen_html"], "🌐 HTML") if e["resumen_html"] else "—"
        lines.append(
            f"| **{title_safe}** | {pdf_cell} | {form_cell} | {html_cell} | `{e['updated']}` |"
        )
    return "\n".join(lines)


def update_root_readme() -> int:
    readme_path = REPO_ROOT / "README.md"
    if not readme_path.is_file():
        print(f"ERROR: No existe {readme_path}", file=sys.stderr)
        return 1

    entries = scan_compiled_subjects()
    block = f"{START_MARKER}\n{render_catalog_markdown(entries)}\n{END_MARKER}"

    content = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        flags=re.DOTALL,
    )
    if pattern.search(content):
        updated = pattern.sub(lambda _: block, content, count=1)
    else:
        updated = content.rstrip() + "\n\n" + block + "\n"

    readme_path.write_text(updated, encoding="utf-8")
    print(f"OK: README.md actualizado ({len(entries)} materia(s) compilada(s)).")
    return 0


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Regenera el catálogo de materias compiladas en el README.md raíz."
    )
    parser.parse_args()
    return update_root_readme()


if __name__ == "__main__":
    raise SystemExit(main())
