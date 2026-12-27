"""Actualiza el catálogo y la sección Página Web del README.md raíz,
y genera el sitio estático para GitHub Pages (sin Jekyll/Liquid).
"""

from __future__ import annotations

import argparse
import html as html_lib
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

from common import (
    MATERIAS_DIR,
    REPO_ROOT,
    configure_utf8_stdio,
    get_subject_title,
)

PAGES_START_MARKER = "<!-- AUTO:PAGES_START -->"
PAGES_END_MARKER = "<!-- AUTO:PAGES_END -->"
START_MARKER = "<!-- AUTO:CATALOGO_START -->"
END_MARKER = "<!-- AUTO:CATALOGO_END -->"
WORKFLOW_FILE = "deploy-pages.yml"

_GITHUB_REMOTE_RE = re.compile(
    r"(?:https?://(?:[^@\s/]+@)?github\.com/|ssh://git@github\.com/|git@github\.com:)"
    r"([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?$"
)

_PAGES_INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Resúmenes de Ingeniería</title>
  <style>
    :root {
      --bg: #f8fafc;
      --card: #ffffff;
      --border: #e2e8f0;
      --text: #0f172a;
      --muted: #475569;
      --primary: #1d4ed8;
      --primary-hover: #1e40af;
      --btn-bg: #f1f5f9;
      --btn-hover: #e2e8f0;
      --shadow: 0 1px 3px rgba(15, 23, 42, 0.08);
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --bg: #0b1120;
        --card: #111827;
        --border: #1e293b;
        --text: #e2e8f0;
        --muted: #94a3b8;
        --primary: #3b82f6;
        --primary-hover: #60a5fa;
        --btn-bg: #1e293b;
        --btn-hover: #334155;
        --shadow: 0 2px 6px rgba(0, 0, 0, 0.35);
      }
    }
    *, *::before, *::after { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }
    .wrap {
      max-width: 960px;
      margin: 0 auto;
      padding: 40px 20px 64px;
    }
    header {
      border-bottom: 1px solid var(--border);
      padding-bottom: 20px;
      margin-bottom: 28px;
    }
    h1 {
      margin: 0 0 8px;
      font-size: clamp(1.6rem, 3.2vw, 2.2rem);
      letter-spacing: -0.02em;
    }
    .subtitle {
      margin: 0;
      color: var(--muted);
      font-size: 0.98rem;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
      gap: 16px;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 20px;
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .card h2 {
      margin: 0;
      font-size: 1.15rem;
      line-height: 1.3;
    }
    .actions {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-top: auto;
    }
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 10px 14px;
      border-radius: 8px;
      font-size: 0.92rem;
      font-weight: 600;
      text-decoration: none;
      color: var(--text);
      background: var(--btn-bg);
      border: 1px solid var(--border);
      transition: background 0.15s ease, border-color 0.15s ease;
    }
    .btn:hover {
      background: var(--btn-hover);
    }
    .btn-primary {
      background: var(--primary);
      border-color: var(--primary);
      color: #ffffff;
    }
    .btn-primary:hover {
      background: var(--primary-hover);
      border-color: var(--primary-hover);
    }
    .empty {
      background: var(--card);
      border: 1px dashed var(--border);
      border-radius: 12px;
      padding: 28px;
      text-align: center;
      color: var(--muted);
    }
    footer {
      margin-top: 40px;
      padding-top: 16px;
      border-top: 1px solid var(--border);
      font-size: 0.88rem;
      color: var(--muted);
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 10px;
    }
    footer a {
      color: var(--primary);
      text-decoration: none;
    }
    footer a:hover {
      text-decoration: underline;
    }
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <h1>Resúmenes de Ingeniería</h1>
      <p class="subtitle">Compendios técnicos interactivos, PDFs con marcadores y hojas de fórmulas listos para leer desde PC o celular.</p>
    </header>
    <main>
__CARDS_HTML__
    </main>
    <footer>
      <span>Publicación estática vía GitHub Pages</span>
__REPO_FOOTER_LINK__
    </footer>
  </div>
</body>
</html>
"""


def detect_github_repo() -> tuple[str, str] | None:
    """Detecta (owner, repo) desde GITHUB_REPOSITORY o .git/config (remote origin)."""
    env_repo = os.environ.get("GITHUB_REPOSITORY", "").strip()
    if env_repo and "/" in env_repo:
        owner, repo = env_repo.split("/", 1)
        owner = owner.strip()
        repo = repo.strip()
        if owner and repo:
            return owner, repo

    git_entry = REPO_ROOT / ".git"
    git_config: Path | None = None
    if git_entry.is_dir():
        git_config = git_entry / "config"
    elif git_entry.is_file():
        try:
            text = git_entry.read_text(encoding="utf-8", errors="replace")
            for line in text.splitlines():
                stripped = line.strip()
                if stripped.lower().startswith("gitdir:"):
                    gitdir_raw = stripped.split(":", 1)[1].strip()
                    gitdir_path = Path(gitdir_raw)
                    if not gitdir_path.is_absolute():
                        gitdir_path = (REPO_ROOT / gitdir_path).resolve()
                    git_config = gitdir_path / "config"
                    break
        except OSError:
            return None

    if git_config is None or not git_config.is_file():
        return None

    try:
        config_lines = git_config.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None

    in_origin = False
    for raw_line in config_lines:
        line = raw_line.strip()
        if not line or line.startswith("#") or line.startswith(";"):
            continue
        if line.startswith("[") and line.endswith("]"):
            in_origin = line.lower() == '[remote "origin"]'
            continue
        if in_origin and "=" in line:
            key, val = line.split("=", 1)
            if key.strip().lower() == "url":
                url = val.strip()
                m = _GITHUB_REMOTE_RE.match(url)
                if m:
                    return m.group(1), m.group(2)

    return None


def resolve_pages_base_url(
    explicit_url: str | None = None,
    repo_info: tuple[str, str] | None = None,
) -> str | None:
    """Resuelve la URL base de GitHub Pages respetando el casing exacto del repo."""
    if explicit_url and explicit_url.strip():
        return explicit_url.strip().rstrip("/")

    env_pages = os.environ.get("PAGES_BASE_URL", "").strip()
    if env_pages:
        return env_pages.rstrip("/")

    info = repo_info if repo_info is not None else detect_github_repo()
    if info:
        owner, repo = info
        owner_l = owner.lower()
        if repo.lower() == f"{owner_l}.github.io":
            return f"https://{owner_l}.github.io"
        return f"https://{owner_l}.github.io/{repo}"

    return None


def _encode_rel_path(path: Path) -> str:
    rel_posix = path.relative_to(REPO_ROOT).as_posix()
    return quote(rel_posix, safe="/-_.~")


def _github_rel_link(path: Path, label: str) -> str:
    return f"[{label}](./{_encode_rel_path(path)})"


def _pages_web_link(
    path: Path,
    pages_base_url: str | None,
    label: str = "🌐 Abrir Web",
) -> str:
    if not pages_base_url:
        return "—"
    return f"[{label}]({pages_base_url}/{_encode_rel_path(path)})"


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

        entries.append(
            {
                "title": get_subject_title(subject_dir),
                "folder": subject_dir.name,
                "resumen_pdf": resumen_pdfs[0] if resumen_pdfs else None,
                "formulas_pdf": formulas_pdfs[0] if formulas_pdfs else None,
                "resumen_html": resumen_htmls[0] if resumen_htmls else None,
            }
        )

    entries.sort(key=lambda e: e["title"].lower())
    return entries


def render_pages_section_markdown(
    pages_base_url: str | None,
    repo_info: tuple[str, str] | None,
) -> str:
    lines: list[str] = []
    if repo_info:
        owner, repo = repo_info
        wf_url = f"https://github.com/{owner}/{repo}/actions/workflows/{WORKFLOW_FILE}"
        lines.append(f"[![Deploy GitHub Pages]({wf_url}/badge.svg)]({wf_url})")
        lines.append("")
    if pages_base_url:
        lines.append(f"- **Portal web (GitHub Pages):** [{pages_base_url}/]({pages_base_url}/)")
    lines.append(
        f"- **Despliegue automático:** cada compilación subida a `main` actualiza automáticamente "
        f"los enlaces de la columna **Página Web** mediante "
        f"[`.github/workflows/{WORKFLOW_FILE}`](./.github/workflows/{WORKFLOW_FILE}) "
        f"(publicación estática pura sin Jekyll/Liquid)."
    )
    return "\n".join(lines)


def render_catalog_markdown(
    entries: list[dict],
    pages_base_url: str | None,
) -> str:
    if not entries:
        return (
            "*Todavía no hay materias compiladas. El catálogo se actualizará automáticamente "
            "tras ejecutar `/05-compilar` sobre tu primera materia.*"
        )

    lines = [
        "| Materia | Resumen PDF | Hoja de Fórmulas | Resumen HTML | Página Web |",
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
        html_cell = (
            _github_rel_link(e["resumen_html"], "💾 HTML offline")
            if e["resumen_html"]
            else "—"
        )
        web_cell = (
            _pages_web_link(e["resumen_html"], pages_base_url, "🌐 Abrir Web")
            if e["resumen_html"]
            else "—"
        )
        lines.append(
            f"| **{title_safe}** | {pdf_cell} | {form_cell} | {html_cell} | {web_cell} |"
        )
    return "\n".join(lines)


def _replace_marker_block(
    content: str,
    start_marker: str,
    end_marker: str,
    body: str,
    append_if_missing: bool = False,
) -> str:
    block = f"{start_marker}\n{body}\n{end_marker}"
    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        flags=re.DOTALL,
    )
    if pattern.search(content):
        return pattern.sub(lambda _: block, content, count=1)
    if append_if_missing:
        return content.rstrip() + "\n\n" + block + "\n"
    return content


def update_root_readme(pages_base_url: str | None = None) -> int:
    readme_path = REPO_ROOT / "README.md"
    if not readme_path.is_file():
        print(f"ERROR: No existe {readme_path}", file=sys.stderr)
        return 1

    repo_info = detect_github_repo()
    resolved_pages = resolve_pages_base_url(pages_base_url, repo_info)
    if resolved_pages is None:
        print(
            "WARN: No se detectó remoto GitHub 'origin'; la columna Página Web quedará con '—'. "
            "Usá --pages-base-url para definirla manualmente.",
            file=sys.stderr,
        )

    entries = scan_compiled_subjects()
    content = readme_path.read_text(encoding="utf-8")

    pages_md = render_pages_section_markdown(resolved_pages, repo_info)
    content = _replace_marker_block(
        content,
        PAGES_START_MARKER,
        PAGES_END_MARKER,
        pages_md,
        append_if_missing=False,
    )

    catalog_md = render_catalog_markdown(entries, resolved_pages)
    content = _replace_marker_block(
        content,
        START_MARKER,
        END_MARKER,
        catalog_md,
        append_if_missing=True,
    )

    readme_path.write_text(content, encoding="utf-8")
    print(f"OK: README.md actualizado ({len(entries)} materia(s) compilada(s)).")
    return 0


def build_pages_site(
    output_dir: Path,
    repo_info: tuple[str, str] | None = None,
) -> int:
    """Construye el bundle estático limpio para GitHub Pages (sin Jekyll/Liquid)."""
    out_dir = output_dir.resolve()
    repo_root_resolved = REPO_ROOT.resolve()
    if out_dir == repo_root_resolved or out_dir in repo_root_resolved.parents:
        print(
            f"ERROR: Directorio de salida inseguro para --build-pages-site: {out_dir}",
            file=sys.stderr,
        )
        return 1

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Blindaje adicional contra Jekyll/Liquid si alguna vez cambia la fuente de Pages
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    entries = scan_compiled_subjects()
    copied_count = 0
    card_blocks: list[str] = []

    for e in entries:
        actions: list[str] = []
        for key, label, css_class in (
            ("resumen_html", "🌐 Abrir Resumen Web", "btn btn-primary"),
            ("resumen_pdf", "📄 Resumen PDF", "btn"),
            ("formulas_pdf", "🧮 Hoja de Fórmulas", "btn"),
        ):
            src: Path | None = e[key]
            if src is None or not src.is_file():
                continue
            rel = src.relative_to(REPO_ROOT)
            dest = out_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
            copied_count += 1

            if key == "resumen_html" and dest.stat().st_size == 0:
                print(
                    f"ERROR: El archivo HTML copiado está vacío: {dest}",
                    file=sys.stderr,
                )
                return 1

            href = "./" + _encode_rel_path(src)
            actions.append(
                f'          <a class="{css_class}" href="{html_lib.escape(href, quote=True)}">{label}</a>'
            )

        title_esc = html_lib.escape(e["title"])
        actions_html = "\n".join(actions)
        card_blocks.append(
            "        <article class=\"card\">\n"
            f"          <h2>{title_esc}</h2>\n"
            "          <div class=\"actions\">\n"
            f"{actions_html}\n"
            "          </div>\n"
            "        </article>"
        )

    if card_blocks:
        cards_html = "      <div class=\"grid\">\n" + "\n".join(card_blocks) + "\n      </div>"
    else:
        cards_html = (
            "      <div class=\"empty\">"
            "Todavía no hay materias compiladas en este repositorio."
            "</div>"
        )

    info = repo_info if repo_info is not None else detect_github_repo()
    if info:
        owner, repo = info
        repo_url = f"https://github.com/{owner}/{repo}"
        repo_footer = (
            f'      <a href="{html_lib.escape(repo_url, quote=True)}">'
            "Ver repositorio en GitHub</a>"
        )
    else:
        repo_footer = ""

    index_html = (
        _PAGES_INDEX_TEMPLATE
        .replace("__CARDS_HTML__", cards_html)
        .replace("__REPO_FOOTER_LINK__", repo_footer)
    )
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")

    print(
        f"OK: Sitio estático generado en {out_dir} "
        f"({len(entries)} materia(s), {copied_count} entregable(s) copiado(s))."
    )
    return 0


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description=(
            "Regenera el catálogo y sección Página Web en el README.md raíz, "
            "o construye el sitio estático para GitHub Pages."
        )
    )
    parser.add_argument(
        "--pages-base-url",
        default=None,
        help="URL base explícita de GitHub Pages (ej. https://usuario.github.io/repo).",
    )
    parser.add_argument(
        "--build-pages-site",
        metavar="DIR",
        default=None,
        help="Genera en DIR el bundle estático limpio para GitHub Pages (sin Jekyll/Liquid).",
    )
    args = parser.parse_args()

    if args.build_pages_site:
        return build_pages_site(Path(args.build_pages_site))
    return update_root_readme(pages_base_url=args.pages_base_url)


if __name__ == "__main__":
    raise SystemExit(main())
