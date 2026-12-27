"""Utilidades compartidas para el motor de Resúmenes de Ingeniería (_core)."""

from __future__ import annotations

import os
import re
import shutil
import sys
import unicodedata
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
CORE_DIR = SCRIPTS_DIR.parent
REPO_ROOT = CORE_DIR.parent
TEMPLATES_DIR = CORE_DIR / "templates"
NODE_DIR = CORE_DIR / "node"
PLANTILLA_DIR = CORE_DIR / "plantilla_materia"
MATERIAS_DIR = REPO_ROOT / "materias"

VALID_ID_PREFIXES = ("tema-", "form-", "fig-", "ej-", "final-", "kw-")

HEADING_ANCHOR_RE = re.compile(
    r"^(#{1,6})\s+(.+?)\s*\{#([a-zA-Z0-9_-]+)\}\s*$"
)
HEADING_PLAIN_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FORMULA_OPEN_RE = re.compile(r"^:::\s*formula\s*\{#([a-zA-Z0-9_-]+)\}\s*$")
FORMULA_CLOSE_RE = re.compile(r"^:::\s*$")
FIG_ANCHOR_RE = re.compile(
    r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)\s*\{#([a-zA-Z0-9_-]+)\}"
)
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
KW_ITEM_RE = re.compile(
    r"^\s*[-*]\s+\*\*(.+?)\*\*\s*\{#(kw-[a-z0-9-]+)\}\s*:?\s*(.*)$"
)
GENERIC_ANCHOR_RE = re.compile(r"\{#([a-zA-Z0-9_-]+)\}")
INTERNAL_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(#([a-zA-Z0-9_-]+)\)")
SOURCE_LINE_RE = re.compile(r"^\s*>\s*📚\s*\*\*Fuente:\*\*\s*(.+)$")
EVAL_LINE_RE = re.compile(r"^\s*>\s*📝\s*\*\*Evaluado en finales:\*\*\s*(.*)$")


def configure_utf8_stdio() -> None:
    """Garantiza salida UTF-8 en Windows PowerShell."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def strip_accents(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def slugify_filename(text: str) -> str:
    """Convierte un título en nombre de archivo seguro ASCII con guiones bajos."""
    ascii_text = strip_accents(text)
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", ascii_text).strip("_")
    return cleaned or "Materia"


def slugify_id(text: str) -> str:
    """Convierte texto en slug de ancla (minúsculas y guiones medios)."""
    ascii_text = strip_accents(text).lower()
    cleaned = re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
    return cleaned or "item"


def resolve_subject_dir(arg: str) -> Path:
    """Resuelve la carpeta de una materia desde ruta absoluta, relativa o slug."""
    candidate = Path(arg)
    if candidate.is_dir():
        return candidate.resolve()
    under_materias = MATERIAS_DIR / arg
    if under_materias.is_dir():
        return under_materias.resolve()
    under_repo = REPO_ROOT / arg
    if under_repo.is_dir():
        return under_repo.resolve()
    raise FileNotFoundError(
        f"No se encontró la carpeta de la materia '{arg}'. "
        f"Verificá que exista bajo '{MATERIAS_DIR}'."
    )


def get_subject_title(subject_dir: Path) -> str:
    """Obtiene el nombre legible de la materia desde 00_REGLAS_MATERIA.md o la carpeta."""
    rules_file = subject_dir / "00_REGLAS_MATERIA.md"
    if rules_file.is_file():
        content = rules_file.read_text(encoding="utf-8-sig", errors="replace")
        match = re.search(
            r"^\s*-\s*\*\*Nombre de la materia:\*\*\s*(.+)$",
            content,
            flags=re.MULTILINE,
        )
        if match:
            raw = match.group(1).strip()
            # Descartar texto placeholder de la plantilla
            if raw and not raw.startswith("*(") and "completar" not in raw.lower():
                raw = raw.strip("*_ `")
                if raw:
                    return raw
    # Fallback desde nombre de carpeta (quitando prefijo numérico 01_)
    name = re.sub(r"^\d+[_-]+", "", subject_dir.name)
    name = re.sub(r"[_-]+", " ", name).strip()
    return name.title() if name else subject_dir.name


def iter_content_markdown_files(subject_dir: Path) -> list[Path]:
    """Devuelve los .md del contenido compilable en orden determinista (Índices al inicio)."""
    files: list[Path] = []
    for subdir_name in ("04_indices", "02_fases", "03_examenes_resueltos"):
        subdir = subject_dir / subdir_name
        if not subdir.is_dir():
            continue
        md_files = sorted(
            p for p in subdir.glob("*.md") if p.is_file() and not p.name.startswith(".")
        )
        files.extend(md_files)
    return files


def strip_fenced_code_preserve_lines(text: str) -> str:
    """Reemplaza bloques cercados ``` / ~~~ por líneas vacías manteniendo números de línea."""
    lines = text.splitlines()
    out: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in lines:
        stripped = line.lstrip()
        if not in_fence:
            m = re.match(r"^(`{3,}|~{3,})", stripped)
            if m:
                in_fence = True
                fence_char = m.group(1)[0]
                fence_len = len(m.group(1))
                out.append("")
            else:
                out.append(line)
        else:
            if re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}\s*$", stripped):
                in_fence = False
                fence_char = ""
                fence_len = 0
            out.append("")
    return "\n".join(out)


def find_system_browser() -> tuple[str | None, str | None]:
    """Detecta navegador Chromium disponible (Playwright channel o ruta ejecutable)."""
    candidates: list[tuple[str | None, str]] = [
        ("msedge", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        ("msedge", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
        ("chrome", r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        ("chrome", r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        (
            "chrome",
            os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
        ),
    ]
    for channel, path_str in candidates:
        if path_str and Path(path_str).is_file():
            return channel, path_str

    for cmd, channel in (
        ("msedge", "msedge"),
        ("microsoft-edge", "msedge"),
        ("google-chrome", "chrome"),
        ("chromium", None),
        ("chromium-browser", None),
    ):
        found = shutil.which(cmd)
        if found:
            return channel, found

    return None, None


def is_valid_anchor_id(anchor_id: str) -> bool:
    """Comprueba que el ID cumpla la convención de prefijos y formato."""
    if not re.match(r"^[a-z0-9][a-z0-9-]*$", anchor_id):
        return False
    return anchor_id.startswith(VALID_ID_PREFIXES)
