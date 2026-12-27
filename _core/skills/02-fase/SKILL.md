---
name: 02-fase
description: >-
  Redacta una unidad específica de ingeniería en 02_fases/XX_unidad.md siguiendo la fórmula obligatoria
  Teoría + Fórmulas + Visual SVG (matplotlib/Mermaid/schemdraw/SVG) + Práctica verificada con Python
  en desplegables <details>. Usar al avanzar unidad por unidad o al invocar /02-fase.
---

# Fase 02 — Redacción Modular de Unidad (Teoría + Visual + Práctica)

## Precondiciones
1. Identificá la materia (`materias/<slug>/`) y el número/nombre de unidad a redactar.
2. Leé SIEMPRE:
   - `<materia>/00_REGLAS_MATERIA.md` (prioridad máxima)
   - `<materia>/01_plan/temario_maestro.md`
   - `<materia>/01_plan/registro_referencias.md`
   - **Solo** los archivos de `00_fuentes_txt/` y `00_fuentes_img/` correspondientes a esta unidad (evitar cargar fuentes de otras unidades para conservar contexto limpio).

## Procedimiento Obligatorio

1. **Complemento web controlado:**
   - Buscá en internet ÚNICAMENTE los temas marcados `⚠️ WEB` en `temario_maestro.md` (y siempre que `00_REGLAS_MATERIA.md` no lo prohíba).
   - Encerrá todo contenido externo en:
     ```markdown
     > 🌐 **[Complemento externo — Fuente: <Nombre / URL>]**
     > ...
     ```
2. **Generación de representaciones visuales (`.svg` en `assets/`):**
   - Cada tema (`#tema-uX-slug`) DEBE tener al menos una figura `assets/uXX_figYY_slug.svg` e ID `{#fig-uX-YY}`.
   - Seleccioná la herramienta adecuada según el tipo de gráfico:
     - **Gráficos matemáticos, señales, Bode, espectros, datos:** escribí un script Python temporal (en el directorio scratch o inline) usando `matplotlib` + `_core/scripts/plot_style.py` (`setup_style()`, `save_svg(fig, path)`) ejecutado con `_core\.venv\Scripts\python.exe`.
     - **Diagramas de flujo, estados, UML, secuencias, árboles:** generá un `.mmd` y compilalo con:
       ```powershell
       _core\.venv\Scripts\python.exe _core\scripts\render_mermaid.py <tmp.mmd> <materia>\assets\uXX_figYY_slug.svg
       ```
     - **Circuitos / compuertas lógicas:** Python `schemdraw` exportado a `.svg` (normalizando `viewBox`).
     - **Esquemas conceptuales / bloques libres:** SVG manual con `viewBox` obligatorio, sin `width`/`height` fijos, tipografía sans-serif ≥ 13px relativos, alto contraste y cero superposiciones.
3. **Verificación aritmética obligatoria con Python (estrictamente interna):**
   - Antes de redactar cualquier ejercicio `#ej-uX-YY`, ejecutá un cálculo de verificación en `_core\.venv\Scripts\python.exe` usando `sympy`, `numpy` o `scipy` para confirmar cada resultado numérico, matriz, integral, raíz o conversión de unidades.
   - **NO documentes esta verificación dentro del Markdown:** nunca agregues párrafos del tipo *"Verificación (Python / SymPy): ..."* ni menciones Python/SymPy en la resolución del ejercicio (el compilador inserta un único sello discreto global en el documento). Solo incluí un chequeo dimensional o de sentido físico en 1 línea si aporta valor conceptual real.
4. **Redacción de `<materia>/02_fases/XX_unidad.md`:**
   Seguí estrictamente la fórmula canónica definida en `AGENTS.md`:
   - Título de unidad `# Unidad X — Nombre`
   - Por cada tema:
     1. `## X.Y Nombre del Tema {#tema-uX-slug}`
     2. `**Palabras clave:** ... | **Requisitos previos:** [link](#tema-...)`
     3. Desarrollo teórico (intuición + formalismo + casos límite) + bloques `::: formula {#form-uX-slug} ... :::` para fórmulas/teoremas clave.
     4. `![Descripción](../assets/uXX_figYY_slug.svg){#fig-uX-YY}` + leyenda en cursiva `*Figura X.Y — ...*`.
     5. Ejercicio práctico `### Ejercicio X.Y — Título {#ej-uX-YY}` con Enunciado/Datos visibles y resolución paso a paso + chequeo dimensional/físico breve (opcional, sin mencionar Python/SymPy) + Errores típicos dentro de `<details class="solucion"><summary>Ver resolución paso a paso</summary>` (recordá la línea en blanco tras `</summary>` y antes de `</details>`).
     6. Cierre con:
        ```markdown
        > 📚 **Fuente:** `Archivo.pdf` (pp. X–Y)
        > 📝 **Evaluado en finales:** Sin registros en finales cargados.
        ```
   - Opcional al final de la unidad: breve bloque **Autoevaluación rápida** con 2–3 preguntas conceptuales y respuestas dentro de `<details class="solucion">`.
   - **No duplicar teoría** ya desarrollada en unidades previas: enlazá usando `#tema-`, `#form-` o `#fig-`.
5. **Sincronización y validación parcial:**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\build_indexes.py <ruta_materia>
   _core\.venv\Scripts\python.exe _core\scripts\validate_refs.py <ruta_materia> --strict
   ```
   Corregí cualquier error antes de concluir la fase.

## Criterio de Cierre
Informar qué archivo de unidad se creó, qué figuras SVG se generaron (y con qué herramienta), qué cálculos se verificaron con Python y el resultado `0 errores` de `validate_refs.py`.
