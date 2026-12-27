"""Crea una nueva carpeta de materia a partir de _core/plantilla_materia/."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

from common import (
    MATERIAS_DIR,
    PLANTILLA_DIR,
    configure_utf8_stdio,
    slugify_filename,
)


def normalize_folder_slug(raw: str) -> str:
    slug = slugify_filename(raw).lower()
    slug = re.sub(r"_+", "_", slug).strip("_")
    if not slug:
        raise ValueError("El nombre de carpeta no puede quedar vacío.")
    return slug


def create_subject(slug: str, title: str | None = None, force: bool = False) -> Path:
    folder_name = normalize_folder_slug(slug)
    target = MATERIAS_DIR / folder_name

    if target.exists():
        if not force:
            raise FileExistsError(
                f"La materia '{target}' ya existe. Usá --force solo si querés sobrescribirla."
            )
        shutil.rmtree(target)

    shutil.copytree(PLANTILLA_DIR, target)

    if title:
        rules_path = target / "00_REGLAS_MATERIA.md"
        if rules_path.is_file():
            text = rules_path.read_text(encoding="utf-8")
            updated = re.sub(
                r"(-\s*\*\*Nombre de la materia:\*\*).*",
                rf"\1 {title.strip()}",
                text,
                count=1,
            )
            rules_path.write_text(updated, encoding="utf-8")

    estado_path = target / "01_plan" / "estado.json"
    estado = {
        "schema_version": 1,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "updated_at": None,
        "has_exams": False,
        "files": {},
    }
    estado_path.write_text(
        json.dumps(estado, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return target


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Instancia una nueva carpeta de materia desde _core/plantilla_materia/."
    )
    parser.add_argument(
        "slug",
        help="Nombre de carpeta bajo materias/ (ej. 01_analisis_numerico).",
    )
    parser.add_argument(
        "--title",
        "-t",
        default=None,
        help="Nombre completo legible de la materia (se escribe en 00_REGLAS_MATERIA.md).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Sobrescribe la carpeta si ya existe (¡elimina contenido previo!).",
    )
    args = parser.parse_args()

    try:
        created = create_subject(args.slug, args.title, args.force)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"OK: Materia creada en {created}")
    print("Siguientes pasos:")
    print(f"  1. Copiá apuntes/libros en: {created / '00_fuentes' / 'bibliografia'}")
    print(f"  2. Copiá finales/parciales en: {created / '00_fuentes' / 'examenes'}")
    print(f"  3. (Opcional) Editá reglas en: {created / '00_REGLAS_MATERIA.md'}")
    print("  4. Ejecutá /01-ingesta en Antigravity indicando esta materia.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
