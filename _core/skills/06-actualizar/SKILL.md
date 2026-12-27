---
name: 06-actualizar
description: >-
  Actualiza una materia existente de forma incremental durante el cursado: detecta archivos nuevos,
  modificados o eliminados en 00_fuentes/ mediante estado.json, redacta solo las unidades o exámenes
  afectados y re-ejecuta integración y compilación. Usar al sumar apuntes o finales nuevos o al invocar /06-actualizar.
---

# Fase 06 — Actualización Incremental de Materia

Usar cuando se agregan nuevos apuntes, capítulos o exámenes finales en `<materia>/00_fuentes/` sin querer rehacer la materia desde cero.

## Procedimiento Obligatorio

1. **Detectar delta de fuentes (sin re-procesar archivos sin cambios):**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\extract_sources.py <ruta_materia> --diff --json
   ```
   - Si `added`, `modified` y `removed` están todos vacíos, informar al usuario que no hay cambios en `00_fuentes/` y detenerse (o preguntar si desea solo recompilar con `/05-compilar`).

2. **Extraer únicamente los archivos nuevos/modificados y limpiar obsoletos:**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\extract_sources.py <ruta_materia>
   ```
   - Inspeccioná `<materia>/01_plan/fuentes_manifest.json` para identificar las páginas nuevas que requieran visión multimodal en `00_fuentes_img/`.

3. **Actualizar `<materia>/01_plan/temario_maestro.md`:**
   - Registrá las nuevas fuentes y mapeá qué unidad(es) nuevas deben crearse o qué archivo(s) existentes en `02_fases/` o `03_examenes_resueltos/` deben ampliarse.

4. **Ejecutar solo las fases impactadas:**
   - **Si hay nueva bibliografía:** aplicá el procedimiento de `/02-fase` únicamente para la(s) unidad(es) nueva(s) o modificada(s) (verificando cálculos con Python y generando SVGs nuevos si corresponde).
   - **Si hay nuevos exámenes en `00_fuentes/examenes/`:** aplicá `/03-examenes` anexando únicamente los nuevos ejercicios `{#final-...}` en `03_examenes_resueltos/90_finales_resueltos.md` (sin duplicar teoría).

5. **Integración y recompilación final:**
   - Ejecutá `/04-integracion` (actualiza `mapa_semantico.json`, backlinks de finales, glosario e índices, y valida con `--strict`).
   - Ejecutá `/05-compilar` (regenera HTML + PDF + Hoja de Fórmulas, actualiza `README.md` y audita layout).

## Criterio de Cierre
Resumir exactamente qué fuentes nuevas/modificadas se incorporaron, qué archivos de `02_fases/` o `03_examenes_resueltos/` se crearon o actualizaron, y confirmar que `dist/` y `README.md` quedaron recompilados con 0 errores.
