---
name: 05-compilar
description: >-
  Valida la materia con validate_refs.py --strict, compila dist/Resumen_<Materia>.html,
  dist/Resumen_<Materia>.pdf y dist/Formulas_<Materia>.pdf, actualiza el catálogo en README.md,
  y realiza auditoría visual/layout en escritorio (1440x900) y móvil (390x844). Usar al invocar /05-compilar.
---

# Fase 05 — Validación, Compilación y Auditoría Visual

## Procedimiento Obligatorio

1. **Validación estricta previa:**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\validate_refs.py <ruta_materia> --strict
   ```
   No continuar si devuelve errores (código de salida != 0); corregir primero los `.md` o `.svg` reportados.

2. **Compilación completa + actualización del catálogo raíz + auditoría automatizada de layout:**
   ```powershell
   _core\.venv\Scripts\python.exe _core\scripts\build.py <ruta_materia> --verify-layout --screenshots-dir <ruta_materia>\dist\_audit_screenshots
   ```
   Este comando genera y verifica:
   - `<materia>/dist/Resumen_<Materia>.html` (100% autocontenido, SVGs inline prefijados, KaTeX + WOFF2 offline, operativo sin JS)
   - `<materia>/dist/Resumen_<Materia>.pdf` (A4 con marcadores navegables y `<details>` expandidos)
   - `<materia>/dist/Formulas_<Materia>.pdf` (hoja de fórmulas compacta, si existen bloques `#form-`)
   - Actualización automática de la tabla de materias en el `README.md` raíz
   - Chequeo automatizado en escritorio (`1440x900`), móvil (`390x844`) y móvil sin JS (`java_script_enabled=False`): 0 desbordes horizontales, 0 errores KaTeX, 0 IDs duplicados en el DOM, 0 peticiones de red externas y funcionamiento del drawer y botón `↩ Volver`.

3. **Inspección visual de capturas y PDFs:**
   - Abrí con `read_file` las capturas generadas en `<materia>\dist\_audit_screenshots\` (`desktop_light.png`, `desktop_dark.png`, `mobile_light.png`, `mobile_dark_details.png`, `mobile_drawer.png`) para confirmar visualmente que:
     - Ningún SVG desaparece en modo oscuro ni tiene textos superpuestos.
     - Las ecuaciones largas no rompen el ancho móvil.
     - El drawer móvil y los desplegables `<details>` se ven prolijos.
   - Revisá las primeras páginas de `dist/Resumen_<Materia>.pdf` y `dist/Formulas_<Materia>.pdf` con `read_file` para verificar cortes de página y legibilidad.
   - Si detectás algún defecto visual, corregí el SVG/Markdown/CSS y recompilá hasta dejarlo impecable.

4. **Limpieza de capturas temporales de auditoría:**
   - Eliminá `<materia>\dist\_audit_screenshots\` al terminar la inspección (también está excluida en `.gitignore`).

5. **Confirmar actualización de `README.md`:**
   - Verificá que el `README.md` raíz incluya la fila actualizada con enlaces válidos a los entregables en `dist/` (`PDF`, `Fórmulas PDF`, `HTML offline`) y a la columna **Página Web** (GitHub Pages), sin fechas ni horas de compilación.

## Criterio de Cierre
Informar las rutas exactas y tamaños de `Resumen_<Materia>.html`, `Resumen_<Materia>.pdf` y `Formulas_<Materia>.pdf`, confirmar la actualización del catálogo y la columna **Página Web** en `README.md`, y recordar al usuario que al hacer commit y `git push` de `dist/` y `README.md` a `main` se actualiza automáticamente GitHub Pages vía `.github/workflows/deploy-pages.yml` (conviene commitear `dist/` solo al cerrar hitos estables).
