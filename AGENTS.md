# AGENTS.md — Constitución Universal de Resúmenes de Ingeniería

## 1. Misión
Construir compendios técnicos rigurosos, autocontenidos, sin redundancias y completamente indexados para materias de ingeniería dentro de `materias/<slug>/` a partir de las fuentes en `00_fuentes/`. Cada materia debe compilar en:
- `dist/Resumen_<Materia>.html` (100% autocontenido, legible en PC y celular, operativo sin internet y sin JavaScript)
- `dist/Resumen_<Materia>.pdf` (A4 con marcadores navegables y resoluciones expandidas)
- `dist/Formulas_<Materia>.pdf` (hoja de fórmulas compacta si existen bloques `#form-`)

## 2. Entorno del Motor (Windows / Monorepo)
- Ejecutar SIEMPRE los scripts de `_core/scripts/` usando el Python del entorno virtual del motor desde la raíz del monorepo:
  ```powershell
  _core\.venv\Scripts\python.exe _core\scripts\<script>.py <ruta_materia>
  ```
- **NO** usar el comando `python` desnudo en Windows (puede apuntar al alias vacío de Microsoft Store). Usar `_core\.venv\Scripts\python.exe` o `py -3`.
- Toda herramienta compartida vive en `_core/` (nunca copiar scripts dentro de `materias/<slug>/`).

## 3. Jerarquía de Reglas y Fuentes
1. **Reglas reactivas (`<materia>/00_REGLAS_MATERIA.md`):** Leer SIEMPRE antes de ejecutar cualquier tarea sobre una materia. Ante cualquier conflicto con este `AGENTS.md`, **prevalece `00_REGLAS_MATERIA.md`**.
2. **Fuentes locales (`00_fuentes/`, `00_fuentes_txt/`, `00_fuentes_img/`):** Son la fuente de verdad primaria (notación, convenciones de signos, definiciones de cátedra). Si `01_plan/fuentes_manifest.json` marca páginas en `00_fuentes_img/`, inspeccionarlas con visión multimodal (`read_file`) en lugar de confiar en texto corrupto.
3. **Complemento web:** Permitido ÚNICAMENTE para cubrir huecos del temario (`⚠️ WEB`), aclarar pasos omitidos o sumar ejemplos faltantes (salvo prohibición expresa en `00_REGLAS_MATERIA.md`). Todo contenido externo DEBE encerrarse en:
   ```markdown
   > 🌐 **[Complemento externo — Fuente: <Nombre / URL>]**
   > Contenido complementario...
   ```

## 4. Estándar de Rigor y Verificación Aritmética Obligatoria
- **Matemática y formalismo:** Usar LaTeX estricto (`$...$` en línea, `$$...$$` en bloque). Definir siempre variables, dominio, unidades (SI o convención de cátedra) e hipótesis de validez.
- **Regla anti-alucinación aritmética (control interno silencioso):** Antes de escribir cualquier ejercicio práctico (`#ej-`) o resolución de examen final (`#final-`) que involucre cuentas (álgebra lineal, cálculo, números complejos, circuitos, probabilidades, trazas numéricas, conversiones de unidades), **DEBE verificarse el resultado ejecutando Python** (`_core\.venv\Scripts\python.exe` con `sympy`, `numpy` o `scipy`) en la terminal. No escribir resultados numéricos "a ojo".
- **Prohibido incluir párrafos de verificación en Python/SymPy en el texto del resumen:** La verificación en terminal es un control de calidad interno del agente, **NO contenido para el lector**. NO escribir bloques repetitivos del estilo *"Verificación (Python / SymPy): sustituyendo con SymPy se obtuvo 0..."* ni mencionar Python, SymPy, NumPy o SciPy en las resoluciones (salvo materias de programación o ejercicios que pidan código explícitamente). El compilador (`build.py`) agrega automáticamente un único aviso/sello discreto global en el HTML y PDF.
- **Código / Algoritmos / Sistemas:** Incluir bloques con lenguaje etiquetado, análisis de complejidad temporal/espacial o condiciones de borde cuando aplique.
- **Precisión:** No simplificar en exceso demostraciones clave, criterios de diseño o casos límite presentes en la bibliografía.

## 5. Fórmula Canónica Obligatoria por Cada Tema
Cada unidad en `02_fases/XX_nombre.md` y cada tema dentro de ella DEBE seguir esta sintaxis exacta (validada por `validate_refs.py` y parseada por `build_indexes.py` y `build.py`):

1. **Encabezado con ID único:**
   ```markdown
   ## X.Y Nombre del Tema {#tema-uX-slug}
   ```
2. **Metadatos rápidos:**
   ```markdown
   **Palabras clave:** término 1, término 2 | **Requisitos previos:** [Tema anterior](#tema-uX-anterior)
   ```
3. **Desarrollo Teórico:**
   - Intuición / motivación ingenieril (por qué existe o qué problema resuelve).
   - Definición formal, modelos, ecuaciones/propiedades y condiciones de aplicación.
   - Cuadro comparativo o tabla de casos límite cuando corresponda.
   - **Bloques de Fórmulas / Teoremas clave** (capturados automáticamente en `dist/Formulas_<Materia>.pdf`):
     ```markdown
     ::: formula {#form-uX-slug}
     **Nombre de la Fórmula o Teorema**

     $$ecuacion$$

     - **Variables:** $x$ ..., $y$ ... (con unidades)
     - **Hipótesis / Validez:** ...
     :::
     ```
4. **Representación Visual (SVG) — Matriz de Selección de Herramienta:**
   - Al menos una figura `.svg` en `assets/` por tema, nombrada `uXX_figYY_slug.svg` e incrustada con ID:
     ```markdown
     ![Descripción concisa del gráfico](../assets/uXX_figYY_slug.svg){#fig-uX-YY}
     *Figura X.Y — Leyenda explicativa que conecta la representación visual con la teoría.*
     ```
   - Elegir SIEMPRE la herramienta adecuada (todas producen `.svg` en `assets/`):
     - **Gráficos matemáticos, señales, diagramas de Bode, espectros, distribuciones, datos:** Python `matplotlib` usando `_core/scripts/plot_style.py` exportado a `.svg`.
     - **Diagramas de flujo, máquinas de estado, UML, secuencias, árboles:** archivo `.mmd` compilado con `_core/scripts/render_mermaid.py` (texto SVG nativo sin `foreignObject`).
     - **Circuitos eléctricos / compuertas lógicas:** Python `schemdraw` exportado a `.svg`.
     - **Esquemas conceptuales, arquitecturas, bloques libres:** SVG manual con `viewBox` obligatorio, sin `width`/`height` fijos en píxeles, tipografía sans-serif legible (mín. 13px relativos), alto contraste y cero textos superpuestos.
5. **Desarrollo Práctico con Autoevaluación (`<details>`):**
   - Al menos un ejercicio resuelto paso a paso por tema con ID `{#ej-uX-YY}`:
     ```markdown
     ### Ejercicio X.Y — Título descriptivo {#ej-uX-YY}

     **Enunciado:** ...
     **Datos:** ...

     <details class="solucion">
     <summary>Ver resolución paso a paso</summary>

     **Planteo y resolución:** ...

     <!-- Opcional (máx. 1 línea, solo si aporta intuición ingenieril; NUNCA mencionar Python/SymPy): -->
     **Sentido físico / chequeo dimensional:** ...

     **Errores típicos:**
     - ...

     </details>
     ```
   - **Regla crítica de Markdown:** dejar SIEMPRE una línea en blanco después de `</summary>` y una línea en blanco antes de `</details>` para que LaTeX, tablas y código dentro del desplegable se rendericen correctamente.
   - Al final de cada unidad, incluir opcionalmente un bloque corto de **Autoevaluación rápida** (2–4 preguntas conceptuales con respuestas dentro de `<details class="solucion">`).
6. **Trazabilidad de Fuente y Vínculo a Exámenes Finales (cierre obligatorio de cada tema):**
   ```markdown
   > 📚 **Fuente:** `NombreArchivo.pdf` (pp. X–Y)
   > 📝 **Evaluado en finales:** Sin registros en finales cargados.
   ```
   *(La línea `Evaluado en finales` se sincroniza automáticamente en `/04-integracion` vía `build_indexes.py --sync-backlinks`.)*

## 6. Apartado Condicional de Exámenes Finales
- Verificar `01_plan/estado.json` (`has_exams`), `00_fuentes/examenes/` y menciones en `00_fuentes/bibliografia/`.
- Si **NO** existen exámenes cargados, NO crear archivos vacíos en `03_examenes_resueltos/`.
- Si existen, resolver cada ejercicio en `03_examenes_resueltos/90_finales_resueltos.md` con ID `{#final-YYYY-mesa-ejN}`, enunciado visible, resolución dentro de `<details class="solucion">` y línea `> 📚 **Fuente:** ...`.
- **Regla estricta anti-duplicación:** en las resoluciones NO volver a redactar teoría completa; citar la definición, fórmula o figura exacta mediante enlace interno (`Ver [Tema](#tema-u2-x)`, `[Fórmula](#form-u2-y)` y `[Figura](#fig-u2-01)`).

## 7. Sistema Estricto de Indexación y Referencias Cruzadas
- Convención única de anclas (solo minúsculas, números y guiones):
  - Temas: `#tema-uX-slug`
  - Fórmulas / Teoremas clave: `#form-uX-slug`
  - Figuras SVG: `#fig-uX-YY`
  - Ejercicios prácticos: `#ej-uX-YY`
  - Ejercicios de finales: `#final-YYYY-mesa-ejN`
  - Términos del glosario: `#kw-slug`
- **Cero duplicación:** si un concepto aparece en dos unidades, se desarrolla una sola vez en su unidad de origen y se enlaza desde las demás.
- Mantener `01_plan/registro_referencias.md` y `01_plan/mapa_semantico.json` actualizados ejecutando `build_indexes.py`.
- **Orden de compilación del compendio:** `04_indices/` (Índice Maestro, Formulario y Glosario al principio, como portada navegable) $\to$ `02_fases/` (Unidades en orden) $\to$ `03_examenes_resueltos/` (Finales resueltos al cierre, si existen).

## 8. Flujo de Comandos (Skills en `_core/skills/`)
1. `/01-ingesta` — Extrae fuentes (texto + páginas visuales), detecta exámenes y crea el mapa maestro.
2. `/02-fase` — Redacta una unidad (Teoría + Fórmulas + SVG + Práctica verificada en Python).
3. `/03-examenes` — Resuelve exámenes finales (solo si existen fuentes de exámenes).
4. `/04-integracion` — Indexación determinista, deduplicación global, backlinks, glosario `#kw-` y validación estricta.
5. `/05-compilar` — Valida, compila HTML + PDF + Hoja de Fórmulas, actualiza `README.md` y audita vista escritorio y móvil.
6. `/06-actualizar` — Detecta archivos nuevos/modificados en `00_fuentes/` y actualiza de forma incremental.
