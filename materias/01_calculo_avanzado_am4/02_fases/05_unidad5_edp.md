# Unidad 5 — Ecuaciones en Derivadas Parciales (EDP)

> **Prioridad de examen UCASAL (Informática):** **Baja / defensivo** — ausente en los finales de 2025–2026, pero presente entre 2021 y 2024 como consigna conceptual (definición y ejemplo) o como deducción de la **ecuación de onda** y sus soluciones producto.
> **Alcance filtrado (Informática):** se incluyen únicamente la definición/clasificación de EDP de 2.° orden, el método de separación de variables y la **ecuación de onda unidimensional**. Se **excluyen** expresamente la ecuación de transmisión de calor (exclusiva de Ing. Industrial), las coordenadas no rectangulares y los métodos numéricos/transformadas de EDP (Zill Cap. 12–14 e integral de Fourier).

---

## 5.1 Definición, clasificación de EDP de 2.° orden y separación de variables {#tema-u5-clasificacion-separacion-variables}

**Palabras clave:** ecuación en derivadas parciales, orden y linealidad, discriminante B²-4AC, hiperbólica, parabólica, elíptica, separación de variables | **Requisitos previos:** [Definiciones y clasificación de EDO](#tema-u1-definiciones-y-primitiva), [Principio de superposición](#tema-u2-teoria-preliminar-wronskiano)

### Intuición ingenieril
En los modelos de las Unidades 1 a 4 la incógnita dependía de una sola variable (por ejemplo, el tiempo $t$). Cuando una magnitud física varía simultáneamente **en el espacio y en el tiempo** —como el desplazamiento $u(x,t)$ de una cuerda vibrante o el potencial eléctrico $u(x,y)$ en una placa—, aparecen derivadas parciales respecto de dos o más variables independientes. El **discriminante** de los coeficientes de 2.° orden permite identificar el tipo de fenómeno y qué condiciones de frontera/iniciales corresponden, mientras que la **separación de variables** transforma la EDP en un par de EDO ya conocidas.

### Definiciones y Principio de Superposición
Una **ecuación en derivadas parciales (EDP)** relaciona una función incógnita $u(x, y)$ (o $u(x, t)$) de dos o más variables independientes con sus derivadas parciales.
- **Orden:** el mayor orden de derivada parcial presente en la ecuación.
- **Linealidad:** $u$ y todas sus derivadas parciales aparecen elevadas a la primera potencia y sin productos entre sí.
- **Homogeneidad:** en la forma lineal general, si el término fuente $G(x, y) \equiv 0$, la EDP es **homogénea**; en caso contrario, es **no homogénea**.

**Principio de Superposición (Zill, Teorema 11.1):** si $u_1, u_2, \dots, u_k$ son soluciones de una EDP lineal **homogénea**, cualquier combinación lineal $u = \sum_{j=1}^k c_j u_j$ (y, bajo condiciones de convergencia adecuadas, la serie infinita $u = \sum_{n=1}^{\infty} c_n u_n$) también es solución.

::: formula {#form-u5-clasificacion-edp}
**Forma general y clasificación de EDP lineales de 2.° orden (coeficientes constantes)**

$$A\,\frac{\partial^2 u}{\partial x^2} + B\,\frac{\partial^2 u}{\partial x\,\partial y} + C\,\frac{\partial^2 u}{\partial y^2} + D\,\frac{\partial u}{\partial x} + E\,\frac{\partial u}{\partial y} + F\,u = 0$$

Con al menos uno de $A, B, C$ distinto de cero, el tipo de EDP queda determinado por el **discriminante** $\Delta = B^2 - 4AC$:

| Condición sobre $\Delta = B^2 - 4AC$ | Clasificación | Ecuación modelo típica | Alcance Informática |
| --- | --- | --- | --- |
| $B^2 - 4AC > 0$ | **Hiperbólica** | Ecuación de onda: $a^2 u_{xx} - u_{tt} = 0$ | **Sí (prioritaria)** |
| $B^2 - 4AC = 0$ | **Parabólica** | Difusión: $u_{xx} - u_t = 0$ | Solo mención clasificatoria |
| $B^2 - 4AC < 0$ | **Elíptica** | Ecuación de Laplace: $u_{xx} + u_{yy} = 0$ | Solo mención clasificatoria |

| Símbolo | Significado matemático / físico | Unidades típicas | Dominio / restricciones |
| --- | --- | --- | --- |
| $u(x, y)$ | Variable dependiente (campo incógnita) | depende del modelo | Con derivadas parciales hasta 2.° orden |
| $x, y$ (o $x, t$) | Variables independientes espaciales / temporal | m, s | Región abierta del plano $xy$ (o $[0, L] \times (0, \infty)$) |
| $A, B, C, D, E, F$ | Coeficientes reales constantes de la EDP | consistentes por término | $(A, B, C) \neq (0, 0, 0)$ |
| $\Delta = B^2 - 4AC$ | Discriminante de la parte principal | cuadradas de $A, B, C$ | No depende de $D, E, F$ ni de $G$ |
:::

### Método de separación de variables
Para hallar **soluciones producto particulares** no triviales de una EDP lineal homogénea en $(x, y)$, se propone el *ansatz*:
$$u(x, y) = X(x)\,Y(y) \qquad (X \not\equiv 0,\ Y \not\equiv 0)$$
Sus derivadas parciales son $u_x = X'Y$, $u_y = XY'$, $u_{xx} = X''Y$, $u_{yy} = XY''$ y $u_{xy} = X'Y'$, donde las primas indican derivación ordinaria. Al sustituir y dividir por $X(x)Y(y)$ (o un factor constante por $XY$), se busca agrupar toda dependencia de $x$ en un miembro y toda dependencia de $y$ en el otro. Como dos funciones de variables independientes distintas solo pueden ser idénticas si ambas valen una misma **constante de separación** $\kappa$, la EDP se desacopla en **dos EDO ordinarias**.

> **Límite del método:** la separación de variables **no es universal**. Por ejemplo, la EDP lineal **no homogénea** $u_{xx} - u_y = x$ (Zill Sec. 11.1, p. libro 530) no permite aislar $x$ e $y$ en miembros opuestos al sustituir $u = XY$: $\frac{X''}{X} - \frac{x}{XY} = \frac{Y'}{Y}$ mantiene mezcladas ambas variables.

![Clasificación de EDP lineales de segundo orden y flujo de separación de variables](../assets/u05_fig01_clasificacion_y_separacion_edp.svg){#fig-u5-01}
*Figura 5.1 — (A) Clasificación de EDP lineales de segundo orden con coeficientes constantes según $\Delta = B^2 - 4AC$, destacando la ecuación hiperbólica de onda dentro del alcance de Informática. (B) Secuencia operativa de 4 pasos del método de separación de variables.*

---

### Ejercicio 5.1 — Clasificación de EDP y separación de variables (TP5 Ej. 6 y Ej. 5.a; Final Dic 2024 Ej. 5.b) {#ej-u5-01}

**Enunciado:**
- **(a)** Clasifique cada una de las siguientes EDP lineales de segundo orden como hiperbólica, parabólica o elíptica (indicando los coeficientes $A, B, C$ y el valor de $\Delta = B^2 - 4AC$):
  1. $\dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial x\,\partial y} + \dfrac{\partial^2 u}{\partial y^2} = 0$
  2. $3\dfrac{\partial^2 u}{\partial x^2} + 5\dfrac{\partial^2 u}{\partial x\,\partial y} + \dfrac{\partial^2 u}{\partial y^2} = 0$
  3. $\dfrac{\partial^2 u}{\partial x^2} + 2\dfrac{\partial^2 u}{\partial x\,\partial y} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial u}{\partial x} - 6\dfrac{\partial u}{\partial y} = 0$
- **(b)** Aplique el método de separación de variables para hallar una solución producto de la EDP lineal de primer orden $\dfrac{\partial u}{\partial x} + 3\dfrac{\partial u}{\partial y} = 0$ y verifique el resultado por sustitución directa.

**Datos:** $B$ es el coeficiente de la derivada mixta $\dfrac{\partial^2 u}{\partial x\,\partial y}$; los términos de orden $1$ y $0$ no intervienen en $\Delta$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Inciso (a) — Clasificación por discriminante ([Fórmula](#form-u5-clasificacion-edp)):**

1. **$u_{xx} + u_{xy} + u_{yy} = 0$:**
   Se lee $A = 1$, $B = 1$, $C = 1$.
   $$\Delta = B^2 - 4AC = 1^2 - 4(1)(1) = 1 - 4 = -3 < 0 \implies \textbf{Elíptica.}$$

2. **$3u_{xx} + 5u_{xy} + u_{yy} = 0$:**
   Se lee $A = 3$, $B = 5$, $C = 1$.
   $$\Delta = B^2 - 4AC = 5^2 - 4(3)(1) = 25 - 12 = 13 > 0 \implies \textbf{Hiperbólica.}$$

3. **$u_{xx} + 2u_{xy} + u_{yy} + u_x - 6u_y = 0$:**
   Los términos $u_x$ y $-6u_y$ son de primer orden ($D = 1, E = -6$) y **no** afectan la clasificación. Se lee $A = 1$, $B = 2$, $C = 1$.
   $$\Delta = B^2 - 4AC = 2^2 - 4(1)(1) = 4 - 4 = 0 \implies \textbf{Parabólica.}$$

**Inciso (b) — Separación de variables en $u_x + 3u_y = 0$:**

1. Proponemos $u(x, y) = X(x)\,Y(y)$ con $X(x) \neq 0$ e $Y(y) \neq 0$.
2. Calculamos $u_x = X'Y$ y $u_y = XY'$, y sustituimos en la EDP:
   $$X'Y + 3XY' = 0 \implies X'Y = -3XY'$$
3. Dividimos ambos miembros por $XY$ para separar variables:
   $$\frac{X'(x)}{X(x)} = -3\,\frac{Y'(y)}{Y(y)}$$
4. Como el lado izquierdo depende solo de $x$ y el derecho solo de $y$, ambos deben igualar una constante de separación $\lambda \in \mathbb{R}$:
   $$\frac{X'}{X} = \lambda \implies X' - \lambda X = 0 \implies X(x) = c_1 e^{\lambda x}$$
   $$-3\frac{Y'}{Y} = \lambda \implies Y' + \frac{\lambda}{3}Y = 0 \implies Y(y) = c_2 e^{-\lambda y/3}$$
5. Multiplicamos ambas soluciones y definimos $C = c_1 c_2$:
   $$u(x, y) = X(x)\,Y(y) = C\,e^{\lambda x}\,e^{-\lambda y/3} = C\,e^{\lambda(x - y/3)}$$

**Verificación (Python / SymPy):**
Sustituyendo $u = C e^{\lambda(x - y/3)}$ en la EDP:
- $u_x = \lambda C e^{\lambda(x - y/3)}$
- $u_y = -\frac{\lambda}{3} C e^{\lambda(x - y/3)}$
- $u_x + 3u_y = \lambda C e^{\lambda(x - y/3)} + 3\left(-\frac{\lambda}{3}\right)C e^{\lambda(x - y/3)} = 0$ (residuo simbólico `0` confirmado en SymPy).

**Errores típicos:**
- Tomar $B/2$ en lugar de $B$ al calcular $B^2 - 4AC$, o incluir $D, E, F$ en el discriminante.
- Olvidar el signo negativo al despejar $Y'/Y = -\lambda/3$ desde $-3Y'/Y = \lambda$.
- Confundir la constante de separación de una EDP con una constante de integración de EDO (en realidad, $\lambda$ indexa toda una familia de soluciones producto).

</details>

> 📚 **Fuente:** `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 11.1 (PDF pp. 562–565 / libro pp. 528–531); `TP5 AM IV 2022.pdf` (pp. 1–2); Banco de finales (Dic 2024, Ej. 5.b).
> 📝 **Evaluado en finales:** [Final Dic 2024 — Ej. 5](#final-2024-12-ej5), [Anexo B — Ej. 5](#final-anexo-b-ej5)

---

## 5.2 Ecuación de onda unidimensional y soluciones producto ($-\lambda^2 < 0$ y $\lambda^2 > 0$) {#tema-u5-ecuacion-onda}

**Palabras clave:** ecuación de onda unidimensional, cuerda vibrante, constante de separación, solución producto, modos normales | **Requisitos previos:** [Separación de variables](#tema-u5-clasificacion-separacion-variables), [Homogéneas con coeficientes constantes](#tema-u2-homogeneas-coef-constantes), [Desarrollos de medio intervalo](#tema-u4-simetrias-medio-intervalo)

### Deducción física de la ecuación de onda unidimensional
Consideremos una cuerda flexible de longitud $L$ tensada entre $x = 0$ y $x = L$ que vibra transversalmente en el plano vertical, con desplazamiento $u(x, t)$ medido desde el eje $x$ para $t > 0$. Bajo las **7 hipótesis simplificadoras** de Zill (Sec. 11.2, p. libro 534 / PDF p. 568):
1. La cuerda es perfectamente flexible (no ofrece resistencia a la flexión).
2. Es homogénea: su densidad lineal de masa $\rho$ (masa por unidad de longitud) es constante.
3. Los desplazamientos $u(x, t)$ son pequeños en comparación con $L$.
4. Las pendientes $\lvert u_x(x, t) \rvert$ son pequeñas en todo punto ($\theta_1, \theta_2$ pequeños).
5. La tensión actúa tangencialmente con magnitud constante $T = \lvert \mathbf{T}_1 \rvert = \lvert \mathbf{T}_2 \rvert$.
6. $T$ es mucho mayor que el peso de la cuerda (se desprecia la gravedad).
7. No actúan otras fuerzas externas transversales.

Aislando un elemento diferencial de cuerda entre $x$ y $x + \Delta x$ (ver [Figura 5.2](#fig-u5-02)):
1. **Fuerza vertical neta:** usando la aproximación de ángulos pequeños $\operatorname{sen}\theta \approx \tan\theta = u_x$:
   $$F_y = T\operatorname{sen}\theta_2 - T\operatorname{sen}\theta_1 \approx T\tan\theta_2 - T\tan\theta_1 = T\bigl[u_x(x + \Delta x, t) - u_x(x, t)\bigr]$$
2. **Masa del segmento:** como la pendiente es pequeña, $\Delta s = \sqrt{1 + u_x^2}\,\Delta x \approx \Delta x$, por lo que $\Delta m = \rho\,\Delta s \approx \rho\,\Delta x$.
3. **Segunda Ley de Newton ($F_y = \Delta m \cdot a_y$):** con aceleración transversal $a_y = u_{tt}$:
   $$T\bigl[u_x(x + \Delta x, t) - u_x(x, t)\bigr] = \rho\,\Delta x\,u_{tt}(x, t)$$
4. **Dividir por $T\,\Delta x$ y tomar el límite $\Delta x \to 0$:**
   $$\lim_{\Delta x \to 0} \frac{u_x(x + \Delta x, t) - u_x(x, t)}{\Delta x} = \frac{\rho}{T}\,u_{tt}(x, t) \implies \frac{\partial^2 u}{\partial x^2} = \frac{\rho}{T}\,\frac{\partial^2 u}{\partial t^2}$$
Definiendo $a^2 = \dfrac{T}{\rho} > 0$ (donde $a = \sqrt{T/\rho}$ es la **velocidad de propagación de la onda**), resulta:
$$a^2\,\frac{\partial^2 u}{\partial x^2} = \frac{\partial^2 u}{\partial t^2}, \qquad 0 < x < L,\quad t > 0$$

> **Guion mental (4 pasos para deducir la ecuación de onda en el final):**
> 1. *Hipótesis:* cuerda flexible, homogénea ($\rho$ cte.), desplazamientos/pendientes pequeños, tensión tangencial constante $T$, sin gravedad ni fuerzas externas.
> 2. *Fuerza neta:* $F_y = T(\operatorname{sen}\theta_2 - \operatorname{sen}\theta_1) \approx T[u_x(x+\Delta x, t) - u_x(x, t)]$.
> 3. *Newton:* igualar a $(\rho\,\Delta x)\,u_{tt}$ y dividir por $T\,\Delta x$.
> 4. *Límite $\Delta x \to 0$:* reconocer $u_{xx}$ y definir $a^2 = T/\rho$ $\to$ $a^2 u_{xx} = u_{tt}$.

::: formula {#form-u5-ecuacion-onda}
**Ecuación de onda unidimensional y soluciones producto $u(x, t) = X(x)\,T(t)$**

$$a^2\,\frac{\partial^2 u}{\partial x^2} = \frac{\partial^2 u}{\partial t^2} \qquad \left(a^2 = \frac{T}{\rho} > 0,\ \text{clasificación: \textbf{hiperbólica}},\ \Delta = 4a^2 > 0\right)$$

Al sustituir $u(x, t) = X(x)\,T(t)$ y separar variables se obtiene $\dfrac{X''(x)}{X(x)} = \dfrac{T''(t)}{a^2\,T(t)} = \kappa$, que produce el par de EDO $X'' - \kappa X = 0$ y $T'' - a^2 \kappa T = 0$, con tres casos:

| Constante de separación $\kappa$ | Ecuaciones ordinarias | Solución producto $u(x, t) = X(x)\,T(t)$ |
| --- | --- | --- |
| $\kappa = -\lambda^2 < 0$ ($\lambda > 0$) | $X'' + \lambda^2 X = 0$, $\ T'' + a^2\lambda^2 T = 0$ | $\bigl[c_1\cos(\lambda x) + c_2\operatorname{sen}(\lambda x)\bigr]\bigl[c_3\cos(a\lambda t) + c_4\operatorname{sen}(a\lambda t)\bigr]$ |
| $\kappa = +\lambda^2 > 0$ ($\lambda > 0$) | $X'' - \lambda^2 X = 0$, $\ T'' - a^2\lambda^2 T = 0$ | $\bigl(c_1 e^{\lambda x} + c_2 e^{-\lambda x}\bigr)\bigl(c_3 e^{a\lambda t} + c_4 e^{-a\lambda t}\bigr)$ |
| $\kappa = 0$ | $X'' = 0$, $\ T'' = 0$ | $(c_1 + c_2 x)(c_3 + c_4 t)$ |

| Símbolo | Significado matemático / físico | Unidades típicas | Dominio / restricciones |
| --- | --- | --- | --- |
| $u(x, t)$ | Desplazamiento transversal de la cuerda | m | $0 \le x \le L$, $t \ge 0$ |
| $L$ | Longitud de la cuerda | m | $L > 0$ |
| $T$ | Magnitud de la tensión tangencial | N | $T > 0$ (constante) |
| $\rho$ | Densidad lineal de masa | kg/m | $\rho > 0$ (constante) |
| $a = \sqrt{T/\rho}$ | Velocidad de propagación de la onda | m/s | $a > 0$ |
| $\kappa, \lambda$ | Constante de separación y parámetro real | $\text{m}^{-1}$ ($\lambda$) | $\lambda > 0$ (no confundir $\kappa = -\lambda^2$ con $-\lambda$) |
:::

> **⚠️ Trampa de examen — Convención de signo de la constante de separación:**
> En los finales UCASAL (2021–2023) se pide explícitamente la solución producto para **$-\lambda^2 < 0$** (que entrega senos/cosenos) o para **$+\lambda^2 > 0$** (que entrega exponenciales reales o $\cosh/\operatorname{senh}$). En cambio, Zill (Sec. 11.4, p. libro 540) iguala $\dfrac{X''}{X} = -\lambda$, de modo que allí $\lambda = \alpha^2 > 0$ produce las soluciones oscilatorias. Para evitar cualquier confusión de signos, escribí **siempre** primero la igualdad $\dfrac{X''}{X} = \dfrac{T''}{a^2 T} = \kappa$ y recién después sustituí $\kappa = -\lambda^2$ o $\kappa = +\lambda^2$.

### Conexión con el PVF de cuerda fija (resumen breve)
Si la cuerda está fija en sus extremos ($u(0, t) = 0$, $u(L, t) = 0$) con desplazamiento inicial $u(x, 0) = f(x)$ y velocidad inicial $u_t(x, 0) = g(x)$, solo el caso oscilatorio $\kappa = -\lambda^2 < 0$ genera soluciones no triviales, imponiendo $\lambda_n = \dfrac{n\pi}{L}$ ($n = 1, 2, 3, \dots$). Por superposición:
$$u(x, t) = \sum_{n=1}^{\infty} \left[A_n\cos\!\left(\frac{n\pi a t}{L}\right) + B_n\operatorname{sen}\!\left(\frac{n\pi a t}{L}\right)\right]\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)$$
donde $A_n$ y $B_n\frac{n\pi a}{L}$ son respectivamente los coeficientes $b_n$ de la [serie de senos de medio intervalo](#form-u4-simetrias-medio-intervalo) de $f(x)$ y $g(x)$ en $(0, L)$:
$$A_n = \frac{2}{L}\int_{0}^{L} f(x)\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)dx, \qquad B_n = \frac{2}{n\pi a}\int_{0}^{L} g(x)\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)dx$$

![Elemento diferencial de cuerda vibrante y modos normales de la ecuación de onda unidimensional](../assets/u05_fig02_cuerda_vibrante_onda.svg){#fig-u5-02}
*Figura 5.2 — (A) Elemento diferencial $[x, x+\Delta x]$ de la cuerda tensada con fuerzas tangentes $\mathbf{T}_1, \mathbf{T}_2$ y ángulos pequeños $\theta_1, \theta_2$. (B) Primeros tres modos normales espaciales ($n = 1, 2, 3$) para $L = \pi$ correspondientes al caso $-\lambda^2 < 0$, junto con dos instantes ($at = \pi/6$ y $\pi/2$) de la solución del [Ejercicio 5.2](#ej-u5-02) (TP5 Ej. 11).*

---

### Ejercicio 5.2 — Soluciones producto de la ecuación de onda (Finales 2021–2023) y PVF de cuerda vibrante (TP5 Ej. 11) {#ej-u5-02}

**Enunciado:**
- **(a)** A partir de $a^2 \dfrac{\partial^2 u}{\partial x^2} = \dfrac{\partial^2 u}{\partial t^2}$, determine paso a paso las soluciones producto $u(x, t) = X(x)\,T(t)$ para los dos casos evaluados en finales UCASAL: **(i)** constante de separación $-\lambda^2 < 0$ (Finales 29/06/2021, 22/02/2022 y 01/07/2023) y **(ii)** constante de separación $+\lambda^2 > 0$ (Final 13/12/2022). Justifique brevemente por qué el caso (ii) no produce soluciones no triviales si la cuerda tiene extremos fijos $u(0, t) = u(L, t) = 0$.
- **(b)** Resuelva el PVF de la cuerda vibrante (TP5 Ej. 11): $a^2 u_{xx} = u_{tt}$ para $0 < x < \pi$, $t > 0$, sujeta a $u(0, t) = 0$, $u(\pi, t) = 0$, $u(x, 0) = 0$ y $\left.\dfrac{\partial u}{\partial t}\right\rvert_{t=0} = \operatorname{sen} x$.

**Datos:** $a > 0$, $\lambda > 0$. En (b), $L = \pi$, $f(x) = 0$, $g(x) = \operatorname{sen} x$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Inciso (a) — Separación de variables y casos $-\lambda^2 < 0$ y $+\lambda^2 > 0$:**

Proponemos $u(x, t) = X(x)\,T(t)$ con $X \not\equiv 0$ y $T \not\equiv 0$. Calculamos $u_{xx} = X''(x)\,T(t)$ y $u_{tt} = X(x)\,T''(t)$, y sustituimos en $a^2 u_{xx} = u_{tt}$:
$$a^2 X''(x)\,T(t) = X(x)\,T''(t)$$
Dividiendo ambos miembros por $a^2 X(x)\,T(t)$:
$$\frac{X''(x)}{X(x)} = \frac{T''(t)}{a^2\,T(t)} = \kappa$$
*(donde $\kappa \in \mathbb{R}$ es una constante porque el primer miembro solo depende de $x$ y el segundo solo de $t$).*

**Caso (i): $\kappa = -\lambda^2 < 0$ ($\lambda > 0$)**
1. EDO espacial: $\dfrac{X''}{X} = -\lambda^2 \implies X'' + \lambda^2 X = 0$. Su ecuación característica $r^2 + \lambda^2 = 0$ tiene raíces complejas conjugadas $r = \pm i\lambda$, por lo que (por [§2.2](#tema-u2-homogeneas-coef-constantes)):
   $$X(x) = c_1\cos(\lambda x) + c_2\operatorname{sen}(\lambda x)$$
2. EDO temporal: $\dfrac{T''}{a^2 T} = -\lambda^2 \implies T'' + a^2\lambda^2 T = 0$. Ecuación característica $r^2 + a^2\lambda^2 = 0 \implies r = \pm ia\lambda$:
   $$T(t) = c_3\cos(a\lambda t) + c_4\operatorname{sen}(a\lambda t)$$
3. Solución producto:
   $$u(x, t) = \bigl[c_1\cos(\lambda x) + c_2\operatorname{sen}(\lambda x)\bigr]\bigl[c_3\cos(a\lambda t) + c_4\operatorname{sen}(a\lambda t)\bigr]$$

**Caso (ii): $\kappa = +\lambda^2 > 0$ ($\lambda > 0$)**
1. EDO espacial: $\dfrac{X''}{X} = \lambda^2 \implies X'' - \lambda^2 X = 0$. Ecuación característica $r^2 - \lambda^2 = 0 \implies r = \pm\lambda$:
   $$X(x) = c_1 e^{\lambda x} + c_2 e^{-\lambda x} \qquad \bigl(\text{equiv. } \tilde{c}_1\cosh(\lambda x) + \tilde{c}_2\operatorname{senh}(\lambda x)\bigr)$$
2. EDO temporal: $\dfrac{T''}{a^2 T} = \lambda^2 \implies T'' - a^2\lambda^2 T = 0$. Ecuación característica $r^2 - a^2\lambda^2 = 0 \implies r = \pm a\lambda$:
   $$T(t) = c_3 e^{a\lambda t} + c_4 e^{-a\lambda t} \qquad \bigl(\text{equiv. } \tilde{c}_3\cosh(a\lambda t) + \tilde{c}_4\operatorname{senh}(a\lambda t)\bigr)$$
3. Solución producto:
   $$u(x, t) = \bigl(c_1 e^{\lambda x} + c_2 e^{-\lambda x}\bigr)\bigl(c_3 e^{a\lambda t} + c_4 e^{-a\lambda t}\bigr)$$

**¿Por qué falla $\kappa = +\lambda^2 > 0$ con extremos fijos?**
Al imponer $u(0, t) = X(0)T(t) = 0$ y $u(L, t) = X(L)T(t) = 0$ (con $T \not\equiv 0$), obtenemos $X(0) = 0$ y $X(L) = 0$:
- $X(0) = c_1 + c_2 = 0 \implies c_2 = -c_1$.
- $X(L) = c_1(e^{\lambda L} - e^{-\lambda L}) = 2c_1\operatorname{senh}(\lambda L) = 0$.
Como $\lambda > 0$ y $L > 0$, se cumple $e^{\lambda L} > e^{-\lambda L}$ (es decir, $\operatorname{senh}(\lambda L) > 0$), por lo que necesariamente $c_1 = 0$ y $c_2 = 0 \implies X(x) \equiv 0 \implies u(x, t) \equiv 0$ (solución trivial).

**Inciso (b) — Resolución de TP5 Ej. 11:**

Con $L = \pi$, la solución en serie de la cuerda fija es:
$$u(x, t) = \sum_{n=1}^{\infty}\bigl[A_n\cos(nat) + B_n\operatorname{sen}(nat)\bigr]\operatorname{sen}(nx)$$
1. **Condición inicial de desplazamiento $u(x, 0) = 0$:**
   $$u(x, 0) = \sum_{n=1}^{\infty} A_n\operatorname{sen}(nx) = 0 \implies A_n = 0 \quad \forall n \ge 1$$
2. **Condición inicial de velocidad $u_t(x, 0) = \operatorname{sen} x$:**
   Derivamos respecto de $t$ y evaluamos en $t = 0$:
   $$\left.\frac{\partial u}{\partial t}\right\rvert_{t=0} = \sum_{n=1}^{\infty} (na\,B_n)\operatorname{sen}(nx) = 1\cdot\operatorname{sen}(1\cdot x)$$
   Por ortogonalidad de la base $\{\operatorname{sen}(nx)\}_{n\ge 1}$ en $(0, \pi)$ (no hace falta integrar por partes), igualamos término a término:
   - Para $n = 1$: $1\cdot a\cdot B_1 = 1 \implies B_1 = \dfrac{1}{a}$.
   - Para $n \ge 2$: $na\,B_n = 0 \implies B_n = 0$.
3. **Solución única:**
   $$u(x, t) = \frac{1}{a}\operatorname{sen}(at)\operatorname{sen}(x)$$

**Verificación (Python / SymPy):**
Comprobado simbólicamente con SymPy:
- Caso (i) $-\lambda^2$, caso (ii) $+\lambda^2$ y caso $\kappa = 0$: residuo `a²·u_xx - u_tt = 0` en los tres.
- TP5 Ej. 11: $a^2 u_{xx} - u_{tt} = 0$, $u(0, t) = 0$, $u(\pi, t) = 0$, $u(x, 0) = 0$ y $u_t(x, 0) = \operatorname{sen} x$.

**Errores típicos:**
- Olvidar el factor $a$ en el argumento temporal $\cos(a\lambda t), \operatorname{sen}(a\lambda t)$ (o en $e^{\pm a\lambda t}$).
- Confundir el signo de la constante de separación y escribir senos/cosenos cuando el enunciado pide $\lambda^2 > 0$.
- En TP5 Ej. 11, olvidar dividir por $a$ al despejar $B_1 = 1/a$ tras derivar $\operatorname{sen}(at)$ respecto de $t$.

</details>

> 📚 **Fuente:** `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 11.2 y 11.4 (PDF pp. 566–570, 574–578 / libro pp. 532–536, 540–544); `TP5 AM IV 2022.pdf` (p. 2); Banco de finales (29/06/2021, 22/02/2022, 13/12/2022, 01/07/2023).
> 📝 **Evaluado en finales:** [Final 01/07/2023 — Ej. 6](#final-2023-07a-ej6), [Final 13/12/2022 — Ej. 5](#final-2022-12-ej5), [Final 22/02/2022 — Ej. 5](#final-2022-02-ej5), [Final 29/06/2021 — Ej. 5](#final-2021-06-ej5)

---

## Autoevaluación rápida — Unidad 5

**1. (Clasificación)** ¿De qué tipo es la EDP $2u_{xx} + 4u_{xy} + 2u_{yy} - 5u_x + 3u = 0$?

<details class="solucion">
<summary>Ver respuesta y justificación</summary>

Identificando $A = 2$, $B = 4$ y $C = 2$ (los términos $-5u_x$ y $3u$ no intervienen):
$$\Delta = B^2 - 4AC = 4^2 - 4(2)(2) = 16 - 16 = 0 \implies \textbf{Parabólica.}$$

</details>

**2. (V/F)** En la ecuación de onda $a^2 u_{xx} = u_{tt}$ con extremos fijos $u(0, t) = u(L, t) = 0$, la constante de separación $\kappa = +\lambda^2 > 0$ permite obtener ondas estacionarias periódicas no triviales.

<details class="solucion">
<summary>Ver respuesta y justificación</summary>

**Falso.** Con $\kappa = +\lambda^2 > 0$, la parte espacial es $X(x) = c_1 e^{\lambda x} + c_2 e^{-\lambda x}$, que no puede anularse simultáneamente en $x = 0$ y $x = L$ sin hacer $c_1 = c_2 = 0$. Las ondas estacionarias surgen exclusivamente del caso **$\kappa = -\lambda^2 < 0$** ([Ejercicio 5.2](#ej-u5-02)).

</details>

**3. (Conceptual)** Si se cuadruplica la tensión $T$ de una cuerda manteniendo fija su densidad lineal $\rho$, ¿cómo cambia la velocidad de propagación $a$ y las frecuencias temporales de vibración de los modos normales?

<details class="solucion">
<summary>Ver respuesta y justificación</summary>

Como $a = \sqrt{T/\rho}$, cuadruplicar $T$ **duplica** la velocidad de onda ($a' = \sqrt{4T/\rho} = 2a$) y, en consecuencia, **duplica** la frecuencia angular $\omega_n = \dfrac{n\pi a}{L}$ de todos los modos normales.

</details>
