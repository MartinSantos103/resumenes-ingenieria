"""Compilador principal del sistema universal de Resúmenes de Ingeniería.

Genera en `<materia>/dist/`:
  1. `Resumen_<Slug>.html`  — Archivo único 100% autocontenido (SVGs inline con IDs
                              prefijados, KaTeX pre-renderizado + fuentes WOFF2 base64,
                              Pygments inline, responsive PC + móvil, funcional sin JS).
  2. `Resumen_<Slug>.pdf`   — A4 con marcadores navegables y `<details>` expandidos.
  3. `Formulas_<Slug>.pdf`  — Hoja de fórmulas compacta (2 columnas) con bloques `#form-`.

Además:
  - Actualiza automáticamente el catálogo en el `README.md` raíz.
  - Con `--verify-layout` audita en navegador headless escritorio (`1440x900`),
    móvil (`390x844`) y móvil sin JavaScript (`java_script_enabled=False`).
"""

from __future__ import annotations

import argparse
import base64
import html as html_lib
import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import OrderedDict
from datetime import datetime
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader
from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name

from common import (
    FIG_ANCHOR_RE,
    FORMULA_CLOSE_RE,
    FORMULA_OPEN_RE,
    HEADING_ANCHOR_RE,
    HEADING_PLAIN_RE,
    KW_ITEM_RE,
    NODE_DIR,
    SCRIPTS_DIR,
    TEMPLATES_DIR,
    configure_utf8_stdio,
    find_system_browser,
    get_subject_title,
    iter_content_markdown_files,
    resolve_subject_dir,
    slugify_filename,
    slugify_id,
)
from update_catalog import update_root_readme

# =============================================================================
# 1. KaTeX offline (render batch vía Node + CSS con WOFF2 embebido en base64)
# =============================================================================


def build_inlined_katex_css() -> str:
    """Lee katex.min.css e incrusta las fuentes .woff2 como data URIs base64."""
    katex_dist = NODE_DIR / "node_modules" / "katex" / "dist"
    css_path = katex_dist / "katex.min.css"
    if not css_path.is_file():
        raise FileNotFoundError(
            f"No se encontró {css_path}. Ejecutá `npm install --prefix _core\\node`."
        )

    css = css_path.read_text(encoding="utf-8")

    def _replace_font_face(match: re.Match[str]) -> str:
        block = match.group(0)
        woff2_m = re.search(r"url\((fonts/[^)]+\.woff2)\)", block)
        if not woff2_m:
            return block
        font_rel = woff2_m.group(1)
        font_file = katex_dist / font_rel
        if not font_file.is_file():
            return block
        b64 = base64.b64encode(font_file.read_bytes()).decode("ascii")
        # Reemplazar toda la lista src:... con únicamente el WOFF2 inline
        new_src = f'src:url("data:font/woff2;base64,{b64}") format("woff2")'
        return re.sub(r"src:[^;}]+", new_src, block, count=1)

    inlined = re.sub(r"@font-face\{[^}]+\}", _replace_font_face, css)
    return inlined


def render_katex_batch(items: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Pre-renderiza todas las expresiones LaTeX en una sola llamada a Node."""
    if not items:
        return {}
    script = SCRIPTS_DIR / "katex_render.mjs"
    proc = subprocess.run(
        ["node", str(script)],
        input=json.dumps(items, ensure_ascii=False).encode("utf-8"),
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        err_txt = proc.stderr.decode("utf-8", errors="replace")
        raise RuntimeError(f"Fallo al ejecutar katex_render.mjs: {err_txt}")
    return json.loads(proc.stdout.decode("utf-8"))


# =============================================================================
# 2. SVG inline con prefijado anti-colisión de IDs y normalización viewBox
# =============================================================================


def inline_and_prefix_svg(svg_path: Path, instance_idx: int) -> tuple[str, bool]:
    """Devuelve (svg_html_inline, is_theme_adaptive) con todos los IDs internos prefijados."""
    raw = svg_path.read_text(encoding="utf-8", errors="replace")
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")

    root = ET.fromstring(raw)
    prefix = f"{slugify_id(svg_path.stem)}_{instance_idx}__"

    # Recolectar todos los IDs declarados dentro de este SVG
    id_map: dict[str, str] = {}
    for elem in root.iter():
        old_id = elem.attrib.get("id")
        if old_id:
            new_id = f"{prefix}{old_id}"
            id_map[old_id] = new_id
            elem.attrib["id"] = new_id

    if id_map:
        # Ordenar de más largo a más corto para evitar reemplazos parciales
        sorted_ids = sorted(id_map.keys(), key=len, reverse=True)
        escaped_group = "|".join(re.escape(i) for i in sorted_ids)
        url_re = re.compile(rf"url\(\s*(['\"]?)#({escaped_group})\1\s*\)")
        hash_ref_re = re.compile(rf"^#({escaped_group})$")
        css_id_re = re.compile(rf"#({escaped_group})(?![A-Za-z0-9_-])")

        for elem in root.iter():
            # Reescribir atributos que referencien IDs
            for attr_k, attr_v in list(elem.attrib.items()):
                if attr_k == "id":
                    continue
                new_v = attr_v
                if "url(" in new_v:
                    new_v = url_re.sub(
                        lambda m: f"url(#{id_map[m.group(2)]})", new_v
                    )
                local_attr = attr_k.split("}")[-1].lower()
                if local_attr == "href" and new_v.startswith("#"):
                    new_v = hash_ref_re.sub(lambda m: f"#{id_map[m.group(1)]}", new_v)
                elif local_attr in ("aria-labelledby", "aria-describedby"):
                    tokens = new_v.split()
                    new_v = " ".join(id_map.get(tok, tok) for tok in tokens)
                if new_v != attr_v:
                    elem.attrib[attr_k] = new_v

            # Reescribir selectores #id dentro de <style> (muy común en Mermaid)
            local_tag = elem.tag.split("}")[-1].lower()
            if local_tag == "style" and elem.text:
                elem.text = css_id_re.sub(
                    lambda m: f"#{id_map[m.group(1)]}", elem.text
                )

    # Asegurar viewBox y remover dimensiones fijas en px que rompen móviles
    if not root.attrib.get("viewBox"):
        w_m = re.match(r"([0-9.]+)", root.attrib.get("width", ""))
        h_m = re.match(r"([0-9.]+)", root.attrib.get("height", ""))
        if w_m and h_m:
            root.attrib["viewBox"] = f"0 0 {w_m.group(1)} {h_m.group(1)}"

    root.attrib.pop("width", None)
    root.attrib.pop("height", None)

    style_val = root.attrib.get("style", "")
    if style_val:
        cleaned_style = re.sub(r"(?:max-)?width\s*:[^;]+;?", "", style_val, flags=re.I).strip()
        if cleaned_style:
            root.attrib["style"] = cleaned_style
        else:
            root.attrib.pop("style", None)

    is_adaptive = root.attrib.get("data-theme-adaptive", "").lower() == "true"
    root.attrib["role"] = "img"
    existing_cls = root.attrib.get("class", "").strip()
    root.attrib["class"] = f"{existing_cls} embedded-svg".strip()

    svg_str = ET.tostring(root, encoding="unicode")
    return svg_str, is_adaptive


# =============================================================================
# 3. Markdown + Pygments + Fórmulas + Figuras + TOC estático
# =============================================================================


def build_pygments_css() -> str:
    light = HtmlFormatter(style="default", cssclass="highlight").get_style_defs(
        ".code-wrap .highlight"
    )
    dark_rules = HtmlFormatter(style="monokai", cssclass="highlight").get_style_defs(
        ".code-wrap .highlight"
    )
    # Scope para modo oscuro explícito y preferencia de sistema
    dark_explicit = "\n".join(
        f':root[data-theme="dark"] {ln}' if ln.startswith(".code-wrap") else ln
        for ln in dark_rules.splitlines()
    )
    dark_media = (
        "@media (prefers-color-scheme: dark) {\n"
        + "\n".join(
            f':root:not([data-theme="light"]) {ln}' if ln.startswith(".code-wrap") else ln
            for ln in dark_rules.splitlines()
        )
        + "\n}"
    )
    return f"{light}\n{dark_explicit}\n{dark_media}\n"


def _highlight_code_block(code: str, lang: str) -> str:
    lang_clean = (lang or "").strip()
    try:
        lexer = get_lexer_by_name(lang_clean) if lang_clean else TextLexer()
    except Exception:
        lexer = TextLexer()
    formatter = HtmlFormatter(nowrap=False, cssclass="highlight")
    highlighted = highlight(code, lexer, formatter)
    label = html_lib.escape(lang_clean.upper() if lang_clean else "TEXTO")
    return f'<div class="code-wrap"><div class="code-lang-bar">{label}</div>{highlighted}</div>\n'


def create_markdown_renderer() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True, "linkify": False, "typographer": False})
    md.enable("table")
    md.enable("strikethrough")

    def _render_fence(tokens, idx, _options, _env):
        token = tokens[idx]
        info = (token.info or "").strip()
        lang = info.split()[0] if info else ""
        return _highlight_code_block(token.content, lang)

    md.renderer.rules["fence"] = _render_fence
    return md


def normalize_markdown_blocks(text: str) -> str:
    """Normaliza <details> y separa citas consecutivas 📚 Fuente y 📝 Evaluado."""
    text = re.sub(r"(<details\b[^>]*>\s*<summary>.*?</summary>)\s*\n(?!\n)", r"\1\n\n", text, flags=re.DOTALL | re.I)
    text = re.sub(r"(?<!\n)\n(\s*</details>)", r"\n\n\1", text, flags=re.I)
    # Separar blockquote de Fuente y Evaluado en finales si están en líneas consecutivas
    text = re.sub(
        r"(^\s*>\s*📚\s*\*\*Fuente:\*\*[^\n]+)\n(^\s*>\s*📝\s*\*\*Evaluado en finales:\*\*)",
        r"\1\n\n\2",
        text,
        flags=re.MULTILINE,
    )
    return text


class MathCollector:
    """Extrae y protege expresiones LaTeX antes de parsear Markdown."""

    def __init__(self) -> None:
        self.items: list[dict[str, Any]] = []
        self._by_key: dict[tuple[str, bool], str] = {}
        self.rendered: dict[str, dict[str, Any]] = {}

    def _register(self, tex: str, display: bool) -> str:
        key = (tex, display)
        if key in self._by_key:
            return self._by_key[key]
        mid = f"M{len(self.items)}"
        self.items.append({"id": mid, "tex": tex, "displayMode": display})
        self._by_key[key] = mid
        return mid

    def protect_markdown(self, md_text: str) -> str:
        # 1. Proteger bloques cercados y código inline
        fences: list[str] = []
        inline_codes: list[str] = []

        def _store_fence(m: re.Match[str]) -> str:
            idx = len(fences)
            fences.append(m.group(0))
            return f"ZZCODEFENCE{idx}ZZ"

        def _store_inline(m: re.Match[str]) -> str:
            idx = len(inline_codes)
            inline_codes.append(m.group(0))
            return f"ZZINLINECODE{idx}ZZ"

        text = re.sub(r"(?m)^(`{3,}|~{3,})[^\n]*\n[\s\S]*?^\1[ \t]*$", _store_fence, md_text)
        text = re.sub(r"`[^`\n]+`", _store_inline, text)

        # 2. Display math $$...$$
        def _store_display(m: re.Match[str]) -> str:
            tex = m.group(1).strip()
            mid = self._register(tex, True)
            return f"\n\nZZMATHBLOCK_{mid}ZZ\n\n"

        text = re.sub(r"(?<!\\)\$\$([\s\S]+?)(?<!\\)\$\$", _store_display, text)

        # 3. Inline math $...$
        def _store_inline_math(m: re.Match[str]) -> str:
            tex = m.group(1).strip()
            mid = self._register(tex, False)
            return f"ZZMATHINLINE_{mid}ZZ"

        text = re.sub(
            r"(?<!\\)(?<!\$)\$(?!\$)(?!\s)([^\n$]+?)(?<!\s)(?<!\\)\$(?!\$)",
            _store_inline_math,
            text,
        )

        # 4. Restaurar código
        for idx, code_str in enumerate(inline_codes):
            text = text.replace(f"ZZINLINECODE{idx}ZZ", code_str)
        for idx, fence_str in enumerate(fences):
            text = text.replace(f"ZZCODEFENCE{idx}ZZ", fence_str)
        return text

    def compile_all(self) -> list[str]:
        self.rendered = render_katex_batch(self.items)
        errors: list[str] = []
        for mid, res in self.rendered.items():
            if res.get("error"):
                errors.append(f"{mid}: {res['error']}")
        return errors

    def plain_text_from_placeholders(self, text: str) -> str:
        """Convierte placeholders ZZMATH... a texto plano limpio (seguro para atributos HTML)."""
        tex_by_id = {it["id"]: it["tex"] for it in self.items}

        def _repl(m: re.Match[str]) -> str:
            raw_tex = tex_by_id.get(m.group(1), "")
            return re.sub(r"\\[a-zA-Z]+|[{}]", "", raw_tex).strip()

        return re.sub(r"ZZMATH(?:BLOCK|INLINE)_(M\d+)ZZ", _repl, text)

    def inject_html(self, html_str: str) -> str:
        def _repl_block(m: re.Match[str]) -> str:
            mid = m.group(1)
            khtml = self.rendered.get(mid, {}).get("html", "")
            return f'<div class="math-block" role="region" aria-label="Ecuación">{khtml}</div>'

        def _repl_inline(m: re.Match[str]) -> str:
            mid = m.group(1)
            khtml = self.rendered.get(mid, {}).get("html", "")
            return f'<span class="math-inline">{khtml}</span>'

        html_str = re.sub(r"<p>\s*ZZMATHBLOCK_(M\d+)ZZ\s*</p>", _repl_block, html_str)
        html_str = re.sub(r"ZZMATHBLOCK_(M\d+)ZZ", _repl_block, html_str)
        html_str = re.sub(r"ZZMATHINLINE_(M\d+)ZZ", _repl_inline, html_str)
        return html_str


def postprocess_html(html_str: str, math_collector: MathCollector) -> str:
    """Envuelve tablas, clasifica callouts y asegura anclas en glosario."""
    # 1. Tablas en .table-wrap
    html_str = re.sub(
        r"(<table\b[\s\S]*?</table>)",
        r'<div class="table-wrap">\1</div>',
        html_str,
    )

    # 2. Clasificar blockquotes especiales (🌐, 📚, 📝)
    def _classify_bq(m: re.Match[str]) -> str:
        inner = m.group(1)
        if "🌐" in inner[:120]:
            return f'<blockquote class="callout-web">{inner}</blockquote>'
        if "📚" in inner[:120]:
            return f'<blockquote class="callout-source">{inner}</blockquote>'
        if "📝" in inner[:120]:
            return f'<blockquote class="callout-eval">{inner}</blockquote>'
        return m.group(0)

    html_str = re.sub(r"<blockquote>([\s\S]*?)</blockquote>", _classify_bq, html_str)

    # 3. Asegurar <li id="kw-..." data-kw="..."> en glosario sin placeholders en atributos
    def _kw_li(m: re.Match[str]) -> str:
        term = m.group(1)
        kw_id = m.group(2)
        rest = m.group(3)
        clean_term = math_collector.plain_text_from_placeholders(re.sub(r"<[^>]+>", "", term)).strip()
        safe_kw = html_lib.escape(clean_term, quote=True)
        return f'<li id="{kw_id}" data-kw="{safe_kw}"><strong>{term}</strong>{rest}</li>'

    html_str = re.sub(
        r"<li>\s*<strong>(.*?)</strong>\s*\{#(kw-[a-z0-9-]+)\}(.*?)</li>",
        _kw_li,
        html_str,
        flags=re.DOTALL,
    )

    return html_str


def compile_subject_documents(subject_dir: Path) -> dict[str, Any]:
    md_files = iter_content_markdown_files(subject_dir)
    if not md_files:
        raise RuntimeError(
            f"No hay archivos .md compilables en {subject_dir} (04_indices/, 02_fases/, 03_examenes_resueltos/)."
        )

    math_collector = MathCollector()
    md_renderer = create_markdown_renderer()

    used_ids: set[str] = set()
    toc_units: list[dict[str, Any]] = []
    formula_cards: list[dict[str, Any]] = []
    figure_counter = 0
    html_sections: list[str] = []
    finals_anchor: str | None = None
    glossary_anchor: str | None = None

    def _unique_id(base: str) -> str:
        cand = base
        k = 2
        while cand in used_ids:
            cand = f"{base}-{k}"
            k += 1
        used_ids.add(cand)
        return cand

    for md_path in md_files:
        raw_text = md_path.read_text(encoding="utf-8-sig", errors="replace")
        raw_text = normalize_markdown_blocks(raw_text)
        lines = raw_text.splitlines()

        unit_title = md_path.stem
        unit_id: str | None = None
        current_toc_unit: dict[str, Any] | None = None
        current_topic_title: str | None = None

        # Preprocesar bloques ::: formula, encabezados {#id} y figuras ![...](...){#fig-...}
        out_lines: list[str] = []
        formula_placeholders: dict[str, dict[str, Any]] = {}
        figure_placeholders: dict[str, str] = {}
        heading_placeholders: dict[str, tuple[int, str, str]] = {}

        in_fence = False
        fence_char = ""
        fence_len = 0
        i = 0
        n = len(lines)

        while i < n:
            line = lines[i]
            stripped = line.lstrip()

            # Respetar bloques de código cercados sin alterar su interior
            if not in_fence:
                fm_code = re.match(r"^(`{3,}|~{3,})", stripped)
                if fm_code:
                    in_fence = True
                    fence_char = fm_code.group(1)[0]
                    fence_len = len(fm_code.group(1))
                    out_lines.append(line)
                    i += 1
                    continue
            else:
                if re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}\s*$", stripped):
                    in_fence = False
                out_lines.append(line)
                i += 1
                continue

            # 1. Bloque ::: formula {#form-...}
            f_open = FORMULA_OPEN_RE.match(line.strip())
            if f_open:
                form_id = f_open.group(1)
                used_ids.add(form_id)
                block_lines: list[str] = []
                i += 1
                while i < n and not FORMULA_CLOSE_RE.match(lines[i].strip()):
                    block_lines.append(lines[i])
                    i += 1
                body_md = "\n".join(block_lines).strip()
                title = form_id
                for bl in block_lines:
                    bm = re.match(r"^\s*\*\*(.+?)\*\*\s*$", bl)
                    if bm:
                        title = bm.group(1).strip()
                        break

                protected_body = math_collector.protect_markdown(body_md)
                body_html_raw = md_renderer.render(protected_body)
                ph = f"ZZFORMULACARD_{len(formula_cards)}ZZ"
                card_info = {
                    "id": form_id,
                    "title": title,
                    "unit": unit_title,
                    "topic_title": current_topic_title,
                    "body_html_raw": body_html_raw,
                }
                formula_cards.append(card_info)
                formula_placeholders[ph] = card_info
                out_lines.append(f"\n{ph}\n")
                i += 1
                continue

            # 2. Encabezados (con o sin {#id})
            h_anch = HEADING_ANCHOR_RE.match(line)
            h_plain = HEADING_PLAIN_RE.match(line) if not h_anch else None
            if h_anch or h_plain:
                if h_anch:
                    level = len(h_anch.group(1))
                    htitle = h_anch.group(2).strip()
                    hid = h_anch.group(3).strip()
                    used_ids.add(hid)
                else:
                    assert h_plain is not None
                    level = len(h_plain.group(1))
                    htitle = h_plain.group(2).strip()
                    hid = _unique_id(f"sec-{slugify_id(htitle)}")

                title_prot = math_collector.protect_markdown(htitle)
                title_html = md_renderer.renderInline(title_prot)

                if level == 1:
                    unit_title = htitle
                    unit_id = hid
                    current_toc_unit = {"id": hid, "title_raw": title_html, "children": []}
                    toc_units.append(current_toc_unit)
                    if md_path.parent.name == "03_examenes_resueltos" and finals_anchor is None:
                        finals_anchor = hid
                else:
                    if current_toc_unit is None:
                        uid = _unique_id(f"sec-{slugify_id(md_path.stem)}")
                        current_toc_unit = {
                            "id": uid,
                            "title_raw": html_lib.escape(unit_title),
                            "children": [],
                        }
                        toc_units.append(current_toc_unit)
                    if level in (2, 3):
                        current_toc_unit["children"].append(
                            {"id": hid, "title_raw": title_html, "level": level}
                        )
                    if level == 2:
                        current_topic_title = htitle
                        if "glosario" in htitle.lower() and md_path.parent.name == "04_indices":
                            glossary_anchor = hid

                ph = f"ZZHEADING_{len(heading_placeholders)}ZZ"
                heading_placeholders[ph] = (level, title_html, hid)
                out_lines.append(f"\n{ph}\n")
                i += 1
                continue

            # 3. Figura SVG ![alt](path){#fig-...} + leyenda opcional en la línea siguiente
            fig_m = FIG_ANCHOR_RE.search(line)
            if fig_m and line.strip().startswith("!["):
                alt = fig_m.group(1).strip()
                rel_img = fig_m.group(2).strip()
                fig_id = fig_m.group(3).strip()
                used_ids.add(fig_id)

                caption_md = alt
                if i + 1 < n:
                    nxt = lines[i + 1].strip()
                    cm = re.match(r"^\*(.+)\*$", nxt)
                    if cm:
                        caption_md = cm.group(1).strip()
                        i += 1

                resolved_svg = (md_path.parent / rel_img).resolve()
                figure_counter += 1
                if resolved_svg.is_file() and resolved_svg.suffix.lower() == ".svg":
                    svg_inline, is_adaptive = inline_and_prefix_svg(resolved_svg, figure_counter)
                    frame_cls = "svg-frame adaptive-svg" if is_adaptive else "svg-frame"
                    cap_protected = math_collector.protect_markdown(caption_md)
                    cap_html = md_renderer.renderInline(cap_protected)
                    fig_html = (
                        f'<figure id="{fig_id}" class="svg-figure">\n'
                        f'  <div class="{frame_cls}">{svg_inline}</div>\n'
                        f'  <figcaption>{cap_html}</figcaption>\n'
                        f'</figure>'
                    )
                else:
                    fig_html = (
                        f'<figure id="{fig_id}" class="svg-figure">'
                        f'<div class="svg-frame"><em>SVG no encontrado: {html_lib.escape(rel_img)}</em></div>'
                        f'<figcaption>{html_lib.escape(caption_md)}</figcaption></figure>'
                    )

                ph = f"ZZFIGURE_{len(figure_placeholders)}ZZ"
                figure_placeholders[ph] = fig_html
                out_lines.append(f"\n{ph}\n")
                i += 1
                continue

            out_lines.append(line)
            i += 1

        section_md = "\n".join(out_lines)
        section_md = math_collector.protect_markdown(section_md)
        section_html = md_renderer.render(section_md)

        # Restaurar encabezados con IDs exactos (título ya renderizado inline)
        for ph, (level, title_html, hid) in heading_placeholders.items():
            h_tag = f'<h{level} id="{hid}">{title_html}</h{level}>'
            section_html = section_html.replace(f"<p>{ph}</p>", h_tag).replace(ph, h_tag)

        # Restaurar tarjetas de fórmulas
        for ph, card in formula_placeholders.items():
            safe_title = html_lib.escape(
                math_collector.plain_text_from_placeholders(card["title"]), quote=True
            )
            card_html = (
                f'<section id="{card["id"]}" class="formula-card" data-title="{safe_title}">\n'
                f'  <span class="formula-card-badge">Fórmula · #{card["id"]}</span>\n'
                f'  {card["body_html_raw"]}\n'
                f'</section>'
            )
            section_html = section_html.replace(f"<p>{ph}</p>", card_html).replace(ph, card_html)

        # Restaurar figuras SVG inline
        for ph, fig_html in figure_placeholders.items():
            section_html = section_html.replace(f"<p>{ph}</p>", fig_html).replace(ph, fig_html)

        section_html = postprocess_html(section_html, math_collector)
        section_kind = html_lib.escape(md_path.parent.name)
        html_sections.append(
            f'<section class="doc-unit" data-section-kind="{section_kind}" data-source="{html_lib.escape(md_path.name)}">\n'
            f'{section_html}\n'
            f'</section>'
        )

    # Pre-renderizar TODO el LaTeX en una sola llamada batch a KaTeX local
    katex_errors = math_collector.compile_all()
    if katex_errors:
        print("  [WARN] Errores KaTeX detectados:", file=sys.stderr)
        for ke in katex_errors:
            print(f"    - {ke}", file=sys.stderr)

    body_html = math_collector.inject_html("\n".join(html_sections))

    # Inyectar KaTeX también en los títulos del TOC lateral
    for u in toc_units:
        u["title"] = math_collector.inject_html(u.pop("title_raw"))
        for ch in u["children"]:
            ch["title"] = math_collector.inject_html(ch.pop("title_raw"))

    # Preparar fórmulas agrupadas por unidad para Hoja de Fórmulas PDF
    groups_map: OrderedDict[str, list[dict[str, Any]]] = OrderedDict()
    for card in formula_cards:
        rendered_body = math_collector.inject_html(card["body_html_raw"])
        groups_map.setdefault(card["unit"], []).append(
            {
                "id": card["id"],
                "title": card["title"],
                "topic_title": card["topic_title"],
                "body_html": rendered_body,
            }
        )
    formula_groups = [{"unit": u, "formulas": f_list} for u, f_list in groups_map.items()]

    return {
        "body_html": body_html,
        "toc": toc_units,
        "formula_groups": formula_groups,
        "total_formulas": len(formula_cards),
        "total_figures": figure_counter,
        "has_finals": finals_anchor is not None,
        "finals_anchor": finals_anchor,
        "glossary_anchor": glossary_anchor,
        "katex_errors": katex_errors,
    }


# =============================================================================
# 4. Exportación PDF (Playwright + Edge/Chrome con fallback CLI) y Layout Audit
# =============================================================================


def _launch_playwright_browser(p: Any) -> Any:
    channel, exe_path = find_system_browser()
    attempts: list[dict[str, Any]] = []
    if channel:
        attempts.append({"headless": True, "channel": channel})
    if exe_path:
        attempts.append({"headless": True, "executable_path": exe_path})
    attempts.append({"headless": True})

    last_exc: Exception | None = None
    for kwargs in attempts:
        try:
            return p.chromium.launch(**kwargs)
        except Exception as exc:
            last_exc = exc
    raise RuntimeError(f"No se pudo iniciar ningún navegador Chromium headless: {last_exc}")


def export_html_to_pdf(
    html_path: Path,
    pdf_path: Path,
    expand_details: bool = True,
    with_outline: bool = True,
    margins: dict[str, str] | None = None,
) -> bool:
    """Exporta un archivo HTML local a PDF vectorial con marcadores."""
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    file_url = html_path.resolve().as_uri()
    pdf_margins = margins or {"top": "15mm", "bottom": "16mm", "left": "14mm", "right": "14mm"}

    # Intento 1: Playwright + navegador del sistema
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = _launch_playwright_browser(p)
            page = browser.new_page(viewport={"width": 1280, "height": 900})
            page.goto(file_url, wait_until="load")
            if expand_details:
                page.evaluate("() => document.querySelectorAll('details').forEach(d => { d.open = true; })")
            page.emulate_media(media="print")
            pdf_kwargs: dict[str, Any] = {
                "path": str(pdf_path),
                "format": "A4",
                "print_background": True,
                "margin": pdf_margins,
            }
            if with_outline:
                pdf_kwargs["outline"] = True
                pdf_kwargs["tagged"] = True
            try:
                page.pdf(**pdf_kwargs)
            except TypeError:
                pdf_kwargs.pop("outline", None)
                pdf_kwargs.pop("tagged", None)
                page.pdf(**pdf_kwargs)
            browser.close()
        return True
    except Exception as pw_exc:
        print(f"  [WARN] Playwright PDF falló ({pw_exc}); intentando fallback CLI...", file=sys.stderr)

    # Intento 2: CLI directa de Edge/Chrome
    _, exe_path = find_system_browser()
    if exe_path:
        cmd = [
            exe_path,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path.resolve()}",
            file_url,
        ]
        res = subprocess.run(cmd, capture_output=True, check=False)
        if res.returncode == 0 and pdf_path.is_file() and pdf_path.stat().st_size > 0:
            return True

    print(
        "  [WARN] No se pudo generar PDF (no se encontró Edge/Chrome ni Playwright Chromium). "
        "El archivo HTML autocontenido se generó igualmente. "
        "Instalá Microsoft Edge, Google Chrome o ejecutá `_core\\.venv\\Scripts\\playwright.exe install chromium`.",
        file=sys.stderr,
    )
    return False


def verify_html_layout(
    html_path: Path,
    screenshots_dir: Path | None = None,
) -> tuple[bool, list[str]]:
    """Audita el HTML en desktop, móvil y móvil sin JS (0 overflow, 0 KaTeX errors, 0 red externa)."""
    from playwright.sync_api import sync_playwright

    issues: list[str] = []
    file_url = html_path.resolve().as_uri()
    if screenshots_dir:
        screenshots_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = _launch_playwright_browser(p)

        configs = [
            ("desktop_1440", {"width": 1440, "height": 900}, True),
            ("mobile_390", {"width": 390, "height": 844}, True),
            ("mobile_390_nojs", {"width": 390, "height": 844}, False),
        ]

        for label, vp, js_enabled in configs:
            context = browser.new_context(viewport=vp, java_script_enabled=js_enabled)
            page = context.new_page()
            external_reqs: list[str] = []
            console_errs: list[str] = []

            page.on(
                "request",
                lambda req: external_reqs.append(req.url)
                if req.url.startswith(("http://", "https://"))
                else None,
            )
            page.on(
                "pageerror",
                lambda err: console_errs.append(str(err)),
            )

            page.goto(file_url, wait_until="load")
            page.wait_for_timeout(150)

            # En modo no-JS evaluamos vía Python/CDP (page.evaluate corre incluso con JS deshabilitado en página)
            metrics = page.evaluate(
                """() => {
                    const sw = document.documentElement.scrollWidth;
                    const iw = window.innerWidth;
                    const katexErrs = document.querySelectorAll('.katex-error').length;
                    const svgs = Array.from(document.querySelectorAll('.svg-frame svg'));
                    const badSvgs = [];
                    svgs.forEach((s, idx) => {
                        const r = s.getBoundingClientRect();
                        if (r.width <= 0 || r.height <= 0) {
                            badSvgs.push(`SVG #${idx} sin dimensiones (${r.width}x${r.height})`);
                        } else if (r.right > iw + 4) {
                            badSvgs.push(`SVG #${idx} desborda viewport (right=${r.right.toFixed(1)} > ${iw})`);
                        }
                    });
                    // Comprobar unicidad de IDs internos en SVGs inline
                    const idCounts = {};
                    document.querySelectorAll('[id]').forEach(el => {
                        const id = el.getAttribute('id');
                        idCounts[id] = (idCounts[id] || 0) + 1;
                    });
                    const dupDomIds = Object.keys(idCounts).filter(k => idCounts[k] > 1);
                    return { sw, iw, katexErrs, svgCount: svgs.length, badSvgs, dupDomIds };
                }"""
            )

            if external_reqs:
                issues.append(f"[{label}] Peticiones externas detectadas (no 100% offline): {external_reqs[:3]}")
            if console_errs:
                issues.append(f"[{label}] Errores JS en consola: {console_errs[:3]}")
            if metrics["sw"] > metrics["iw"] + 1:
                issues.append(f"[{label}] Desborde horizontal: scrollWidth={metrics['sw']} > innerWidth={metrics['iw']}")
            if metrics["katexErrs"] > 0:
                issues.append(f"[{label}] {metrics['katexErrs']} error(es) de render KaTeX (.katex-error)")
            for bs in metrics["badSvgs"]:
                issues.append(f"[{label}] {bs}")
            if metrics["dupDomIds"]:
                issues.append(f"[{label}] IDs duplicados en el DOM: {metrics['dupDomIds'][:5]}")

            # Capturas y pruebas interactivas
            if screenshots_dir and label == "desktop_1440":
                page.screenshot(path=str(screenshots_dir / "desktop_light.png"), full_page=False)
                page.evaluate("() => document.documentElement.setAttribute('data-theme', 'dark')")
                page.wait_for_timeout(120)
                page.screenshot(path=str(screenshots_dir / "desktop_dark.png"), full_page=False)

            if label == "mobile_390":
                if screenshots_dir:
                    page.screenshot(path=str(screenshots_dir / "mobile_light.png"), full_page=False)

                # Probar drawer móvil
                page.click("label.mobile-menu-btn")
                page.wait_for_timeout(260)
                if screenshots_dir:
                    page.screenshot(path=str(screenshots_dir / "mobile_drawer.png"), full_page=False)
                page.click("label.toc-close-mobile")
                page.wait_for_timeout(200)

                # Probar <details class="solucion"> y modo oscuro
                first_summary = page.locator("details.solucion > summary").first
                if first_summary.count() > 0:
                    first_summary.scroll_into_view_if_needed()
                    first_summary.click()
                    page.wait_for_timeout(150)

                page.evaluate("() => document.documentElement.setAttribute('data-theme', 'dark')")
                page.wait_for_timeout(120)
                if screenshots_dir:
                    page.screenshot(path=str(screenshots_dir / "mobile_dark_details.png"), full_page=False)

                # Probar salto interno + botón "↩ Volver"
                internal_link = page.locator(".content a[href^='#tema-'], .content a[href^='#form-'], .content a[href^='#fig-']").first
                if internal_link.count() > 0:
                    internal_link.scroll_into_view_if_needed()
                    internal_link.click()
                    page.wait_for_timeout(250)
                    btn_visible = page.locator("#jump-back-btn").is_visible()
                    if not btn_visible:
                        issues.append("[mobile_390] El botón flotante '↩ Volver' no apareció tras un salto interno.")
                    else:
                        if screenshots_dir:
                            page.screenshot(path=str(screenshots_dir / "mobile_jump_back.png"), full_page=False)
                        page.click("#jump-back-btn")
                        page.wait_for_timeout(200)

            if label == "mobile_390_nojs":
                # Verificar que el drawer CSS puro funciona SIN JavaScript
                page.click("label.mobile-menu-btn")
                page.wait_for_timeout(250)
                drawer_x = page.evaluate(
                    "() => document.querySelector('.sidebar').getBoundingClientRect().left"
                )
                if drawer_x < -5:
                    issues.append(f"[mobile_390_nojs] El drawer CSS puro no abrió sin JS (left={drawer_x}).")

            context.close()

        browser.close()

    return (len(issues) == 0), issues


# =============================================================================
# 5. Orquestador CLI
# =============================================================================


def build_subject(
    subject_dir: Path,
    generate_pdf: bool = True,
    generate_formulas_pdf: bool = True,
    verify_layout: bool = False,
    screenshots_dir: Path | None = None,
    skip_catalog: bool = False,
) -> int:
    title = get_subject_title(subject_dir)
    slug = slugify_filename(title)
    built_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    print(f"=== Compilando materia: {title} ({subject_dir.name}) ===")
    compiled = compile_subject_documents(subject_dir)

    styles_css = (TEMPLATES_DIR / "styles.css").read_text(encoding="utf-8")
    app_js = (TEMPLATES_DIR / "app.js").read_text(encoding="utf-8")
    pygments_css = build_pygments_css()
    katex_css = build_inlined_katex_css()

    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)), autoescape=False)
    resumen_tpl = env.get_template("resumen.html.j2")
    final_html = resumen_tpl.render(
        title=title,
        built_at=built_at,
        styles_css=styles_css,
        pygments_css=pygments_css,
        katex_css=katex_css,
        app_js=app_js,
        toc=compiled["toc"],
        body_html=compiled["body_html"],
        has_finals=compiled["has_finals"],
        finals_anchor=compiled["finals_anchor"],
        glossary_anchor=compiled["glossary_anchor"],
        stats={
            "units": len(compiled["toc"]),
            "formulas": compiled["total_formulas"],
            "figures": compiled["total_figures"],
        },
    )

    dist_dir = subject_dir / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    html_out = dist_dir / f"Resumen_{slug}.html"
    html_out.write_text(final_html, encoding="utf-8")
    size_kb = html_out.stat().st_size / 1024
    print(f"  [OK] HTML autocontenido: {html_out.relative_to(subject_dir).as_posix()} ({size_kb:.1f} KB)")

    # PDF Completo
    if generate_pdf:
        pdf_out = dist_dir / f"Resumen_{slug}.pdf"
        ok_pdf = export_html_to_pdf(html_out, pdf_out, expand_details=True, with_outline=True)
        if ok_pdf:
            print(f"  [OK] PDF completo:       {pdf_out.relative_to(subject_dir).as_posix()} ({pdf_out.stat().st_size / 1024:.1f} KB)")

    # PDF Hoja de Fórmulas separada
    if generate_formulas_pdf and compiled["total_formulas"] > 0:
        formulas_tpl = env.get_template("formulas.html.j2")
        formulas_html = formulas_tpl.render(
            title=title,
            built_at=built_at,
            katex_css=katex_css,
            formula_groups=compiled["formula_groups"],
            total_formulas=compiled["total_formulas"],
        )
        formulas_pdf_out = dist_dir / f"Formulas_{slug}.pdf"
        with tempfile.TemporaryDirectory() as tmpd:
            tmp_html = Path(tmpd) / f"Formulas_{slug}.html"
            tmp_html.write_text(formulas_html, encoding="utf-8")
            ok_fpdf = export_html_to_pdf(
                tmp_html,
                formulas_pdf_out,
                expand_details=True,
                with_outline=True,
                margins={"top": "11mm", "bottom": "12mm", "left": "11mm", "right": "11mm"},
            )
        if ok_fpdf:
            print(f"  [OK] Hoja de Fórmulas:   {formulas_pdf_out.relative_to(subject_dir).as_posix()} ({formulas_pdf_out.stat().st_size / 1024:.1f} KB)")
    elif generate_formulas_pdf:
        print("  [INFO] Sin bloques `::: formula {#form-...}`; se omite Formulas_<Materia>.pdf.")

    # Actualizar catálogo en README.md raíz
    if not skip_catalog:
        update_root_readme()

    # Auditoría automatizada de layout (desktop + móvil + móvil sin JS)
    if verify_layout:
        print("  Ejecutando auditoría de layout (desktop 1440x900, móvil 390x844, móvil sin JS)...")
        ok_layout, issues = verify_html_layout(html_out, screenshots_dir=screenshots_dir)
        if not ok_layout:
            print("  [ERROR] Defectos de layout detectados:", file=sys.stderr)
            for iss in issues:
                print(f"    - {iss}", file=sys.stderr)
            return 1
        print("  [OK] Auditoría visual/layout: 0 desbordes, 0 errores KaTeX, 0 IDs duplicados, 100% offline y operativo sin JS.")

    return 0


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Compila una materia en HTML autocontenido, PDF completo y Hoja de Fórmulas PDF."
    )
    parser.add_argument("subject", help="Ruta o slug de la materia.")
    parser.add_argument("--no-pdf", action="store_true", help="Omite la generación del PDF completo.")
    parser.add_argument(
        "--no-formulas-pdf", action="store_true", help="Omite la Hoja de Fórmulas PDF."
    )
    parser.add_argument(
        "--verify-layout",
        action="store_true",
        help="Audita el HTML en desktop, móvil y móvil sin JS con Playwright.",
    )
    parser.add_argument(
        "--screenshots-dir",
        default=None,
        help="Carpeta donde guardar capturas de auditoría (requiere --verify-layout).",
    )
    parser.add_argument(
        "--skip-catalog",
        action="store_true",
        help="No actualiza el catálogo del README.md raíz.",
    )
    args = parser.parse_args()

    try:
        subject_dir = resolve_subject_dir(args.subject)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    shot_dir = Path(args.screenshots_dir) if args.screenshots_dir else None
    try:
        return build_subject(
            subject_dir,
            generate_pdf=not args.no_pdf,
            generate_formulas_pdf=not args.no_formulas_pdf,
            verify_layout=args.verify_layout,
            screenshots_dir=shot_dir,
            skip_catalog=args.skip_catalog,
        )
    except Exception as exc:
        print(f"ERROR de compilación: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
