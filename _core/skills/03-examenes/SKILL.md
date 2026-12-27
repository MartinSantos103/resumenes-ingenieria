---
name: 03-examenes
description: >-
  Resuelve exámenes finales y parciales detectados en 00_fuentes/examenes/ (o bibliografía)
  en 03_examenes_resueltos/90_finales_resueltos.md con verificación numérica en Python,
  soluciones ocultas en <details> y enlaces internos sin duplicar teoría. Usar al invocar /03-examenes.
---

# Fase 03 — Resolución Condicional de Exámenes Finales

## Precondiciones
1. Identificá la materia (`materias/<slug>/`) y leé `<materia>/00_REGLAS_MATERIA.md`.
2. Revisá `<materia>/01_plan/estado.json` (`has_exams`), `<materia>/01_plan/fuentes_manifest.json` y `<materia>/01_plan/temario_maestro.md`.

## Condición de Omisión
- Si **NO** existen exámenes cargados en `00_fuentes/examenes/` ni finales dentro de `00_fuentes/bibliografia/`:
  - **NO** crees archivos vacíos ni placeholders en `03_examenes_resueltos/`.
  - Informá al usuario que esta materia no posee exámenes cargados y que puede pasar directamente a `/04-integracion`.

## Procedimiento Obligatorio (cuando existen exámenes)

1. **Lectura multimodal de consignas:**
   - Leé los textos en `00_fuentes_txt/examenes/`.
   - Para exámenes escaneados o fotos listadas en `visual_inspection_queue`, abrí las imágenes en `00_fuentes_img/examenes/` con `read_file` para transcribir fielmente enunciados, gráficos y datos.
2. **Consultar catálogo de anclas existentes:**
   - Leé `<materia>/01_plan/registro_referencias.md` para usar los IDs exactos (`#tema-`, `#form-`, `#fig-`, `#ej-`).
3. **Verificación aritmética obligatoria con Python (estrictamente interna):**
   - Verificá **todos** los cálculos de cada ejercicio de examen ejecutando Python (`_core\.venv\Scripts\python.exe` con `sympy`, `numpy`, `scipy`) antes de escribir el resultado final.
   - **NO escribas párrafos de "Verificación (Python / SymPy)"** dentro del examen resuelto: el lector ya ve el sello global discreto del documento.
4. **Redactar `<materia>/03_examenes_resueltos/90_finales_resueltos.md`:**
   - Encabezado raíz: `# Exámenes Finales Resueltos`
   - Agrupá por mesa/fecha o por unidad evaluada.
   - Cada ejercicio debe llevar ID único `{#final-YYYY-mesa-ejN}`:
     ```markdown
     ## Final 2024-07 — Ejercicio 1: Título {#final-2024-07-ej1}

     **Temas evaluados:** [Tema X](#tema-u1-x) · [Fórmula Y](#form-u1-y)
     **Enunciado:** ...

     <details class="solucion">
     <summary>Ver resolución paso a paso</summary>

     **Planteo (referenciando teoría sin duplicarla):** Aplicando [Fórmula Y](#form-u1-y) (ver [Figura](#fig-u1-01))...

     **Desarrollo:** ...

     **Criterio de examen y errores frecuentes:** ...

     </details>

     > 📚 **Fuente:** `Final_2024_07.pdf` (p. 1)
     ```
   - **Regla anti-duplicación estricta:** nunca re-escribas definiciones o demostraciones completas que ya estén en `02_fases/`; referencialas por ancla interna.
5. **Actualizar índices y validar:**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\build_indexes.py <ruta_materia>
   _core\.venv\Scripts\python.exe _core\scripts\validate_refs.py <ruta_materia> --strict
   ```

## Criterio de Cierre
Informar cuántos ejercicios de exámenes finales se resolvieron, confirmar que todos los cálculos fueron verificados en Python y que `validate_refs.py` terminó con 0 errores.
