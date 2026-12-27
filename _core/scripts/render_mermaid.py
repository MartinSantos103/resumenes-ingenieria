"""Compila diagramas Mermaid (.mmd) a SVG offline usando Mermaid local + Edge headless.

Usa `flowchart: { htmlLabels: false }` para emitir texto SVG nativo sin <foreignObject>,
garantizando máxima fidelidad en navegadores móviles y exportación PDF.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from common import NODE_DIR, configure_utf8_stdio, find_system_browser


def render_mermaid_to_svg(
    mmd_text: str,
    out_svg: Path,
    theme: str = "neutral",
) -> None:
    from playwright.sync_api import sync_playwright

    mermaid_js = NODE_DIR / "node_modules" / "mermaid" / "dist" / "mermaid.min.js"
    if not mermaid_js.is_file():
        raise FileNotFoundError(
            f"No se encontró mermaid.min.js en {mermaid_js}. "
            "Ejecutá `npm install --prefix _core\\node`."
        )

    channel, exe_path = find_system_browser()
    launch_kwargs: dict = {"headless": True}
    if channel:
        launch_kwargs["channel"] = channel
    elif exe_path:
        launch_kwargs["executable_path"] = exe_path

    html_shell = """<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><style>
  body { margin: 0; padding: 16px; background: transparent; font-family: "Segoe UI", Inter, system-ui, sans-serif; }
</style></head>
<body><div id="stage"></div></body>
</html>"""

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(**launch_kwargs)
        except Exception:
            browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        page.set_content(html_shell)
        page.add_script_tag(path=str(mermaid_js))

        svg_str: str = page.evaluate(
            r"""async ({ code, theme }) => {
                mermaid.initialize({
                    startOnLoad: false,
                    securityLevel: "loose",
                    theme: theme,
                    fontFamily: "Segoe UI, Inter, system-ui, -apple-system, sans-serif",
                    flowchart: { htmlLabels: false, useMaxWidth: true, curve: "basis" },
                    sequence: { useMaxWidth: true },
                    state: { useMaxWidth: true },
                    themeVariables: { fontSize: "15px" }
                });
                const { svg } = await mermaid.render("mmd_graph", code);
                const stage = document.getElementById("stage");
                stage.innerHTML = svg;
                const el = stage.querySelector("svg");
                if (!el) throw new Error("Mermaid no devolvió un nodo <svg>.");

                // Asegurar viewBox limpio y sin dimensiones fijas que rompan móviles
                if (!el.getAttribute("viewBox")) {
                    const box = el.getBBox();
                    const pad = 12;
                    el.setAttribute(
                        "viewBox",
                        `${(box.x - pad).toFixed(2)} ${(box.y - pad).toFixed(2)} ${(box.width + pad * 2).toFixed(2)} ${(box.height + pad * 2).toFixed(2)}`
                    );
                }
                el.removeAttribute("width");
                el.removeAttribute("height");
                const styleAttr = el.getAttribute("style") || "";
                const cleanedStyle = styleAttr
                    .replace(/max-width\s*:[^;]+;?/gi, "")
                    .replace(/width\s*:[^;]+;?/gi, "")
                    .trim();
                if (cleanedStyle) {
                    el.setAttribute("style", cleanedStyle);
                } else {
                    el.removeAttribute("style");
                }
                return el.outerHTML;
            }""",
            {"code": mmd_text, "theme": theme},
        )
        browser.close()

    # Limpieza de declaración y guardado UTF-8
    svg_str = svg_str.strip()
    if not svg_str.startswith("<?xml"):
        svg_str = '<?xml version="1.0" encoding="UTF-8"?>\n' + svg_str
    # Garantizar xmlns
    if "xmlns=" not in svg_str[:250]:
        svg_str = re.sub(
            r"<svg\b",
            '<svg xmlns="http://www.w3.org/2000/svg"',
            svg_str,
            count=1,
        )

    out_svg.parent.mkdir(parents=True, exist_ok=True)
    out_svg.write_text(svg_str + "\n", encoding="utf-8")


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Compila un diagrama Mermaid (.mmd) a SVG limpio offline."
    )
    parser.add_argument("input_mmd", help="Ruta al archivo .mmd de entrada.")
    parser.add_argument("output_svg", help="Ruta al archivo .svg de salida.")
    parser.add_argument(
        "--theme",
        default="neutral",
        choices=["default", "neutral", "forest", "base"],
        help="Tema de Mermaid (por defecto: neutral).",
    )
    args = parser.parse_args()

    in_path = Path(args.input_mmd)
    if not in_path.is_file():
        print(f"ERROR: No existe {in_path}", file=sys.stderr)
        return 1

    try:
        mmd_code = in_path.read_text(encoding="utf-8")
        render_mermaid_to_svg(mmd_code, Path(args.output_svg), theme=args.theme)
    except Exception as exc:
        print(f"ERROR al renderizar Mermaid: {exc}", file=sys.stderr)
        return 1

    print(f"OK: SVG generado en {args.output_svg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
