# Unidad 1 — Ecuaciones Diferenciales Ordinarias de Primer Orden y Aplicaciones

> **Perfil de examen (UCASAL — Ingeniería en Informática):** Prioridad **media-alta** (presente en el **80% de los finales**, ~15–20% del puntaje total). Enfoque fuertemente conceptual y demostrativo: se exige clasificar ecuaciones con rigor, enunciar hipótesis completas del Teorema de Existencia y Unicidad, deducir el factor integrante y la reducción de Bernoulli en hoja en blanco, y modelar los **3 problemas prioritarios de Informática** (**Enfriamiento de Newton**, **Mezclas** y **Circuito $RC$ en serie**). *(Se excluye expresamente el desagote de tanques / Ley de Torricelli, propio de otras especialidades).*

---

## 1.1 Definiciones, clasificación, tipos de soluciones y EDO de una familia de curvas {#tema-u1-definiciones-y-primitiva}

**Palabras clave:** ecuación diferencial ordinaria, orden, grado, linealidad, solución general, solución particular, solución singular, curva integral, familia de curvas | **Requisitos previos:** Cálculo diferencial e integral de una y varias variables

### Intuición e importancia ingenieril

En ingeniería rara vez conocemos de entrada la ley explícita que describe una magnitud $y(t)$ (como la temperatura de un procesador, la concentración de soluto en un tanque o la carga de un capacitor); lo que las leyes físicas nos entregan son **relaciones entre la magnitud y sus tasas de cambio** (derivadas). Una **ecuación diferencial (ED)** traduce esa ley física al lenguaje del cálculo y permite, al integrarla, reconstruir el comportamiento completo del sistema en el tiempo o en el espacio.

### Definición formal y clasificación

Una **ecuación diferencial** es toda ecuación que contiene derivadas de una o más variables dependientes respecto de una o más variables independientes. Se clasifica simultáneamente según cuatro criterios:

1. **Según el tipo:**
   - **Ecuación diferencial ordinaria (EDO):** solo contiene derivadas ordinarias respecto de **una única** variable independiente (por ejemplo, $y = y(x)$: $y' + xy = e^x$).
   - **Ecuación en derivadas parciales (EDP):** contiene derivadas parciales respecto de **dos o más** variables independientes (por ejemplo, $u = u(x,t)$: $\frac{\partial^2 u}{\partial x^2} = a\frac{\partial u}{\partial t}$).
2. **Según el orden:** es el orden de la **derivada de mayor orden** que interviene en la ecuación. Una EDO de orden $n$ en forma implícita se escribe $F\bigl(x, y, y', y'', \dots, y^{(n)}\bigr) = 0$, y en forma explícita (normal) como $y^{(n)} = f\bigl(x, y, y', \dots, y^{(n-1)}\bigr)$.
3. **Según el grado:** es el **mayor exponente entero positivo** al que está elevada la derivada de mayor orden, una vez que la ecuación ha sido racionalizada y libre de radicales o potencias fraccionarias respecto de las derivadas. Por ejemplo, $(y')^2 + 2y' - xy = 0$ es de 1.° orden y 2.° grado.
4. **Según la linealidad:** una EDO de orden $n$ es **lineal** en la variable dependiente $y$ si puede escribirse en la forma canónica siguiente.

::: formula {#form-u1-edo-lineal-n}
**Forma canónica de una EDO lineal de orden $n$**

$$a_n(x)\frac{d^n y}{dx^n} + a_{n-1}(x)\frac{d^{n-1} y}{dx^{n-1}} + \cdots + a_1(x)\frac{dy}{dx} + a_0(x)y = g(x)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $x$ | Variable independiente (tiempo, posición, etc.) | $x \in I \subseteq \mathbb{R}$ | Intervalo $I$ abierto, cerrado o infinito |
| $y = y(x)$ | Variable dependiente (incógnita) | $y \in C^n(I)$ | Solo aparece con exponente $1$ (sin funciones no lineales de $y$) |
| $y', \dots, y^{(n)}$ | Derivadas ordinarias sucesivas de $y$ respecto de $x$ | $C^{n-k}(I)$ | Todas de **primer grado** y sin productos entre sí |
| $a_k(x)$ | Coeficientes variables o constantes ($k=0,\dots,n$) | Funciones de $x$ en $I$ | Dependen **únicamente** de $x$; $a_n(x) \neq 0$ en $I$ |
| $g(x)$ | Término independiente (forzamiento o entrada) | Función de $x$ en $I$ | Si $g(x) \equiv 0$, la EDO es **homogénea** |

- **Hipótesis / Validez:** Las dos condiciones equivalentes de linealidad son: (i) $y$ y todas sus derivadas son de primer grado (exponente $1$), y (ii) cada coeficiente $a_k$ y el término $g$ dependen exclusivamente de la variable independiente $x$ (no de $y$ ni de sus derivadas).
:::

#### Cuadro comparativo de clasificación y linealidad

| Ecuación diferencial | Tipo | Orden | Grado | ¿Lineal? | Justificación exacta |
| --- | --- | :---: | :---: | :---: | --- |
| $e^{2x} y''' - x^2 y' + 5y = \operatorname{sen} x$ | EDO | 3 | 1 | **Sí** | Coeficientes solo dependen de $x$; $y, y', y'''$ tienen grado $1$. |
| $e^{y} y''' - x^2 y' + 5y = \operatorname{sen} x$ | EDO | 3 | 1 | **No** | El coeficiente $e^y$ depende de la variable dependiente $y$. |
| $y''' - x^2 y' y'' + (\operatorname{sen} x) y = 0$ | EDO | 3 | 1 | **No** | Contiene el producto cruzado $y' y''$. |
| $y^{(4)} - y^3 + (\operatorname{sen} x) y = 0$ | EDO | 4 | 1 | **No** | La incógnita aparece elevada a una potencia distinta de $1$ ($y^3$). |
| $(y')^2 + 2y' - xy = 0$ | EDO | 1 | 2 | **No** | La primera derivada aparece elevada al cuadrado. |
| $(y - x)\,dx + 2x\,dy = 0$ *(en $y(x)$)* | EDO | 1 | 1 | **Sí** | Reordenada: $2x\frac{dy}{dx} + y = x$ (lineal en $y$). |
| $(y - x)\,dx + 2x\,dy = 0$ *(en $x(y)$)* | EDO | 1 | 1 | **No** | Reordenada: $(y - x)\frac{dx}{dy} + 2x = 0 \implies -x\frac{dx}{dy}$ (producto de $x$ por $x'$). |

> ⚠️ **Trampa de examen (Linealidad depende de qué variable es dependiente):**
> Una misma ecuación en forma diferencial $M(x,y)\,dx + N(x,y)\,dy = 0$ puede ser **lineal** al despejar $\frac{dy}{dx}$ (tomando $y = f(x)$) y **no lineal** al despejar $\frac{dx}{dy}$ (tomando $x = g(y)$). En el caso $(y - x)\,dx + 2x\,dy = 0$ del apunte de cátedra, es **lineal en $y$** pero **no lineal en $x$**. Siempre aclarà qué variable se considera dependiente.

### Soluciones, intervalo de validez y curva integral

- **Solución de una EDO:** toda función $\phi(x)$ definida en un intervalo $I$ (llamado **intervalo de definición**, de existencia o de validez), que posea al menos $n$ derivadas continuas en $I$ y que, al sustituirse junto con sus derivadas en la EDO de orden $n$, reduzca la ecuación a una **identidad** para todo $x \in I$.
- **Solución general:** conjunto de todas las funciones que verifican la EDO. Para una ecuación de orden $n$ suele expresarse como una **familia $n$-paramétrica de curvas** $G(x, y, C_1, \dots, C_n) = 0$ con $n$ constantes arbitrarias esenciales.
- **Solución particular:** toda función concreta que verifica la EDO y **no contiene constantes arbitrarias**; se obtiene fijando valores numéricos de $C_1, \dots, C_n$ (por ejemplo, mediante condiciones iniciales).
- **Solución singular:** solución de la EDO que **no pertenece a la familia general** para ningún valor finito de las constantes arbitrarias. Ejemplo clásico: $y' = xy^{1/2}$ admite la familia $y = \left(\frac{x^2}{4} + C\right)^2$ y además la solución constante $y(x) \equiv 0$, que no surge de ningún valor real de $C$.
- **Curva integral:** es la gráfica geométrica en el plano $xy$ de una solución particular de una EDO (ver [Figura 1.1](#fig-u1-01)).

![Campo de direcciones y curvas integrales de yy' = -x](../assets/u01_fig01_curvas_integrales_clasificacion.svg){#fig-u1-01}
*Figura 1.1 — Campo de direcciones de la EDO $y\,y' = -x$ ($y' = -x/y$) junto con su familia uniparamétrica de curvas integrales $x^2 + y^2 = k$ (solución general implícita). Al imponer la condición inicial $y(0) = 2$ se selecciona la solución particular $x^2 + y^2 = 4$ (en azul); los círculos abiertos en $(\pm 2, 0)$ indican puntos sobre $y = 0$ donde la derivada $y'$ deja de existir (tangente vertical), por lo que las soluciones explícitas $y = \pm\sqrt{4 - x^2}$ tienen intervalo de validez $I = (-2, 2)$.*

### Obtención de la EDO asociada a una familia de curvas (primitiva $\to$ EDO)

Si partimos de una familia $n$-paramétrica de curvas $F(x, y, C_1, C_2, \dots, C_n) = 0$ con $n$ constantes esenciales independientes:

1. **Derivar implícitamente** respecto de $x$ tantas veces como parámetros esenciales existan ($n$ veces), obteniendo un sistema de $n + 1$ ecuaciones: la primitiva original y sus $n$ derivadas sucesivas.
2. **Eliminar algebraicamente** los $n$ parámetros $C_1, \dots, C_n$ entre las $n + 1$ ecuaciones.
3. El resultado es una EDO de **orden $n$** libre de constantes arbitrarias cuya solución general contiene a la familia original.

### Ejercicio 1.1 — Obtención y clasificación de la EDO asociada a una primitiva (Final 27/02/2024) {#ej-u1-01}

**Enunciado:** Obtenga y clasifique la ecuación diferencial asociada con la primitiva:
$$y = C_1 e^x \cos x + C_2 e^x \operatorname{sen} x$$
siendo $C_1$ y $C_2$ constantes reales arbitrarias.

**Datos:** Familia biparamétrica ($n = 2$ constantes esenciales: $C_1, C_2$). Por lo tanto, la EDO resultante debe ser de **segundo orden**.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Reescribir la primitiva (ecuación 1):**
   $$y = e^x(C_1 \cos x + C_2 \operatorname{sen} x) \tag{1}$$

2. **Primera derivada (aplicando regla del producto explícitamente):**
   $$y' = \frac{d}{dx}(e^x)\cdot(C_1\cos x + C_2\operatorname{sen} x) + e^x\cdot\frac{d}{dx}(C_1\cos x + C_2\operatorname{sen} x)$$
   $$y' = \underbrace{e^x(C_1\cos x + C_2\operatorname{sen} x)}_{=\,y \text{ según (1)}} + e^x(-C_1\operatorname{sen} x + C_2\cos x)$$
   Sustituyendo (1), aislamos el término nuevo (ecuación 2):
   $$y' - y = e^x(-C_1\operatorname{sen} x + C_2\cos x) \tag{2}$$

3. **Segunda derivada (derivando ambos miembros de (2)):**
   $$\frac{d}{dx}(y' - y) = \frac{d}{dx}\bigl[e^x(-C_1\operatorname{sen} x + C_2\cos x)\bigr]$$
   $$y'' - y' = \underbrace{e^x(-C_1\operatorname{sen} x + C_2\cos x)}_{=\,y' - y \text{ según (2)}} + e^x(-C_1\cos x - C_2\operatorname{sen} x)$$
   Reconocemos que $e^x(-C_1\cos x - C_2\operatorname{sen} x) = -e^x(C_1\cos x + C_2\operatorname{sen} x) = -y$ por la ecuación (1). Reemplazando ambos términos:
   $$y'' - y' = (y' - y) - y$$

4. **Agrupación final (eliminación completa de $C_1$ y $C_2$):**
   $$y'' - y' - y' + y + y = 0 \implies y'' - 2y' + 2y = 0$$

5. **Clasificación completa de la EDO obtenida:**
   - **Tipo:** ordinaria (solo depende de $x$).
   - **Orden:** segundo orden (la mayor derivada es $y''$).
   - **Grado:** primer grado ($y''$ tiene exponente $1$).
   - **Linealidad:** lineal (coeficientes constantes $1, -2, 2$ independientes de $y$).
   - **Homogeneidad:** homogénea ($g(x) \equiv 0$) y de **coeficientes constantes**.

**Verificación (Python / SymPy):**
Sustituyendo $y = C_1 e^x \cos x + C_2 e^x \operatorname{sen} x$ en $y'' - 2y' + 2y$ se obtuvo simbólicamente con SymPy el resultado exacto `0` para todo $x \in \mathbb{R}$ y cualesquiera $C_1, C_2 \in \mathbb{R}$.

**Errores típicos:**
- Derivar una sola vez cuando hay **dos** parámetros arbitrarios (no alcanza para eliminar $C_1$ y $C_2$).
- Dejar constantes sin eliminar en la ecuación final o confundir "de segundo orden" con "de segundo grado".
- Olvidar la clasificación completa cuando la consigna pide explícitamente *obtiene y clasifica*.

</details>

> 📚 **Fuente:** `Ecuaciones diferenciales1 .pdf` (pp. 1–20); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 1.1 (PDF pp. 39–47 / libro pp. 5–13); `TP1-CA.pdf` (pp. 1–2)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 1](#final-2026-12-ej1), [Final Dic 2025 — Ej. 1](#final-2025-12-ej1), [Final Feb 2025 (2.°) — Ej. 1](#final-2025-02b-ej1), [Final Feb 2025 (2.°) — Ej. 2](#final-2025-02b-ej2), [Final Nov 2024 — Ej. 1](#final-2024-11-ej1), [Final 27/02/2024 — Ej. 1](#final-2024-02b-ej1), [Final 25/07/2023 — Ej. 1](#final-2023-07b-ej1), [Final 22/02/2022 — Ej. 1](#final-2022-02-ej1)

---

## 1.2 Problema de Valor Inicial (PVI) y Teorema de Existencia y Unicidad {#tema-u1-pvi-existencia-unicidad}

**Palabras clave:** problema de valor inicial, problema de Cauchy, problema de contorno, teorema de existencia y unicidad, condición suficiente | **Requisitos previos:** [1.1 Definiciones y clasificación](#tema-u1-definiciones-y-primitiva)

### Intuición e importancia ingenieril

La solución general de una EDO representa infinitas evoluciones posibles de un sistema (una familia de curvas). Para predecir **un único** comportamiento físico real necesitamos fijar su estado en un instante inicial $x_0$: eso conforma un **Problema de Valor Inicial (PVI)**. Sin embargo, antes de intentar resolver un PVI —o de simularlo numéricamente— conviene responder dos preguntas teóricas clave: *¿existe al menos una solución?* y *¿es única?*

### Definiciones: PVI vs. Problema de Contorno

- **PVI de primer orden (problema de Cauchy):** consiste en resolver
  $$\frac{dy}{dx} = f(x, y) \quad \text{sujeto a} \quad y(x_0) = y_0$$
  Geométricamente, busca la curva integral que pasa por el punto $(x_0, y_0)$.
- **PVI de segundo orden:** consiste en resolver
  $$\frac{d^2y}{dx^2} = f(x, y, y') \quad \text{sujeto a} \quad y(x_0) = y_0,\quad y'(x_0) = y_1$$
  Geométricamente, busca la curva integral que pasa por $(x_0, y_0)$ y además tiene pendiente $m = y_1$ en ese **mismo** punto $x_0$.
- **Problema de contorno (o de valores en la frontera, PVF):** las condiciones adicionales se imponen en **valores distintos** de la variable independiente (por ejemplo, $y'' + y = 0$ con $y(1) = 3$ y $y(3) = 2$). No debe confundirse con un PVI, donde **todas** las condiciones se evalúan en un único punto $x_0$.

::: formula {#form-u1-existencia-unicidad}
**Teorema de Existencia y Unicidad (para PVI de 1.° orden)**

Sea $R = \{(x, y) \in \mathbb{R}^2 : a \le x \le b,\; c \le y \le d\}$ una región rectangular cerrada del plano $xy$ que contiene al punto $(x_0, y_0)$ en su **interior** ($a < x_0 < b$, $c < y_0 < d$).

$$\text{Si } f(x, y) \text{ y } \frac{\partial f}{\partial y}(x, y) \text{ son continuas en } R \implies \exists\, I_0 = (x_0 - h,\, x_0 + h) \subseteq [a, b] \ (h > 0)$$
$$\text{y existe una \textbf{única} función } y(x) \text{ definida en } I_0 \text{ que satisface } y' = f(x, y),\; y(x_0) = y_0.$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $f(x, y)$ | Segundo miembro de la EDO en forma normal $y' = f(x,y)$ | $\mathbb{R}^2 \to \mathbb{R}$ | Debe estar **despejada** $y'$ antes de definir $f$ |
| $\partial f/\partial y$ | Derivada parcial de $f$ respecto de $y$ | $\mathbb{R}^2 \to \mathbb{R}$ | Debe ser continua en $R$ para garantizar **unicidad** |
| $R$ | Rectángulo cerrado de análisis | $[a,b]\times[c,d] \subset \mathbb{R}^2$ | $(x_0, y_0)$ debe pertenecer al **interior** de $R$ |
| $I_0$ | Intervalo abierto local de existencia y unicidad | $(x_0 - h, x_0 + h)$, $h > 0$ | Garantiza unicidad *local*; no fija el tamaño exacto de $h$ |

- **Hipótesis / Validez:** Las condiciones de continuidad de $f$ y $\partial f/\partial y$ en $R$ son **suficientes, pero NO necesarias**. Si $f$ es continua pero $\partial f/\partial y$ no lo es, puede existir más de una solución (o igualmente una sola).
:::

> ⚠️ **Trampa de examen (Condiciones suficientes vs. necesarias):**
> Un error clásico de final es concluir que *"como $\frac{\partial f}{\partial y}$ es discontinua en $(x_0, y_0)$, entonces el PVI no tiene solución"* o *"no tiene solución única"*. **Falso.** El teorema es una implicación unidireccional ($H \implies T$): si las hipótesis **no** se cumplen, el teorema simplemente **no permite concluir nada** (el PVI puede tener infinitas soluciones, como $y' = 3y^{2/3},\ y(0)=0$, una única solución o ninguna). Además, al pedir la región de unicidad, se debe **excluir la frontera** donde $\frac{\partial f}{\partial y}$ se anula en un denominador o diverge.

#### Cuadro resumen de decisión al aplicar el teorema

| Continuidad de $f(x,y)$ en $R$ | Continuidad de $\partial f/\partial y$ en $R$ | Conclusión garantizada por el teorema |
| :---: | :---: | --- |
| Sí | Sí | **Existencia y unicidad** garantizadas en algún intervalo abierto $I_0$ centrado en $x_0$. |
| Sí | No | Solo **existencia** (Peano); **NO se garantiza unicidad** (pueden cruzarse varias curvas solución). |
| No | — | El teorema **no aplica**; se requiere análisis directo de la ecuación. |

![Región de existencia y unicidad para y'=sqrt(y-x) y no unicidad en y'=3y^(2/3)](../assets/u01_fig02_region_existencia_unicidad.svg){#fig-u1-02}
*Figura 1.2 — Comparación geométrica del Teorema de Existencia y Unicidad. (a) Para $y' = \sqrt{y-x}$, tanto $f$ como $\partial f/\partial y$ son continuas en el semiplano abierto $y > x$; como $(0,1)$ admite un rectángulo abierto $R$ contenido en esa región, existe una única curva solución local. (b) Para $y' = 3y^{2/3}$, $\partial f/\partial y = 2y^{-1/3}$ es discontinua sobre toda la recta $y = 0$, permitiendo que por $(0,0)$ pasen múltiples soluciones ($y_1 = 0$, $y_2 = x^3$ y familias pegadas $y_3$).*

### Ejercicio 1.2 — Análisis de existencia y unicidad en dos PVI de final (Final 01/12/2026 y Final Dic 2024) {#ej-u1-02}

**Enunciado:**
- **Parte A (Final 01/12/2026, Ej. 1.b):** ¿Garantiza el Teorema de Existencia y Unicidad la unicidad de la solución del PVI $y' = 3y^{2/3}$, $y(0) = 0$? Verifique que $y = 0$ e $y = x^3$ son soluciones.
- **Parte B (Final Diciembre 2024, Ej. 1.b):** Determine, si es posible, la región del plano donde la ecuación diferencial $y' = \sqrt{y - x}$, $y(0) = 1$, tenga solución única.

**Datos:**
- Parte A: $f(x, y) = 3y^{2/3}$, punto inicial $(x_0, y_0) = (0, 0)$.
- Parte B: $f(x, y) = \sqrt{y - x}$, punto inicial $(x_0, y_0) = (0, 1)$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución — Parte A ($y' = 3y^{2/3},\ y(0) = 0$):**

1. **Identificación de $f$ y cálculo de $\partial f/\partial y$:**
   $$f(x, y) = 3y^{2/3} = 3\sqrt[3]{y^2}$$
   Derivamos parcialmente respecto de $y$ (para $y \neq 0$):
   $$\frac{\partial f}{\partial y}(x, y) = 3 \cdot \frac{2}{3} y^{\frac{2}{3} - 1} = 2y^{-1/3} = \frac{2}{\sqrt[3]{y}}$$

2. **Análisis de continuidad alrededor de $(0, 0)$:**
   - $f(x, y) = 3\sqrt[3]{y^2}$ es **continua en todo $\mathbb{R}^2$** (la raíz cúbica está definida y es continua para todo real).
   - $\frac{\partial f}{\partial y}(x, y) = \frac{2}{\sqrt[3]{y}}$ **no está definida ni es continua en $y = 0$** (diverge cuando $y \to 0$).
   - Por lo tanto, **no existe ningún rectángulo $R$** que contenga a $(0, 0)$ en su interior donde $\frac{\partial f}{\partial y}$ sea continua. **El teorema NO garantiza la unicidad.**

3. **Verificación explícita de dos soluciones distintas:**
   - Para $y_1(x) = 0$:
     - Condición inicial: $y_1(0) = 0$. ✓
     - Sustitución en la EDO: $y_1'(x) = 0$ y $3(y_1)^{2/3} = 3(0)^{2/3} = 0$. Identidad $0 = 0$ para todo $x \in \mathbb{R}$. ✓
   - Para $y_2(x) = x^3$:
     - Condición inicial: $y_2(0) = 0^3 = 0$. ✓
     - Sustitución en la EDO: $y_2'(x) = 3x^2$ y $3(y_2)^{2/3} = 3(x^3)^{2/3} = 3\sqrt[3]{x^6} = 3x^2$. Identidad $3x^2 = 3x^2$ para todo $x \in \mathbb{R}$. ✓
   - *(Observación adicional):* existen infinitas soluciones pegando tramos en cualquier $c \ge 0$: $y_c(x) = 0$ si $x \le c$ y $y_c(x) = (x - c)^3$ si $x > c$ (todas diferenciables en $x = c$ porque las derivadas laterales valen $0$).

**Planteo y resolución — Parte B ($y' = \sqrt{y - x},\ y(0) = 1$):**

1. **Identificación de $f$ y su dominio:**
   $$f(x, y) = \sqrt{y - x} = (y - x)^{1/2}$$
   Para que $f$ sea real y continua se requiere radicando no negativo:
   $$y - x \ge 0 \iff y \ge x$$

2. **Cálculo de $\partial f/\partial y$ y su dominio:**
   $$\frac{\partial f}{\partial y}(x, y) = \frac{1}{2}(y - x)^{-1/2}\cdot 1 = \frac{1}{2\sqrt{y - x}}$$
   Para que $\frac{\partial f}{\partial y}$ exista (sin división por cero) y sea continua se requiere desigualdad **estricta**:
   $$y - x > 0 \iff y > x$$

3. **Intersección de regiones y chequeo del punto inicial:**
   - La región donde **ambas** ($f$ y $\partial f/\partial y$) son continuas es el **semiplano abierto superior** $D = \{(x, y) \in \mathbb{R}^2 : y > x\}$, excluyendo la recta frontera $y = x$.
   - Verificamos el punto inicial $(x_0, y_0) = (0, 1)$: se cumple $1 > 0$, por lo que $(0, 1)$ pertenece al interior de un rectángulo cerrado $R \subset \{(x, y) : y > x\}$ (por ejemplo, $R = [-0{,}5;\ 0{,}5] \times [0{,}6;\ 1{,}4]$).
   - **Conclusión:** el PVI tiene **solución única** garantizada en algún intervalo abierto $I_0 = (-h, h)$ alrededor de $x_0 = 0$.

**Verificación (Python / SymPy):**
Se verificó con SymPy la identidad $y_2'(x) - 3(y_2(x))^{2/3} = 0$ para $y_2 = x^3$ (y $0$ para $y_1 = 0$), así como la localización numérica del rectángulo $R$ y la curva solución local en la [Figura 1.2](#fig-u1-02).

**Errores típicos:**
- En la Parte B, escribir $y \ge x$ en lugar de $y > x$ (olvidando excluir la recta donde se anula el denominador de $\partial f/\partial y$).
- En la Parte A, concluir que "no existe solución" cuando lo único que no se garantiza es la unicidad.
- No despejar $y'$ antes de leer $f(x, y)$ en ecuaciones implícitas como $xy' = y$ (en ese caso $f = y/x$, no $f = y$).

</details>

> 📚 **Fuente:** `Ecuaciones diferenciales2 .pdf` (pp. 2–3, 13–17); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 1.2 (PDF pp. 48–54 / libro pp. 14–20); `TP1-CA.pdf` (p. 2)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 1](#final-2026-12-ej1), [Final Dic 2025 — Ej. 1](#final-2025-12-ej1), [Final Feb 2025 (2.°) — Ej. 1](#final-2025-02b-ej1), [Final Dic 2024 — Ej. 1](#final-2024-12-ej1), [Final Nov 2024 — Ej. 1](#final-2024-11-ej1), [Final 01/07/2023 — Ej. 1](#final-2023-07a-ej1), [Final 29/06/2021 — Ej. 1](#final-2021-06-ej1)

---

## 1.3 Variables separables, EDO lineal (factor integrante) y ecuación de Bernoulli {#tema-u1-metodos-resolucion}

**Palabras clave:** variables separables, ecuación reducible, ecuación diferencial lineal de primer orden, factor integrante, ecuación de Bernoulli | **Requisitos previos:** [1.1 Definiciones y clasificación](#tema-u1-definiciones-y-primitiva), [1.2 PVI y Existencia y Unicidad](#tema-u1-pvi-existencia-unicidad)

### Intuición y mapa de selección de método

No existe una fórmula universal para integrar cualquier EDO de primer orden. En la práctica se reconoce primero la **estructura algebraica** de $y' = f(x, y)$ y se aplica la transformación exacta que permite aislar derivadas e integrar miembro a miembro (ver el árbol de decisión de la [Figura 1.3](#fig-u1-03)).

### 1. Variables separables y reducibles a separables

::: formula {#form-u1-separables}
**Ecuación diferencial a variables separables**

$$\frac{dy}{dx} = g(x)\,h(y) \;\Longrightarrow\; \int \frac{dy}{h(y)} = \int g(x)\,dx + C \qquad (h(y) \neq 0)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $g(x)$ | Factor que depende **solo** de $x$ | Continua en $I_x \subseteq \mathbb{R}$ | — |
| $h(y)$ | Factor que depende **solo** de $y$ | Continua en $I_y \subseteq \mathbb{R}$ | Si $h(y_0)=0$, $y \equiv y_0$ es solución constante |
| $C$ | Constante arbitraria de integración | $C \in \mathbb{R}$ | Se fija con la condición inicial del PVI |

- **Hipótesis / Validez:** Al dividir por $h(y)$ se asume $h(y) \neq 0$. Siempre se deben comprobar por separado las raíces $y_0$ de $h(y) = 0$: las funciones constantes $y(x) \equiv y_0$ son soluciones de equilibrio que pueden ser soluciones singulares perdidas al dividir.
:::

**Caso reducible a variables separables ($y' = f(ax + by)$):**
Si $a = 0$ o $b = 0$, la ecuación ya es separable. Si $a \neq 0$ y $b \neq 0$, se realiza el cambio de variable:
$$z = ax + by \implies z' = a + b\,y' \implies y' = \frac{z' - a}{b}$$
Sustituyendo en $y' = f(ax + by)$ se obtiene la EDO **separable** en $z(x)$:
$$\frac{z' - a}{b} = f(z) \implies \frac{dz}{dx} = b\,f(z) + a \implies \int \frac{dz}{b\,f(z) + a} = x + C$$
Finalmente se deshace el cambio reemplazando $z = ax + by$. *(Ejemplo clásico de cátedra: $y' = \operatorname{sen}(x + y)$, donde $u = x + y \implies u' = 1 + \operatorname{sen} u$.)*

### 2. EDO lineal de primer orden y deducción del factor integrante *(Demostración obligatoria)*

Usaremos la notación de los finales UCASAL $y' + a(x)y = b(x)$, que equivale directamente a la notación $y' + P(x)y = f(x)$ de Zill y los apuntes de cátedra ($a(x) \equiv P(x)$, $b(x) \equiv f(x)$).

::: formula {#form-u1-factor-integrante}
**Factor integrante y solución general de la EDO lineal de 1.° orden**

$$y' + a(x)\,y = b(x) \implies \mu(x) = e^{\int a(x)\,dx}$$
$$y(x) = e^{-\int a(x)\,dx}\!\left(\int e^{\int a(x)\,dx}\,b(x)\,dx + C\right)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $a(x)$ | Coeficiente de $y$ en la **forma estándar** | Continua en $I \subseteq \mathbb{R}$ | Exige coeficiente $1$ delante de $y'$ |
| $b(x)$ | Término independiente (entrada/excitación) | Continua en $I \subseteq \mathbb{R}$ | Si $b(x) \equiv 0$, $y_h(x) = Ce^{-\int a(x)\,dx}$ |
| $\mu(x)$ | Factor integrante ($\mu'(x) = a(x)\mu(x)$) | $\mu(x) > 0$ en $I$ | Nunca se anula en $I$ |
| $A(x)$ | Una primitiva fija de $a(x)$ ($A'(x) = a(x)$) | $C^1(I)$ | Se elige constante de integración $0$ |
| $C$ | Constante arbitraria de integración | $C \in \mathbb{R}$ | — |

- **Hipótesis / Validez:** La ecuación debe escribirse primero en forma estándar (dividiendo por $a_1(x) \neq 0$ en $I$), y $a(x), b(x)$ deben ser continuas en $I$.
:::

#### Demostración completa ("Hoja en blanco") — Factor integrante

**Hipótesis:** Sean $a(x)$ y $b(x)$ funciones continuas en un intervalo abierto $I \subseteq \mathbb{R}$. Consideramos la EDO lineal en forma estándar:
$$\frac{dy}{dx} + a(x)\,y = b(x) \tag{1}$$

1. **Multiplicación por un factor integrante desconocido $\mu(x) > 0$:**
   Multiplicamos ambos miembros de (1) por una función derivable $\mu(x) > 0$ definida en $I$:
   $$\mu(x)\,\frac{dy}{dx} + \mu(x)\,a(x)\,y = \mu(x)\,b(x) \tag{2}$$

2. **Imposición de la regla del producto:**
   Deseamos que el miembro izquierdo de (2) sea exactamente la derivada de un producto:
   $$\frac{d}{dx}\bigl[\mu(x)\,y\bigr] = \mu(x)\,\frac{dy}{dx} + \mu'(x)\,y$$
   Comparando término a término con el miembro izquierdo de (2), la igualdad se cumple si y solo si:
   $$\mu'(x) = a(x)\,\mu(x) \tag{3}$$

3. **Resolución de la EDO separable para $\mu(x)$:**
   Como $\mu(x) > 0$, podemos dividir (3) por $\mu(x)$:
   $$\frac{\mu'(x)}{\mu(x)} = a(x) \iff \frac{d\mu}{\mu} = a(x)\,dx$$
   Integrando ambos miembros (y eligiendo la constante de integración igual a $0$, pues basta encontrar *un* factor integrante particular no nulo):
   $$\ln|\mu(x)| = \int a(x)\,dx = A(x) \implies \mu(x) = e^{\int a(x)\,dx} = e^{A(x)} \tag{4}$$
   Notemos que $\mu(x) = e^{A(x)} > 0$ para todo $x \in I$, lo que garantiza que multiplicar por $\mu(x)$ no introduce soluciones espurias ni pierde soluciones.

4. **Integración directa de (2) y despeje de $y(x)$:**
   Con $\mu(x)$ dado por (4), la ecuación (2) se reescribe exactamente como:
   $$\frac{d}{dx}\bigl[e^{A(x)}\,y\bigr] = e^{A(x)}\,b(x)$$
   Sea $B(x) = \int e^{A(x)}\,b(x)\,dx$ una primitiva del segundo miembro. Si dos funciones tienen igual derivada en un intervalo $I$, difieren en una constante $C \in \mathbb{R}$:
   $$e^{A(x)}\,y = B(x) + C$$
   Multiplicando ambos miembros por $e^{-A(x)}$ obtenemos la **solución general**:
   $$y(x) = \underbrace{C\,e^{-A(x)}}_{y_h(x)} + \underbrace{e^{-A(x)}\,B(x)}_{y_p(x)} = e^{-\int a(x)\,dx}\!\left(\int e^{\int a(x)\,dx}\,b(x)\,dx + C\right) \qquad \blacksquare$$
   *(Cuando $b(x) \equiv 0$, se obtiene $B(x) = 0$ y la solución de la homogénea es $y_h(x) = Ce^{-\int a(x)\,dx}$.)*

> **Guion mental (4 pasos para reconstruir en hoja en blanco):**
> 1. Multiplicar la forma estándar $y' + a(x)y = b(x)$ por $\mu(x) > 0$.
> 2. Igualar el lado izquierdo a $[\mu y]' = \mu y' + \mu' y$ $\implies$ $\mu' = a(x)\mu$.
> 3. Separar e integrar $\ln|\mu| = \int a(x)\,dx$ (tomar cte. $0$) $\implies$ $\mu(x) = e^{\int a(x)\,dx}$.
> 4. Reemplazar en $[\mu y]' = \mu b$, integrar agregando $+C$ y despejar $y = \mu^{-1}\bigl(\int \mu b\,dx + C\bigr)$.

> ⚠️ **Trampa de examen (Estandarización previa y erratas históricas en consignas UCASAL):**
> 1. **Dividir siempre antes de leer $a(x)$:** en $x^2 y' + xy = 1$, $a(x)$ NO es $x$, sino $\frac{x}{x^2} = \frac{1}{x}$.
> 2. **Errata impresa en Final Noviembre 2023 (Ej. 1.a):** la consigna impresa dice $y' + a(x)y = b(y)$. Se trata de una errata tipográfica por $b(x)$ en la EDO lineal de primer orden.
> 3. **Errata impresa en Final Febrero 2026 (Ej. 1.a):** la consigna mezcla variables al escribir $y' + a(x)y = b(t)$. Debe leerse $b(x)$, con la misma variable independiente $x$.

### 3. Ecuación diferencial de Bernoulli para todos los valores de $n$ *(Demostración obligatoria)*

Una **ecuación diferencial de Bernoulli** es toda EDO de primer orden de la forma:
$$y' + a(x)\,y = b(x)\,y^n, \qquad n \in \mathbb{R}$$
donde $a(x)$ y $b(x)$ son continuas en un intervalo $I \subseteq \mathbb{R}$.

::: formula {#form-u1-bernoulli}
**Reducción de la ecuación de Bernoulli (todos los casos de $n \in \mathbb{R}$)**

$$y' + a(x)\,y = b(x)\,y^n \;\xrightarrow{\;z = y^{1-n}\;(n \neq 0, 1)\;}\; z' + (1 - n)\,a(x)\,z = (1 - n)\,b(x)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $n$ | Exponente real de $y$ en el segundo miembro | $n \in \mathbb{R}$ | Determina si la EDO es lineal ($n=0,1$) o no lineal ($n\neq 0,1$) |
| $a(x), b(x)$ | Funciones continuas de la variable independiente | $C(I)$ | Coeficiente de $y'$ ya normalizado a $1$ |
| $z$ | Variable auxiliar de linealización | $z = y^{1-n}$ | Solo aplica para $n \neq 0$ y $n \neq 1$ |

- **Hipótesis / Validez:** Al dividir por $y^n$ se asume $y \neq 0$. Si $n > 0$, verificar además si $y(x) \equiv 0$ es una solución trivial/singular perdida.
:::

#### Clasificación y demostración completa para TODOS los valores de $n$ ("Hoja en blanco")

1. **Caso $n = 0$:**
   Como $y^0 = 1$ (convención usual en la definición), la ecuación queda:
   $$y' + a(x)\,y = b(x)$$
   Es una **EDO lineal no homogénea de primer orden**. Se resuelve directamente con el factor integrante $\mu(x) = e^{\int a(x)\,dx}$ ([Fórmula](#form-u1-factor-integrante)).

2. **Caso $n = 1$:**
   La ecuación se convierte en:
   $$y' + a(x)\,y = b(x)\,y \iff y' + \bigl[a(x) - b(x)\bigr]\,y = 0$$
   Es simultáneamente una **EDO lineal homogénea** y una **EDO a variables separables**. Separando variables (teniendo en cuenta la solución trivial $y \equiv 0$):
   $$\frac{dy}{y} = -\bigl[a(x) - b(x)\bigr]\,dx \implies \ln|y| = -\int \bigl[a(x) - b(x)\bigr]\,dx + C_1$$
   $$y(x) = C\,e^{-\int [a(x) - b(x)]\,dx} \qquad (C \in \mathbb{R},\text{ incluyendo } C = 0 \text{ para } y \equiv 0)$$

3. **Caso $n \neq 0$ y $n \neq 1$ (EDO no lineal — reducción a lineal):**
   - **Paso 1 (dividir por $y^n$):** suponiendo $y \neq 0$ (y anotando aparte $y \equiv 0$ como posible solución trivial si $n > 0$), multiplicamos ambos miembros por $y^{-n}$:
     $$y^{-n}\,y' + a(x)\,y^{1-n} = b(x) \tag{1}$$
   - **Paso 2 (sustitución):** definimos la nueva variable dependiente:
     $$z = y^{1-n}$$
   - **Paso 3 (derivación por regla de la cadena):** como $1 - n \neq 0$:
     $$z' = \frac{dz}{dx} = (1 - n)\,y^{(1-n)-1}\,y' = (1 - n)\,y^{-n}\,y' \implies y^{-n}\,y' = \frac{z'}{1 - n} \tag{2}$$
   - **Paso 4 (sustitución en (1) y normalización):** reemplazando $y^{1-n} = z$ y (2) en (1):
     $$\frac{z'}{1 - n} + a(x)\,z = b(x)$$
     Multiplicando ambos miembros por $(1 - n)$:
     $$z' + (1 - n)\,a(x)\,z = (1 - n)\,b(x) \tag{3}$$
     La ecuación (3) es una **EDO lineal de primer orden en $z(x)$** con $\tilde{a}(x) = (1 - n)a(x)$ y $\tilde{b}(x) = (1 - n)b(x)$.
   - **Paso 5 (resolución y retorno a $y$):** se resuelve (3) con factor integrante $\mu(x) = e^{\int (1-n)a(x)\,dx}$ y, una vez hallado $z(x)$, se recupera $y(x)$ deshaciendo $y^{1-n} = z(x)$ (cuidando el signo $\pm$ si el exponente produce raíces de índice par). $\qquad \blacksquare$

> **Guion mental (5 pasos para reconstruir en hoja en blanco):**
> 1. Analizar los dos casos lineales: $n=0$ (lineal directa) y $n=1$ (homogénea/separable).
> 2. Para $n \neq 0,1$: dividir por $y^n$ (anotar $y \equiv 0$ si $n>0$).
> 3. Hacer $z = y^{1-n}$ y derivar: $z' = (1-n)y^{-n}y'$.
> 4. Sustituir y multiplicar por $(1-n)$: $z' + (1-n)a(x)z = (1-n)b(x)$.
> 5. Resolver la lineal en $z$ con factor integrante y volver a $y$.

![Diagrama de decisión para clasificar y resolver EDO de primer orden](../assets/u01_fig03_diagrama_decision_edo1.svg){#fig-u1-03}
*Figura 1.3 — Árbol de decisión operativo para identificar la estructura de una EDO de primer orden y seleccionar el método exacto de resolución, incluyendo los tres casos de la ecuación de Bernoulli.*

### Ejercicio 1.3 — EDO lineal con PVI y ecuación de Bernoulli (Apunte de cátedra / TP1) {#ej-u1-03}

**Enunciado:** Resuelva detalladamente las siguientes ecuaciones diferenciales (ejercicios modelo de `Ecuaciones diferenciales3 .pdf`, pp. 11–17):
- **Parte A (Lineal con PVI):** $x^2 y' + x y = 1$, sujeta a $y(1) = 2$.
- **Parte B (Bernoulli):** $y' + \frac{2}{x}\,y = \frac{y^3}{x^2}$.

**Datos:**
- Parte A: intervalo $x > 0$ (pues $x_0 = 1 > 0$ y el coeficiente $x^2$ se anula en $x = 0$).
- Parte B: ecuación de Bernoulli con $n = 3$, $a(x) = \frac{2}{x}$, $b(x) = \frac{1}{x^2}$ (válida en $x \neq 0$).

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Parte A — Lineal de 1.° orden con PVI ($x^2 y' + xy = 1,\ y(1) = 2$):**

1. **Llevar a forma estándar** dividiendo por $x^2$ (para $x > 0$):
   $$y' + \frac{1}{x}\,y = \frac{1}{x^2}$$
   Identificamos $a(x) = \frac{1}{x}$ y $b(x) = \frac{1}{x^2}$ (ambas continuas en $(0, +\infty)$).

2. **Cálculo del factor integrante $\mu(x)$:**
   $$A(x) = \int \frac{1}{x}\,dx = \ln x \quad (\text{pues } x > 0)$$
   $$\mu(x) = e^{A(x)} = e^{\ln x} = x$$

3. **Multiplicar e integrar:**
   $$\frac{d}{dx}\bigl[x\,y\bigr] = x \cdot \frac{1}{x^2} = \frac{1}{x}$$
   Integrando ambos miembros:
   $$x\,y = \int \frac{1}{x}\,dx = \ln x + C \implies y(x) = \frac{\ln x + C}{x}$$

4. **Aplicar la condición inicial $y(1) = 2$:**
   $$2 = \frac{\ln(1) + C}{1} = \frac{0 + C}{1} \implies C = 2$$
   **Solución particular:**
   $$y(x) = \frac{\ln x + 2}{x}, \qquad x \in (0, +\infty)$$

**Parte B — Ecuación de Bernoulli ($y' + \frac{2}{x}y = \frac{y^3}{x^2}$):**

1. **Reconocer $n = 3$ ($\neq 0, 1$) y verificar solución trivial:**
   Como $n = 3 > 0$, la función constante $y(x) \equiv 0$ satisface $0 + 0 = 0$ (solución trivial).

2. **Dividir por $y^3$** (para $y \neq 0$):
   $$y^{-3}\,y' + \frac{2}{x}\,y^{-2} = \frac{1}{x^2}$$

3. **Cambio de variable $z = y^{1-3} = y^{-2}$:**
   $$z' = -2\,y^{-3}\,y' \implies y^{-3}\,y' = -\frac{z'}{2}$$
   Sustituyendo en la ecuación:
   $$-\frac{z'}{2} + \frac{2}{x}\,z = \frac{1}{x^2}$$
   Multiplicando ambos miembros por $-2$ para estandarizar:
   $$z' - \frac{4}{x}\,z = -\frac{2}{x^2}$$

4. **Resolver la EDO lineal en $z(x)$** (para $x > 0$; análogo para $x < 0$):
   $$\tilde{a}(x) = -\frac{4}{x} \implies A(x) = \int -\frac{4}{x}\,dx = -4\ln x = \ln(x^{-4})$$
   $$\mu(x) = e^{\ln(x^{-4})} = x^{-4}$$
   Multiplicando la EDO en $z$ por $\mu(x) = x^{-4}$:
   $$\frac{d}{dx}\bigl[x^{-4}\,z\bigr] = x^{-4}\!\left(-\frac{2}{x^2}\right) = -2\,x^{-6}$$
   Integrando miembro a miembro:
   $$x^{-4}\,z = -2 \cdot \frac{x^{-5}}{-5} + C = \frac{2}{5}\,x^{-5} + C$$
   Multiplicando por $x^4$:
   $$z(x) = \frac{2}{5}\,x^{-1} + C\,x^4 = \frac{2}{5x} + C\,x^4$$

5. **Retornar a la variable original $y$:**
   Como $z = y^{-2} = \frac{1}{y^2}$:
   $$y^{-2}(x) = \frac{2}{5x} + C\,x^4 \implies y(x) = \pm\frac{1}{\sqrt{\dfrac{2}{5x} + C\,x^4}}$$
   (más la solución trivial $y \equiv 0$), válida en los intervalos donde $\frac{2}{5x} + C x^4 > 0$ y $x \neq 0$.

**Verificación (Python / SymPy):**
- Parte A: `dsolve` devolvió exactamente `y(x) = (log(x) + 2)/x`.
- Parte B: sustituyendo $y = \bigl(\frac{2}{5x} + Cx^4\bigr)^{-1/2}$ en $y' + \frac{2}{x}y - \frac{y^3}{x^2}$, SymPy simplificó exactamente a `0`.

**Errores típicos:**
- No dividir por $x^2$ en la Parte A antes de calcular $\mu(x)$ (usando $\mu = e^{x^2/2}$, incorrecto).
- En Bernoulli, olvidar multiplicar el segundo miembro $b(x)$ por $(1 - n)$ al pasar a la EDO lineal en $z$.
- Olvidar la doble rama $\pm$ al despejar $y$ desde $y^{-2}$ u omitir la solución trivial $y \equiv 0$.

</details>

> 📚 **Fuente:** `Ecuaciones diferenciales2 .pdf` (pp. 4–12); `Ecuaciones diferenciales3 .pdf` (pp. 1–17); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 2.2–2.3 y 2.5 (PDF pp. 79–93, 101–104 / libro pp. 45–59, 67–70); `TP1-CA.pdf` (pp. 2–3)
> 📝 **Evaluado en finales:** [Final Feb 2026 — Ej. 1](#final-2026-02-ej1), [Final 27/02/2024 — Ej. 1](#final-2024-02b-ej1), [Final 06/02/2024 — Ej. 1](#final-2024-02a-ej1), [Final Nov 2023 — Ej. 1](#final-2023-11-ej1)

---

## 1.4 Modelos prioritarios para Informática: Enfriamiento de Newton, Mezclas y Circuito RC {#tema-u1-modelos-informatica}

**Palabras clave:** ley de enfriamiento de Newton, mezclas, volumen constante, volumen variable, desborde, circuito RC en serie, constante de tiempo | **Requisitos previos:** [1.2 PVI y Existencia y Unicidad](#tema-u1-pvi-existencia-unicidad), [1.3 Métodos de resolución](#tema-u1-metodos-resolucion)

> **Alcance curricular (Ingeniería en Informática):** Esta sección desarrolla exclusivamente los **3 modelos prioritarios** exigidos para la carrera: **Ley de Enfriamiento de Newton**, **Mezclas (salmuera)** y **Circuito $RC$ en serie**. *(El desagote de tanques / Ley de Torricelli queda excluido por corresponder a otras especialidades).*

### 1.4.1 Ley de Enfriamiento / Calentamiento de Newton

La rapidez con la que cambia la temperatura $T(t)$ de un cuerpo es proporcional a la diferencia entre su temperatura actual y la temperatura constante $T_m$ del medio ambiente que lo rodea.

::: formula {#form-u1-enfriamiento-newton}
**Ley de Enfriamiento / Calentamiento de Newton**

$$\frac{dT}{dt} = k\,(T - T_m), \quad T(0) = T_0 \;\Longrightarrow\; T(t) = T_m + (T_0 - T_m)\,e^{kt}$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $T(t)$ | Temperatura del cuerpo en el instante $t$ | $^\circ\mathrm{C}$ o $^\circ\mathrm{F}$ | Tiende asintóticamente a $T_m$ si $t \to \infty$ |
| $T_m$ | Temperatura ambiente del medio (constante) | $^\circ\mathrm{C}$ o $^\circ\mathrm{F}$ | En los apuntes UCASAL suele escribirse $T_A$ |
| $T_0$ | Temperatura inicial del cuerpo en $t = 0$ | $^\circ\mathrm{C}$ o $^\circ\mathrm{F}$ | Si $T_0 > T_m$ enfría; si $T_0 < T_m$ calienta |
| $k$ | Constante de proporcionalidad térmica | $\mathrm{min}^{-1}$ o $\mathrm{s}^{-1}$ | **$k < 0$** siempre (tanto para enfriar como para calentar) |
| $t$ | Tiempo transcurrido | $t \ge 0$ [min, s o h] | Misma unidad temporal que $k^{-1}$ |

- **Hipótesis / Validez:** La EDO es de 1.° orden, **lineal** y a **variables separables**. Requiere $T_m$ constante y distribución térmica uniforme en el cuerpo.
:::

**Deducción rápida (variables separables):**
$$\frac{dT}{T - T_m} = k\,dt \implies \ln|T - T_m| = kt + C_1 \implies T - T_m = C\,e^{kt}$$
Aplicando $T(0) = T_0$: $C = T_0 - T_m$, de donde resulta $T(t) = T_m + (T_0 - T_m)\,e^{kt}$.

**Protocolo de lectura gráfica de parámetros (formato Final Diciembre 2024, Ej. 2):**
Cuando el examen entrega la curva $T(t)$ sin fórmula explícita, los tres parámetros se estiman así:
1. **$T_0$:** leer la intersección de la curva con el eje vertical en $t = 0$.
2. **$T_m$:** leer la **asíntota horizontal** hacia la cual tiende la curva cuando $t \to \infty$.
3. **$k$:** elegir un punto claro intermedio $(t_1, T_1)$ sobre la curva y despejar:
   $$k = \frac{1}{t_1}\,\ln\!\left(\frac{T_1 - T_m}{T_0 - T_m}\right) < 0$$
   *(Chequeo cruzado geométrico: la recta tangente inicial en $(0, T_0)$ tiene pendiente $T'(0) = k(T_0 - T_m)$ y corta a la asíntota $T = T_m$ exactamente en la constante de tiempo térmica $\tau = -1/k$, como se muestra en la [Figura 1.4](#fig-u1-04).)*

![Curva de enfriamiento de Newton y lectura gráfica de parámetros](../assets/u01_fig04_enfriamiento_newton.svg){#fig-u1-04}
*Figura 1.4 — Curva de enfriamiento de Newton correspondiente al Final 01/12/2026 ($T_0 = 100\,^\circ\mathrm{C}$, $T_m = 20\,^\circ\mathrm{C}$, $T(10) = 60\,^\circ\mathrm{C}$). La asíntota horizontal fija $T_m$, el punto de calibración fija $k = -\frac{\ln 2}{10}$ y la tangente inicial corta a $T_m$ en la constante térmica $\tau = -1/k \approx 14{,}43\text{ min}$.*

### 1.4.2 Mezclas (tanques con salmuera a volumen constante y variable)

El balance de masa de un soluto (por ejemplo, sal) disuelto en un tanque perfectamente agitado establece que la rapidez de cambio de la masa de sal $A(t)$ es la diferencia entre la tasa de entrada y la tasa de salida:
$$\frac{dA}{dt} = R_{\text{entrada}} - R_{\text{salida}} = r_e\,c_e - r_s\,\frac{A(t)}{V(t)}$$

::: formula {#form-u1-mezclas}
**Ecuación diferencial de mezclas (volumen constante o variable)**

$$\frac{dA}{dt} + \frac{r_s}{V_0 + (r_e - r_s)\,t}\,A(t) = r_e\,c_e, \qquad A(0) = A_0$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $A(t)$ | Masa de sal disuelta en el tanque en el instante $t$ | lb o kg | $A(t) \ge 0$; **NO** es la concentración |
| $V(t)$ | Volumen de líquido: $V(t) = V_0 + (r_e - r_s)t$ | gal o L | Debe cumplirse $0 < V(t) \le V_{\max}$ |
| $V_0$ | Volumen inicial de líquido en $t = 0$ | gal o L | **NO** confundir con $A_0$ |
| $r_e,\ r_s$ | Caudales volumétricos de entrada y salida | gal/min o L/min | Constantes no negativas |
| $c_e$ | Concentración de sal del flujo entrante | lb/gal o kg/L | Si entra agua pura, $c_e = 0$ |
| $c_s(t)$ | Concentración saliente: $c_s(t) = A(t)/V(t)$ | lb/gal o kg/L | Hipótesis de mezcla instantánea homogénea |

- **Hipótesis / Validez:** Es una EDO de 1.° orden, **lineal** (se resuelve con factor integrante). *Equivalencia con las diapositivas de cátedra (`Aplicaciones 1`):* $Q(t) \equiv V(t)$, $\lambda_e, \lambda_s \equiv c_e, c_s$ y $V_e, V_s \equiv r_e, r_s$.
:::

#### Cuadro comparativo de los 3 regímenes de caudal

| Régimen | Comportamiento de $V(t)$ | Factor integrante $\mu(t)$ | Intervalo de validez y evento crítico |
| --- | --- | --- | --- |
| **$r_e = r_s$** | Constante: $V(t) = V_0$ | $e^{\frac{r_s}{V_0}t}$ | $t \in [0, +\infty)$; $A(\infty) = V_0\,c_e$. |
| **$r_e > r_s$** | Creciente: $V(t) = V_0 + (r_e - r_s)t$ | $\bigl[V_0 + (r_e - r_s)t\bigr]^{\frac{r_s}{r_e - r_s}}$ | **Desborde** si hay capacidad $V_{\max}$: $t_{\text{desb}} = \dfrac{V_{\max} - V_0}{r_e - r_s}$; evaluar $A(t_{\text{desb}})$. |
| **$r_e < r_s$** | Decreciente: $V(t) = V_0 - (r_s - r_e)t$ | $\bigl[V_0 - (r_s - r_e)t\bigr]^{-\frac{r_s}{r_s - r_e}}$ | **Vaciado total** en $t_{\text{vac}} = \dfrac{V_0}{r_s - r_e}$; modelo válido en $0 \le t < t_{\text{vac}}$. |

> ⚠️ **Trampa de examen (Volumen vs. masa inicial y desborde):**
> - No colocar $V_0$ como condición inicial: la condición inicial es siempre la **masa de sal** $A(0) = A_0$ (si inicialmente hay agua pura, $A(0) = 0$).
> - Ante la pregunta *"¿Cuánta sal hay en el tanque cuando se desborda?"* (Fragmento B), los pasos son: (1) verificar $r_e > r_s$, (2) igualar $V(t_{\text{desb}}) = V_{\max}$ para hallar $t_{\text{desb}}$, (3) resolver el PVI para $A(t)$ y (4) evaluar $A(t_{\text{desb}})$ (y si piden concentración final, dividir por $V_{\max}$).

![Esquema de balance de masa en un tanque de mezclas](../assets/u01_fig05_tanque_mezclas.svg){#fig-u1-05}
*Figura 1.5 — Esquema físico del balance de masa en un tanque con mezcla homogénea instantánea. El volumen varía linealmente según la diferencia de caudales $r_e - r_s$, determinando si el sistema mantiene nivel constante, se desborda ($r_e > r_s$) o se vacía ($r_e < r_s$).*

### 1.4.3 Circuito $RC$ en serie

Aplicando la **2.ª Ley de Kirchhoff** (la suma algebraica de las caídas de tensión en una malla cerrada es igual a la fuerza electromotriz aplicada $E(t)$) a un resistor $R$ y un capacitor $C$ en serie (ver [Figura 1.6](#fig-u1-06)):
$$v_R + v_C = E(t) \implies R\,i(t) + \frac{1}{C}\,q(t) = E(t)$$
Como la corriente eléctrica es la rapidez de variación de la carga, $i(t) = \frac{dq}{dt}$, se obtiene una EDO lineal de primer orden en $q(t)$:

::: formula {#form-u1-circuito-rc}
**Circuito $RC$ en serie (2.ª Ley de Kirchhoff)**

$$R\frac{dq}{dt} + \frac{1}{C}\,q = E(t), \quad q(0) = q_0 \qquad \xrightarrow{\;E(t)=E_0\text{ cte.}\;}\qquad q(t) = C E_0 + (q_0 - C E_0)\,e^{-\frac{t}{RC}}$$

| Símbolo | Significado físico / matemático | Dominio / Unidades (SI) | Restricciones |
| --- | --- | --- | --- |
| $q(t)$ | Carga eléctrica en el capacitor | culombios [$\mathrm{C}$] | $i(t) = dq/dt$ |
| $i(t)$ | Corriente eléctrica en la malla | amperios [$\mathrm{A} = \mathrm{C/s}$] | En $E_0$ cte.: $i(t) = \frac{E_0 - q_0/C}{R}e^{-t/(RC)}$ |
| $R$ | Resistencia eléctrica | ohmios [$\Omega$] | $R > 0$ |
| $C$ | Capacitancia del condensador | faradios [$\mathrm{F}$] | $C > 0$ |
| $E(t)$ | Fuerza electromotriz (tensión aplicada) | voltios [$\mathrm{V}$] | Constante, sinusoidal o por tramos |
| $\tau = RC$ | Constante de tiempo del circuito | segundos [$\mathrm{s}$] | Controla la rapidez de carga/descarga |

- **Hipótesis / Validez:** EDO lineal de 1.° orden con factor integrante $\mu(t) = e^{t/(RC)}$. Al llevar a forma estándar se divide siempre por $R$: $q' + \frac{1}{RC}q = \frac{E(t)}{R}$.
:::

![Circuito eléctrico RC en serie gobernado por la 2.ª Ley de Kirchhoff](../assets/u01_fig06_circuito_rc.svg){#fig-u1-06}
*Figura 1.6 — Esquema del circuito $RC$ en serie. Las caídas de tensión $v_R = R\,i$ y $v_C = q/C$ igualan a la fuente $E(t)$; al sustituir $i(t) = dq/dt$ resulta la EDO lineal de primer orden de la [Fórmula](#form-u1-circuito-rc).*

---

### Ejercicio 1.4 — Enfriamiento de Newton: solución analítica y lectura gráfica (Final 01/12/2026) {#ej-u1-04}

**Enunciado:** Un cuerpo a $100\,^\circ\mathrm{C}$ se coloca en un medio a $20\,^\circ\mathrm{C}$ y a los $10\text{ min}$ alcanza $60\,^\circ\mathrm{C}$. Con la ley de enfriamiento de Newton, halle $T(t)$ y el tiempo necesario para llegar a $30\,^\circ\mathrm{C}$.

**Datos:** $T_0 = T(0) = 100\,^\circ\mathrm{C}$, $T_m = 20\,^\circ\mathrm{C}$, $T(10) = 60\,^\circ\mathrm{C}$. Incógnitas: $T(t)$ y $t^*$ tal que $T(t^*) = 30\,^\circ\mathrm{C}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Planteo del PVI** ([Fórmula](#form-u1-enfriamiento-newton)):
   $$\frac{dT}{dt} = k\,(T - 20), \qquad T(0) = 100$$

2. **Separación de variables e integración:**
   $$\int \frac{dT}{T - 20} = \int k\,dt \implies \ln|T - 20| = kt + C_1 \implies T(t) = 20 + C\,e^{kt}$$
   *(Como $T(t) > 20$ para todo $t \ge 0$, podemos retirar el valor absoluto con $C > 0$.)*

3. **Cálculo de $C$ usando $T(0) = 100$:**
   $$100 = 20 + C\,e^{0} \implies C = 80 \implies T(t) = 20 + 80\,e^{kt}$$

4. **Cálculo de $k$ usando $T(10) = 60$:**
   $$60 = 20 + 80\,e^{10k} \implies 40 = 80\,e^{10k} \implies e^{10k} = \frac{1}{2}$$
   Tomando logaritmo natural en ambos miembros:
   $$10k = \ln\!\left(\frac{1}{2}\right) = -\ln 2 \implies k = -\frac{\ln 2}{10} \approx -0{,}06931\text{ min}^{-1}$$
   Por lo tanto, la ley de temperatura es:
   $$T(t) = 20 + 80\,e^{-\frac{\ln 2}{10}t} = 20 + 80\cdot 2^{-t/10}\;[^\circ\mathrm{C}]$$

5. **Tiempo necesario para alcanzar $30\,^\circ\mathrm{C}$:**
   $$30 = 20 + 80\cdot 2^{-t^*/10} \implies 10 = 80\cdot 2^{-t^*/10} \implies 2^{-t^*/10} = \frac{1}{8} = 2^{-3}$$
   Igualando exponentes:
   $$-\frac{t^*}{10} = -3 \implies t^* = 30\text{ min}$$

*(Nota para consignas gráficas como Final Diciembre 2024, Ej. 2: si en lugar de texto se entrega una curva $T(t)$, se lee $T_0$ en $t=0$, $T_m$ como la asíntota horizontal, se toma un punto legible $(t_1, T_1)$ y se repite exactamente el paso 4 para estimar $k$.)*

**Verificación (Python / SymPy):**
Se verificó con SymPy: $k = -\ln(2)/10 \approx -0{,}0693147\text{ min}^{-1}$, $T(t) = 20 + 80/2^{t/10}$ y $t^* = 30\text{ min}$ exactos. Además, cada $10\text{ min}$ la diferencia $(T - T_m)$ se reduce exactamente a la mitad: $80 \to 40 \to 20 \to 10$ en $t = 0, 10, 20, 30\text{ min}$.

**Errores típicos:**
- Obtener $k > 0$ al invertir el cociente dentro del logaritmo (con $k > 0$ la temperatura divergiría a $+\infty$).
- Olvidar restar $T_m$ antes de despejar el logaritmo (escribir $\ln(60/100)$ en lugar de $\ln((60-20)/(100-20))$).

</details>

### Ejercicio 1.5 — Mezclas a volumen variable y protocolo de desborde (Final 29/06/2021 y Fragmento B) {#ej-u1-05}

**Enunciado:** Un tanque grande se llena parcialmente con $100\text{ gal}$ de fluido en los cuales están disueltas $10\text{ lb}$ de sal. Al tanque se bombea salmuera que contiene $\frac{1}{2}\text{ lb/gal}$, a razón de $6\text{ gal/min}$. La solución perfectamente mezclada sale a $4\text{ gal/min}$.
1. Encuentre la cantidad de libras de sal presentes en el tanque después de $30\text{ min}$.
2. *(Anexo Fragmento B):* Si el tanque tiene una capacidad máxima $V_{\max}$ (con $V_{\max} > 100\text{ gal}$), explique los pasos exactos para determinar cuánta sal contiene cuando comienza a desbordarse.

**Datos:** $V_0 = 100\text{ gal}$, $A(0) = 10\text{ lb}$, $c_e = \frac{1}{2}\text{ lb/gal}$, $r_e = 6\text{ gal/min}$, $r_s = 4\text{ gal/min}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Volumen en función del tiempo:**
   $$V(t) = V_0 + (r_e - r_s)\,t = 100 + (6 - 4)\,t = 100 + 2t\;[\mathrm{gal}]$$
   Como $r_e > r_s$, el volumen crece continuamente.

2. **Tasas de entrada y salida de sal:**
   $$R_{\text{entrada}} = r_e\,c_e = 6 \cdot \frac{1}{2} = 3\text{ lb/min}$$
   $$R_{\text{salida}} = r_s\,\frac{A(t)}{V(t)} = 4\,\frac{A(t)}{100 + 2t} = \frac{2}{50 + t}\,A(t)\;[\text{lb/min}]$$

3. **EDO lineal en forma estándar:**
   $$\frac{dA}{dt} + \frac{2}{50 + t}\,A(t) = 3, \qquad A(0) = 10$$

4. **Factor integrante $\mu(t)$** (para $t \ge 0$, donde $50 + t > 0$):
   $$\int \frac{2}{50 + t}\,dt = 2\ln(50 + t) = \ln\bigl[(50 + t)^2\bigr] \implies \mu(t) = (50 + t)^2$$

5. **Multiplicación e integración:**
   $$\frac{d}{dt}\bigl[(50 + t)^2\,A(t)\bigr] = 3(50 + t)^2$$
   Integrando con sustitución $u = 50 + t$, $du = dt$:
   $$(50 + t)^2\,A(t) = \int 3u^2\,du = u^3 + C = (50 + t)^3 + C$$
   Despejando $A(t)$:
   $$A(t) = (50 + t) + \frac{C}{(50 + t)^2}$$

6. **Cálculo de $C$ con $A(0) = 10$:**
   $$10 = 50 + \frac{C}{50^2} \implies -40 = \frac{C}{2500} \implies C = -40 \cdot 2500 = -100\,000$$
   **Ley de masa de sal:**
   $$A(t) = (50 + t) - \frac{100\,000}{(50 + t)^2}\;[\mathrm{lb}]$$

7. **Evaluación en $t = 30\text{ min}$:**
   $$50 + 30 = 80, \qquad 80^2 = 6400$$
   $$A(30) = 80 - \frac{100\,000}{6400} = 80 - \frac{1000}{64} = 80 - \frac{125}{8} = \frac{640 - 125}{8} = \frac{515}{8} = 64{,}375\text{ lb}$$

8. **Protocolo para responder cuánta sal hay al desbordarse (Fragmento B):**
   - Confirmar que $r_e > r_s$ (en este problema, $6 > 4$, luego el tanque efectivamente se llena).
   - Igualar $V(t_{\text{desb}}) = V_{\max}$ y despejar el instante de desborde:
     $$100 + 2t_{\text{desb}} = V_{\max} \implies t_{\text{desb}} = \frac{V_{\max} - 100}{2}\;[\mathrm{min}]$$
   - Evaluar la función de sal hallada en $t = t_{\text{desb}}$:
     $$A(t_{\text{desb}}) = (50 + t_{\text{desb}}) - \frac{100\,000}{(50 + t_{\text{desb}})^2}\;[\mathrm{lb}]$$
     *(Una vez que comienza a desbordarse, el volumen se mantiene constante en $V_{\max}$ y el modelo cambia a uno de volumen constante).*

**Verificación (Python / SymPy y sentido físico):**
- SymPy (`dsolve`) confirmó $A(30) = \frac{515}{8} = 64{,}375\text{ lb}$ exactamente.
- Sentido físico: en $t = 0$ la concentración es $c(0) = 10/100 = 0{,}1\text{ lb/gal}$; la concentración entrante es $c_e = 0{,}5\text{ lb/gal}$. En $t = 30\text{ min}$, $V(30) = 160\text{ gal}$ y $c(30) = \frac{64{,}375}{160} \approx 0{,}4023\text{ lb/gal}$, estrictamente comprendida entre $0{,}1$ y $0{,}5\text{ lb/gal}$. ✓

**Errores típicos:**
- Usar $A(0) = 100$ (volumen) en vez de $A(0) = 10$ (masa de sal).
- Omitir el factor $2$ de la simplificación $\frac{4}{100+2t} = \frac{2}{50+t}$ o suponer erróneamente volumen constante $V(t) = 100$.

</details>

### Ejercicio 1.6 — Carga y corriente en un circuito RC en serie (Final 29/06/2021) {#ej-u1-06}

**Enunciado:** Una fuerza electromotriz constante de $100\text{ V}$ se aplica a un circuito $RC$ en serie donde la resistencia es de $200\,\Omega$ y la capacitancia es de $10^{-4}\text{ F}$. Encuentre la carga $q(t)$ en el capacitor si $q(0) = 0$. Determine la corriente $i(t)$.

**Datos:** $E_0 = 100\text{ V}$, $R = 200\,\Omega$, $C = 10^{-4}\text{ F}$, $q(0) = 0\text{ C}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Planteo por 2.ª Ley de Kirchhoff** ([Fórmula](#form-u1-circuito-rc)):
   $$200\frac{dq}{dt} + \frac{1}{10^{-4}}\,q = 100 \implies 200\frac{dq}{dt} + 10\,000\,q = 100$$

2. **Normalización a forma estándar** (dividiendo todo por $R = 200$):
   $$\frac{dq}{dt} + 50\,q = \frac{1}{2}, \qquad q(0) = 0$$

3. **Factor integrante $\mu(t)$:**
   $$\mu(t) = e^{\int 50\,dt} = e^{50t}$$

4. **Multiplicación e integración:**
   $$\frac{d}{dt}\bigl[e^{50t}\,q(t)\bigr] = \frac{1}{2}\,e^{50t}$$
   Integrando ambos miembros:
   $$e^{50t}\,q(t) = \frac{1}{2}\cdot\frac{e^{50t}}{50} + K = \frac{1}{100}\,e^{50t} + K$$
   Multiplicando por $e^{-50t}$:
   $$q(t) = \frac{1}{100} + K\,e^{-50t}$$

5. **Aplicar la condición inicial $q(0) = 0$:**
   $$0 = \frac{1}{100} + K\,e^0 \implies K = -\frac{1}{100}$$
   **Carga del capacitor:**
   $$q(t) = \frac{1}{100}\bigl(1 - e^{-50t}\bigr) = 0{,}01\bigl(1 - e^{-50t}\bigr)\;[\mathrm{C}]$$

6. **Determinación de la corriente $i(t) = dq/dt$:**
   $$i(t) = \frac{d}{dt}\Bigl[0{,}01 - 0{,}01\,e^{-50t}\Bigr] = -0{,}01\,(-50)\,e^{-50t} = 0{,}5\,e^{-50t}\;[\mathrm{A}]$$

**Verificación (Python / SymPy y sentido físico):**
- SymPy (`dsolve`) confirmó exactamente $q(t) = \frac{1}{100} - \frac{1}{100}e^{-50t}$ e $i(t) = \frac{1}{2}e^{-50t}$.
- Chequeo físico: la constante de tiempo es $\tau = RC = 200 \cdot 10^{-4} = 0{,}02\text{ s}$ (y $1/\tau = 50\text{ s}^{-1}$). En $t = 0^+$, el capacitor descargado actúa como cortocircuito: $i(0^+) = E_0/R = 100/200 = 0{,}5\text{ A}$. Cuando $t \to \infty$, el capacitor queda cargado a $q(\infty) = CE_0 = 10^{-4}\cdot 100 = 0{,}01\text{ C}$ y la corriente decae a $i(\infty) = 0\text{ A}$. ✓

**Errores típicos:**
- Dividir erróneamente $\frac{1}{C} = \frac{1}{10^{-4}}$ (escribiendo $10^{-4}$ en lugar de $10\,000$).
- Olvidar la regla de la cadena ($-50$) al derivar $q(t)$ para obtener $i(t)$.

</details>

> 📚 **Fuente:** `Aplicaciones 1 (3).pdf` (pp. 1–2, 7–9); `Aplicaciones 2.pdf` (pp. 1–3, 11–12); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 1.3 y 2.7 (PDF pp. 55–66, 109–118 / libro pp. 21–32, 75–84); `TP2-CA-22.pdf` (pp. 2–4)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 1](#final-2026-12-ej1), [Final Feb 2026 — Ej. 2](#final-2026-02-ej2), [Final Dic 2024 — Ej. 2](#final-2024-12-ej2), [Final 06/02/2024 — Ej. 1](#final-2024-02a-ej1), [Final Nov 2023 — Ej. 1](#final-2023-11-ej1), [Final 29/06/2021 — Ej. 2](#final-2021-06-ej2), [Anexo B — Ej. 1](#final-anexo-b-ej1)

---

## Autoevaluación rápida — Unidad 1

1. **¿Puede la ecuación $(y - x)\,dx + 2x\,dy = 0$ ser lineal y no lineal a la vez?** Justifique.

<details class="solucion">
<summary>Ver respuesta</summary>

Sí, según qué variable se considere dependiente. Si se toma $y = y(x)$, resulta $2x\,y' + y = x$, que es **lineal** en $y$. Si se toma $x = x(y)$, resulta $(y - x)\frac{dx}{dy} + 2x = 0$, que es **no lineal** en $x$ debido al producto $x\,\frac{dx}{dy}$.

</details>

2. **En el Teorema de Existencia y Unicidad para $y' = f(x, y)$, $y(x_0) = y_0$, si $\partial f/\partial y$ NO es continua en $(x_0, y_0)$, ¿es correcto afirmar que el PVI no tiene solución única?**

<details class="solucion">
<summary>Ver respuesta</summary>

**No.** Las hipótesis del teorema son condiciones **suficientes, no necesarias**. Cuando falla la continuidad de $\partial f/\partial y$, el teorema no permite concluir ni la existencia ni la unicidad: pueden existir infinitas soluciones (como en $y' = 3y^{2/3},\ y(0)=0$), o igualmente existir una única solución que deba probarse por otro medio.

</details>

3. **En la ecuación de Bernoulli $y' + a(x)y = b(x)y^n$, ¿por qué no se utiliza la sustitución $z = y^{1-n}$ cuando $n = 0$ o $n = 1$?**

<details class="solucion">
<summary>Ver respuesta</summary>

Porque en ambos casos la ecuación **ya es lineal**: si $n = 0$, resulta $y' + a(x)y = b(x)$ (lineal no homogénea, y $z = y$ es la sustitución identidad); si $n = 1$, resulta $y' + [a(x)-b(x)]y = 0$ (lineal homogénea y separable, mientras que $z = y^0 = 1$ destruye toda la información sobre $y$).

</details>

4. **En un problema de mezclas con $r_e > r_s$ y capacidad máxima $V_{\max}$, ¿qué cambia si nos piden la cantidad de sal *cuando se desborda* en lugar de la concentración?**

<details class="solucion">
<summary>Ver respuesta</summary>

En ambos casos se halla primero el instante de desborde $t_{\text{desb}} = \frac{V_{\max} - V_0}{r_e - r_s}$ y se resuelve el PVI para $A(t)$. La **cantidad de sal** al desbordarse es directamente $A(t_{\text{desb}})$ [lb o kg], mientras que la **concentración** es el cociente $c(t_{\text{desb}}) = \frac{A(t_{\text{desb}})}{V_{\max}}$ [lb/gal o kg/L].

</details>
