# Guía Rápida de Uso — Monorepo de Resúmenes de Ingeniería

Este repositorio separa el **motor compartido** (`_core/`) del **contenido de cada materia** (`materias/<slug>/`). Cualquier mejora de estilo, validación o compilación en `_core/` beneficia automáticamente a todas tus materias.

---

## Inicio rápido en 5 pasos

### 1. Crear una nueva materia
Desde la raíz del repositorio en PowerShell:
```powershell
_core\.venv\Scripts\python.exe _core\scripts\new_subject.py 01_analisis_numerico --title "Análisis Numérico"
```
Esto instancia la estructura liviana en `materias/01_analisis_numerico/`.

### 2. Cargar tus fuentes locales
Copiá tus materiales dentro de la materia creada:
- `materias/<slug>/00_fuentes/bibliografia/` → libros, apuntes de cátedra, slides (`.pdf`, `.docx`, `.pptx`, `.md`, `.txt`, fotos `.png`/`.jpg`).
- `materias/<slug>/00_fuentes/examenes/` → finales o parciales viejos (si queda vacío, la sección de finales se omite automáticamente).

*(Nota: `.gitignore` excluye automáticamente los archivos pesados dentro de `00_fuentes/` para no subir libros ni material con copyright a GitHub.)*

### 3. *(Opcional)* Definir reglas específicas de la materia
Editá `materias/<slug>/00_REGLAS_MATERIA.md` para anotar convenciones de signos, lenguaje de programación preferido, nivel de rigor en demostraciones o temas excluidos. Podés ampliarlo en cualquier momento del cursado: **siempre tiene prioridad sobre `AGENTS.md`**.

### 4. Ejecutar los comandos en Antigravity
Abrí la raíz del repositorio (o directamente `materias/<slug>/`) en Antigravity y ejecutá en orden:

1. `/01-ingesta` → Extrae texto (y renderiza a PNG páginas escaneadas/con fórmulas rotas), detecta exámenes y construye `01_plan/temario_maestro.md`.
2. `/02-fase` *(una vez por cada unidad)* → Redacta Teoría + bloques de Fórmulas + SVGs (`matplotlib`/`Mermaid`/`schemdraw`/SVG) + Práctica con `<details>` verificada con Python.
3. `/03-examenes` → Resuelve finales paso a paso enlazando a la teoría sin duplicarla (solo si existen exámenes).
4. `/04-integracion` → Ejecuta indexación determinista, audita duplicados con `mapa_semantico.json`, enlaza backlinks bidireccionales, arma el glosario `#kw-` y valida hasta 0 errores.
5. `/05-compilar` → Valida, genera `dist/Resumen_<Materia>.html`, `dist/Resumen_<Materia>.pdf` y `dist/Formulas_<Materia>.pdf`, actualiza el catálogo en `README.md` y verifica visualmente escritorio y móvil.

> **Durante el cursado:** si sumás apuntes o un final nuevo a mitad de cuatrimestre, copialos en `00_fuentes/` y ejecutá `/06-actualizar` para procesar únicamente los archivos nuevos/modificados sin rehacer la materia.

### 5. Llevar los resúmenes a PC, celular o tablet
En `materias/<slug>/dist/` encontrás los 3 entregables listos:
- **`Resumen_<Materia>.html`**: archivo único 100% autocontenido (SVGs inline, KaTeX pre-renderizado con fuentes embebidas, índice y soluciones `<details>` operativos incluso sin internet ni JavaScript).
- **`Resumen_<Materia>.pdf`**: versión imprimible A4 con marcadores navegables y todas las resoluciones expandidas.
- **`Formulas_<Materia>.pdf`**: hoja de fórmulas compacta (2 columnas) lista para practicar o repasar antes del final.

---

## Buenas prácticas con Git y GitHub

- **Versionado inteligente de `dist/`:** los archivos `.pdf` y `.html` en `materias/*/dist/` están habilitados en `.gitignore` para que puedas descargarlos o compartirlos directo desde GitHub. **Recomendación:** commiteá cambios en `dist/` únicamente al cerrar hitos estables (por ejemplo, al completar una unidad importante o en la compilación final de la materia) en lugar de hacerlo en cada borrador intermedio, para evitar inflar el historial binario de Git.
- **Publicación automática en GitHub Pages:** el workflow [`.github/workflows/deploy-pages.yml`](./.github/workflows/deploy-pages.yml) actualiza el portal web y la columna **Página Web** de cada materia automáticamente al subir cambios de `dist/` o `README.md` a `main`.
  - **Configuración única en GitHub:** ir a **Settings → Pages → Build and deployment → Source** y elegir **`GitHub Actions`** (no *Deploy from a branch*).
  - **Blindaje contra errores de Liquid/Jekyll:** al desplegar mediante artifact estático de Actions (más `.nojekyll` en la raíz y dentro de `_site/`), GitHub **nunca ejecuta Jekyll ni Liquid**, por lo que fórmulas LaTeX (`{{ ... }}`), bloques de código o anclas `{#...}` jamás rompen el deploy.
  - **Prueba local del bundle publicado:** podés inspeccionar localmente exactamente lo que subirá GitHub Pages ejecutando:
    ```powershell
    _core\.venv\Scripts\python.exe _core\scripts\update_catalog.py --build-pages-site _site
    ```
    *(La carpeta `_site/` está excluida en `.gitignore`.)*
- **Catálogo raíz automático:** cada ejecución de `build.py` (o `/05-compilar`) regenera la tabla de materias y los enlaces de la sección **Página Web** en el `README.md` raíz. Si eliminás o renombrás una materia manualmente, podés refrescar el catálogo con:
  ```powershell
  _core\.venv\Scripts\python.exe _core\scripts\update_catalog.py
  ```

---

## Instalación / Reconstrucción del entorno local (si clonás en otra PC)

```powershell
# 1. Crear entorno Python 3 del motor
py -3 -m venv _core\.venv
_core\.venv\Scripts\pip.exe install -r _core\requirements.txt

# 2. Instalar dependencias Node locales (KaTeX + Mermaid)
# En Windows con certificado CA local/corporativo, agregar $env:NODE_OPTIONS='--use-system-ca'
npm install --prefix _core\node
```
*(La exportación a PDF y compilación de Mermaid usan Microsoft Edge o Google Chrome del sistema vía Playwright sin necesidad de descargas adicionales.)*
