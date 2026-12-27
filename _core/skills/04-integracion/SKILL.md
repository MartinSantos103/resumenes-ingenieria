---
name: 04-integracion
description: >-
  Ejecuta la auditoría global de integración: corre build_indexes.py (backlinks, índices automáticos y
  mapa_semantico.json), elimina duplicaciones entre unidades, redacta el glosario alfabético {#kw-} y
  el mapa conceptual en 04_indices/99_glosario_e_indice.md, y valida con validate_refs.py --strict hasta 0 errores.
  Usar al finalizar las unidades y exámenes o al invocar /04-integracion.
---

# Fase 04 — Integración Global, Deduplicación e Índice Maestro

Esta fase separa el **trabajo mecánico determinista** (hecho por Python para no saturar tu contexto) del **trabajo cognitivo** (deduplicación real y curaduría del glosario).

## Procedimiento Obligatorio

1. **Ejecutar indexación determinista y sincronización de backlinks:**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\build_indexes.py <ruta_materia> --sync-backlinks --write-auto-indices
   ```
   Esto actualiza automáticamente:
   - `01_plan/registro_referencias.md`
   - `01_plan/formulas_index.json` y `01_plan/figuras_index.json`
   - `01_plan/mapa_semantico.json` (compacto, con `duplicate_hints`)
   - Las líneas `> 📝 **Evaluado en finales:** ...` al pie de cada tema en `02_fases/`
   - Los bloques `AUTO:TEMAS`, `AUTO:FORMULAS`, `AUTO:FIGURAS` y `AUTO:EXAMENES` en `04_indices/99_glosario_e_indice.md`.

2. **Auditoría semántica de duplicaciones (sin saturar contexto):**
   - Leé `<materia>/01_plan/mapa_semantico.json` (NO leas innecesariamente todos los `.md` completos a la vez en materias largas).
   - Revisá `duplicate_hints` y los resúmenes/keywords de cada `#tema-`.
   - Abrí **únicamente** los archivos de `02_fases/` o `03_examenes_resueltos/` donde detectes definiciones, demostraciones o tablas duplicadas, y refactorizalos para dejar la definición completa en su unidad de origen y reemplazar las copias por enlaces internos (`Ver [Tema](#tema-...)` / `[Fórmula](#form-...)`).
   - Revisá también que los requisitos previos (`**Requisitos previos:**`) apunten a las anclas correctas y eliminá cualquier texto repetitivo de `"Verificación (Python / SymPy)"` que se haya filtrado en ejercicios o finales (si `validate_refs.py` emite advertencias al respecto).

3. **Curar secciones cognitivas en `<materia>/04_indices/99_glosario_e_indice.md` (se compila al inicio del compendio):**
   Respetando intactos los bloques delimitados por `<!-- AUTO:...:START --> ... <!-- AUTO:...:END -->`:
   - **Glosario de Palabras Clave (orden alfabético):** redactá definiciones técnicas concisas con ancla `{#kw-slug}` y enlace al tema origen:
     ```markdown
     - **Convergencia cuadrática** {#kw-convergencia-cuadratica}: Propiedad por la cual el error satisface $|e_{n+1}| \le C |e_n|^2$ — Ver [Método de Newton-Raphson](#tema-u1-newton-raphson).
     ```
   - **Mapa Conceptual de Integración:** redactá una síntesis conectando cómo se articulan las unidades principales (o un diagrama Mermaid compilado a SVG en `assets/` e incrustado con `{#fig-idx-01}` si aporta claridad).

4. **Re-sincronización y validación estricta hasta 0 errores:**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\build_indexes.py <ruta_materia> --sync-backlinks --write-auto-indices
   _core\.venv\Scripts\python.exe _core\scripts\validate_refs.py <ruta_materia> --strict
   ```
   Si aparecen enlaces rotos, IDs duplicados, SVGs huérfanos o faltas de estructura, corregilos y volvé a ejecutar hasta obtener **0 errores**.

## Criterio de Cierre
Informar qué duplicaciones se resolvieron, cuántos términos `#kw-` se agregaron al glosario, cuántos backlinks de finales quedaron conectados y confirmar `0 errores` en `validate_refs.py --strict`.
