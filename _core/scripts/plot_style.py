"""Utilidades de estilo y exportación SVG limpia para Matplotlib en Ingeniería."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

PALETTE = {
    "primary": "#1d4ed8",    # Azul ingeniería
    "secondary": "#dc2626",  # Rojo señal / error
    "tertiary": "#059669",   # Verde estabilidad / cota
    "accent": "#d97706",     # Ámbar referencia
    "purple": "#7c3aed",
    "slate": "#334155",
    "grid": "#cbd5e1",
    "bg": "#ffffff",
}


def setup_style() -> None:
    """Configura rcParams legibles en escritorio, móvil y PDF."""
    import matplotlib as mpl

    mpl.rcParams.update(
        {
            "figure.facecolor": "none",
            "axes.facecolor": "#ffffff",
            "axes.edgecolor": "#475569",
            "axes.linewidth": 1.0,
            "axes.grid": True,
            "grid.color": PALETTE["grid"],
            "grid.linestyle": "--",
            "grid.linewidth": 0.7,
            "grid.alpha": 0.75,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "font.family": "sans-serif",
            "font.sans-serif": ["Segoe UI", "DejaVu Sans", "Arial", "Helvetica"],
            "font.size": 11,
            "axes.titlesize": 12.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 11,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "legend.fontsize": 10,
            "legend.frameon": True,
            "legend.facecolor": "#ffffff",
            "legend.edgecolor": "#cbd5e1",
            "lines.linewidth": 2.0,
            "svg.fonttype": "none",  # Texto SVG nativo y escalable
        }
    )


def normalize_svg_viewbox(svg_path: Path) -> None:
    """Asegura viewBox positivo y elimina width/height fijos del nodo raíz <svg>."""
    raw = svg_path.read_text(encoding="utf-8")
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    root = ET.fromstring(raw)

    vb = root.attrib.get("viewBox")
    if not vb:
        w_m = re.match(r"([0-9.]+)", root.attrib.get("width", ""))
        h_m = re.match(r"([0-9.]+)", root.attrib.get("height", ""))
        if w_m and h_m:
            root.attrib["viewBox"] = f"0 0 {w_m.group(1)} {h_m.group(1)}"

    root.attrib.pop("width", None)
    root.attrib.pop("height", None)
    xml_out = ET.tostring(root, encoding="unicode", xml_declaration=True)
    svg_path.write_text(xml_out + "\n", encoding="utf-8")


def save_svg(fig: Any, out_path: str | Path, pad_inches: float = 0.14) -> Path:
    """Guarda una figura Matplotlib como SVG responsive con viewBox normalizado."""
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(
        target,
        format="svg",
        bbox_inches="tight",
        pad_inches=pad_inches,
        transparent=True,
    )
    normalize_svg_viewbox(target)
    return target
