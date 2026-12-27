---
name: 01-ingesta
description: >-
  Extrae fuentes locales de una materia en 00_fuentes/ (texto e imágenes de páginas escaneadas/fórmulas rotas),
  detecta exámenes finales, y construye 01_plan/temario_maestro.md y 01_plan/registro_referencias.md inicial.
  Usar al iniciar una materia nueva o al invocar /01-ingesta.
---

# Fase 01 — Ingesta de Fuentes y Plan Maestro

## Precondiciones
1. Identificá la carpeta de la materia objetivo (`materias/<slug>/`). Si el usuario no la especificó y hay más de una carpeta en `materias/`, preguntá sobre cuál trabajar.
2. Leé SIEMPRE `AGENTS.md` (raíz) y `<materia>/00_REGLAS_MATERIA.md`. Ante cualquier conflicto, prevalece `00_REGLAS_MATERIA.md`.

## Procedimiento Obligatorio

1. **Ejecutar extracción multimodal incremental:**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\extract_sources.py <ruta_materia>
   ```
2. **Inspeccionar el manifiesto generado:**
   - Leé `<materia>/01_plan/fuentes_manifest.json` y `<materia>/01_plan/estado.json`.
   - Verificá `has_exams` y revisá si existen también menciones de finales/parciales dentro de `00_fuentes/bibliografia/`.
3. **Inspección visual obligatoria (páginas escaneadas, fotos y fórmulas rotas):**
   - Si `visual_inspection_queue` en `fuentes_manifest.json` tiene elementos, abrí los PNG clave de `00_fuentes_img/` con `read_file` para reconocer temarios, índices o consignas de finales que el OCR/texto plano no captó.
4. **Completar metadatos de la materia (si faltan):**
   - Si `Nombre de la materia` en `<materia>/00_REGLAS_MATERIA.md` sigue vacío/placeholder, completalo infiriéndolo de las fuentes.
5. **Construir `<materia>/01_plan/temario_maestro.md`:**
   Incluir:
   - Inventario de fuentes (`bibliografia/` y `examenes/`) con cantidad de páginas/diapositivas y alertas de páginas visuales.
   - Tabla de **Unidades y Temas planificados** con:
     - Archivo objetivo (`02_fases/01_unidad1.md`, `02_unidad2.md`, ...)
     - IDs base propuestos (`#tema-uX-slug`)
     - Fuentes exactas y rango de páginas (`Archivo.pdf pp. X–Y`)
     - Cobertura: `✅ Completo` o `⚠️ WEB` (cuando un tema del programa esté ausente o incompleto en las fuentes locales, respetando restricciones en `00_REGLAS_MATERIA.md`)
   - Estado del apartado de exámenes finales (`Detectados N archivos` vs `Sin exámenes cargados — omitir Fase 03`).
6. **Inicializar `<materia>/01_plan/registro_referencias.md`:**
   - Si aún no existen fases escritas, creá el esqueleto inicial con los IDs `#tema-uX-slug` planificados como referencia de trabajo para `/02-fase`.

## Criterio de Cierre
Informar al usuario:
- Total de fuentes procesadas y cuántas páginas visuales quedaron en `00_fuentes_img/`.
- Si se detectaron exámenes finales.
- Lista numerada de unidades listas para redactar con `/02-fase`.
