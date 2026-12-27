# Unidad 2 — Ecuaciones Diferenciales Lineales de Orden Superior y Modelos

> **Perfil de examen (UCASAL — Ingeniería en Informática):** Prioridad **ALTA** (presente en el **93% de los finales**, ~20–30% del puntaje total). Concentra **5 demostraciones obligatorias "Hoja en Blanco"** (superposición hasta $n=4$, Wronskiano para $n=2$, solución general real con raíces complejas vía Euler, duplicidad en coeficientes indeterminados y estructura $y = y_c + y_p$), además de los modelos físicos prioritarios de la carrera: **sistema masa-resorte completo** (libre, amortiguado, forzado y resonancia pura) y **circuito $LRC$ en serie**.

---

## 2.1 Teoría preliminar, Principio de Superposición, Wronskiano y Conjunto Fundamental {#tema-u2-teoria-preliminar-wronskiano}

**Palabras clave:** operador diferencial lineal, principio de superposición, dependencia lineal, independencia lineal, wronskiano, conjunto fundamental de soluciones | **Requisitos previos:** [1.1 Definiciones y clasificación](#tema-u1-definiciones-y-primitiva), [1.2 PVI y Existencia y Unicidad](#tema-u1-pvi-existencia-unicidad)

### Intuición e importancia ingenieril

Mientras las ecuaciones de primer orden modelan procesos de memoria simple (enfriamiento, mezcla, circuito $RC$), los sistemas físicos con **inercia y almacenamiento dual de energía** (masa-resorte, circuito $LRC$) requieren derivadas de segundo orden o superior. Gracias a la **linealidad**, no necesitamos "adivinar" todas las soluciones: basta construir $n$ soluciones básicas independientes (una *base* del espacio de soluciones) y combinarlas linealmente.

### PVI de orden $n$, existencia global y operador diferencial lineal

Sea la EDO lineal de orden $n$ (ver [forma canónica](#form-u1-edo-lineal-n)):
$$a_n(x)\frac{d^n y}{dx^n} + a_{n-1}(x)\frac{d^{n-1} y}{dx^{n-1}} + \cdots + a_1(x)\frac{dy}{dx} + a_0(x)y = g(x)$$
sujeta a $n$ condiciones iniciales en un mismo punto $x_0 \in I$:
$$y(x_0) = y_0,\quad y'(x_0) = y_1,\quad \dots,\quad y^{(n-1)}(x_0) = y_{n-1}$$

- **Teorema de Existencia y Unicidad para EDO lineales de orden $n$:** si $a_n(x), a_{n-1}(x), \dots, a_0(x)$ y $g(x)$ son **continuas** en un intervalo $I$, y además $a_n(x) \neq 0$ para todo $x \in I$, entonces para cualquier $x_0 \in I$ existe una solución $y(x)$ del PVI en **todo** el intervalo $I$, y es **única**. *(Nótese la diferencia con el [Teorema local no lineal](#form-u1-existencia-unicidad): en el caso lineal la solución existe y es única en todo $I$).*
- **Operador diferencial lineal:** denotando $D = \frac{d}{dx}$ y $D^k = \frac{d^k}{dx^k}$, definimos el operador de orden $n$:
  $$L = a_n(x)D^n + a_{n-1}(x)D^{n-1} + \cdots + a_1(x)D + a_0(x)$$
  La EDO homogénea se escribe $L[y] = 0$ y la no homogénea $L[y] = g(x)$. La propiedad fundamental de linealidad es:
  $$L\bigl[\alpha f(x) + \beta g(x)\bigr] = \alpha\,L\bigl[f(x)\bigr] + \beta\,L\bigl[g(x)\bigr] \qquad (\forall\, \alpha, \beta \in \mathbb{R})$$

::: formula {#form-u2-superposicion}
**Principio de Superposición (EDO lineales homogéneas)**

Si $y_1(x), y_2(x), \dots, y_k(x)$ son soluciones de la EDO lineal homogénea $L[y] = 0$ en un intervalo $I$, entonces toda combinación lineal:
$$y(x) = c_1 y_1(x) + c_2 y_2(x) + \cdots + c_k y_k(x) \qquad (c_1, \dots, c_k \in \mathbb{R})$$
también es solución de $L[y] = 0$ en $I$.

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $L$ | Operador diferencial lineal de orden $n$ | $C^n(I) \to C(I)$ | Solo válido si $L[y] = 0$ (**homogénea**) |
| $y_1, \dots, y_k$ | Soluciones individuales de $L[y] = 0$ | $C^n(I)$ | No exige aún que sean LI |
| $c_1, \dots, c_k$ | Constantes reales arbitrarias | $\mathbb{R}$ | Coeficientes constantes de la combinación lineal |

- **Hipótesis / Validez:** Exclusivo para EDO **lineales y homogéneas** ($g(x) \equiv 0$). **Corolarios:** (1) todo múltiplo constante $c\,y_1(x)$ de una solución también es solución; (2) una EDO lineal homogénea siempre posee la solución trivial $y(x) \equiv 0$.
:::

#### Demostración obligatoria #1 ("Hoja en blanco") — Principio de Superposición hasta $n = 4$

**Hipótesis:** Sean $y_1, y_2, y_3, y_4 \in C^4(I)$ cuatro soluciones de la EDO lineal homogénea de orden $4$:
$$a_4(x)y^{(4)} + a_3(x)y''' + a_2(x)y'' + a_1(x)y' + a_0(x)y = 0 \tag{1}$$
en un intervalo $I$, es decir, cada $y_j$ ($j = 1, 2, 3, 4$) verifica:
$$a_4(x)y_j^{(4)} + a_3(x)y_j''' + a_2(x)y_j'' + a_1(x)y_j' + a_0(x)y_j = 0 \qquad \forall x \in I \tag{2}$$

1. **Definimos la combinación lineal** con constantes arbitrarias $c_1, c_2, c_3, c_4 \in \mathbb{R}$:
   $$y(x) = c_1 y_1(x) + c_2 y_2(x) + c_3 y_3(x) + c_4 y_4(x)$$

2. **Calculamos las derivadas sucesivas** aplicando la linealidad de la derivación:
   $$\begin{aligned}
   y' &= c_1 y_1' + c_2 y_2' + c_3 y_3' + c_4 y_4' \\
   y'' &= c_1 y_1'' + c_2 y_2'' + c_3 y_3'' + c_4 y_4'' \\
   y''' &= c_1 y_1''' + c_2 y_2''' + c_3 y_3''' + c_4 y_4''' \\
   y^{(4)} &= c_1 y_1^{(4)} + c_2 y_2^{(4)} + c_3 y_3^{(4)} + c_4 y_4^{(4)}
   \end{aligned}$$

3. **Sustituimos en el primer miembro de (1):**
   $$\begin{aligned}
   L[y] &= a_4(x)\bigl(c_1 y_1^{(4)} + c_2 y_2^{(4)} + c_3 y_3^{(4)} + c_4 y_4^{(4)}\bigr) \\
        &\quad + a_3(x)\bigl(c_1 y_1''' + c_2 y_2''' + c_3 y_3''' + c_4 y_4'''\bigr) \\
        &\quad + a_2(x)\bigl(c_1 y_1'' + c_2 y_2'' + c_3 y_3'' + c_4 y_4''\bigr) \\
        &\quad + a_1(x)\bigl(c_1 y_1' + c_2 y_2' + c_3 y_3' + c_4 y_4'\bigr) \\
        &\quad + a_0(x)\bigl(c_1 y_1 + c_2 y_2 + c_3 y_3 + c_4 y_4\bigr)
   \end{aligned}$$

4. **Reagrupamos términos sacando factor común cada $c_j$:**
   $$\begin{aligned}
   L[y] &= c_1\underbrace{\bigl[a_4 y_1^{(4)} + a_3 y_1''' + a_2 y_1'' + a_1 y_1' + a_0 y_1\bigr]}_{=\,0\text{ por (2)}} \\
        &\quad + c_2\underbrace{\bigl[a_4 y_2^{(4)} + a_3 y_2''' + a_2 y_2'' + a_1 y_2' + a_0 y_2\bigr]}_{=\,0\text{ por (2)}} \\
        &\quad + c_3\underbrace{\bigl[a_4 y_3^{(4)} + a_3 y_3''' + a_2 y_3'' + a_1 y_3' + a_0 y_3\bigr]}_{=\,0\text{ por (2)}} \\
        &\quad + c_4\underbrace{\bigl[a_4 y_4^{(4)} + a_3 y_4''' + a_2 y_4'' + a_1 y_4' + a_0 y_4\bigr]}_{=\,0\text{ por (2)}} \\
        &= c_1\cdot 0 + c_2\cdot 0 + c_3\cdot 0 + c_4\cdot 0 = 0
   \end{aligned}$$
   Por lo tanto, $y = c_1 y_1 + c_2 y_2 + c_3 y_3 + c_4 y_4$ es solución de la EDO homogénea en $I$. *(De forma compacta, $L\!\left[\sum_{j=1}^k c_j y_j\right] = \sum_{j=1}^k c_j L[y_j] = 0$ para todo $k$ y orden $n$.)* $\qquad \blacksquare$

> **Guion mental (4 pasos para reconstruir en hoja en blanco):**
> 1. Escribir la EDO homogénea de orden $4$ e indicar que $y_1, y_2, y_3, y_4$ la satisfacen.
> 2. Formar $y = c_1 y_1 + c_2 y_2 + c_3 y_3 + c_4 y_4$ y derivar $4$ veces por linealidad.
> 3. Sustituir en la EDO y reagrupar factorizando cada $c_j$.
> 4. Reemplazar cada corchete por $0$ y concluir $c_1\cdot 0 + \dots + c_4\cdot 0 = 0$.

### Dependencia/independencia lineal, Wronskiano y Conjunto Fundamental

Un conjunto de funciones $\{f_1, f_2, \dots, f_n\}$ es **linealmente dependiente (LD)** en un intervalo $I$ si existen constantes $c_1, \dots, c_n$, **no todas cero**, tales que $c_1 f_1(x) + \dots + c_n f_n(x) = 0$ para todo $x \in I$. En caso contrario (si la única solución es $c_1 = \dots = c_n = 0$), el conjunto es **linealmente independiente (LI)** en $I$. Para dos funciones, son LD si y solo si una es múltiplo constante de la otra en $I$.

::: formula {#form-u2-wronskiano}
**Determinante Wronskiano y criterio de independencia lineal**

$$W(f_1, f_2, \dots, f_n)(x) = \begin{vmatrix} f_1 & f_2 & \cdots & f_n \\ f_1' & f_2' & \cdots & f_n' \\ \vdots & \vdots & \ddots & \vdots \\ f_1^{(n-1)} & f_2^{(n-1)} & \cdots & f_n^{(n-1)} \end{vmatrix}$$

Si $y_1, \dots, y_n$ son $n$ **soluciones** de una EDO lineal homogénea de orden $n$ en $I$ (con $a_n(x) \neq 0$ y coeficientes continuos):
$$\{y_1, \dots, y_n\} \text{ es LI en } I \;\Longleftrightarrow\; W(y_1, \dots, y_n)(x) \neq 0 \quad \forall x \in I$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $W(f_1,\dots,f_n)$ | Determinante de orden $n \times n$ de funciones y derivadas | Función escalar en $I$ | Requiere $f_j \in C^{n-1}(I)$ |
| $\{y_1, \dots, y_n\}$ | **Conjunto fundamental de soluciones** (si es LI) | $n$ soluciones en $I$ | Cantidad exacta igual al orden $n$ |
| $y_c(x)$ | Solución general homogénea (complementaria) | $\sum_{j=1}^n c_j y_j(x)$ | Contiene $n$ constantes arbitrarias |

- **Hipótesis / Validez:** El bicondicional ($\Leftrightarrow$) vale **exclusivamente** cuando las $n$ funciones son soluciones de una **misma** EDO lineal homogénea de orden $n$ con coeficientes continuos y $a_n(x) \neq 0$ en $I$.
:::

#### Demostración obligatoria #2 ("Hoja en blanco") — Propiedad fundamental del Wronskiano para $n = 2$

**Hipótesis:** Sean $y_1, y_2$ dos soluciones de $a_2(x)y'' + a_1(x)y' + a_0(x)y = 0$ en un intervalo $I$, con $a_2, a_1, a_0$ continuas y $a_2(x) \neq 0$ en todo $I$.

**Parte A — Si $\{y_1, y_2\}$ es LD en $I$, entonces $W(y_1, y_2)(x) \equiv 0$ (contrarrecíproco: si existe $x_0 \in I$ con $W(x_0) \neq 0$, entonces son LI):**
1. Si $\{y_1, y_2\}$ es LD en $I$, existen constantes $c_1, c_2$ no ambas nulas tales que:
   $$c_1 y_1(x) + c_2 y_2(x) = 0 \qquad \forall x \in I$$
2. Derivando ambos miembros respecto de $x$ en $I$:
   $$c_1 y_1'(x) + c_2 y_2'(x) = 0 \qquad \forall x \in I$$
3. Para cada $x \in I$, esto forma un sistema lineal homogéneo $2\times 2$ en las incógnitas $(c_1, c_2)$:
   $$\begin{pmatrix} y_1(x) & y_2(x) \\ y_1'(x) & y_2'(x) \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$$
4. Como admite una solución no trivial $(c_1, c_2) \neq (0, 0)$, el determinante de su matriz de coeficientes debe ser nulo para todo $x \in I$:
   $$W(y_1, y_2)(x) = \begin{vmatrix} y_1(x) & y_2(x) \\ y_1'(x) & y_2'(x) \end{vmatrix} = 0 \qquad \forall x \in I$$

**Parte B — Si $\{y_1, y_2\}$ es LI en $I$, entonces $W(y_1, y_2)(x) \neq 0$ para todo $x \in I$:**
1. Razonemos por el absurdo: supongamos que **existe** algún $x_0 \in I$ tal que $W(y_1, y_2)(x_0) = 0$.
2. Entonces el sistema algebraico homogéneo en las incógnitas $(c_1, c_2)$:
   $$\begin{cases} c_1 y_1(x_0) + c_2 y_2(x_0) = 0 \\ c_1 y_1'(x_0) + c_2 y_2'(x_0) = 0 \end{cases}$$
   tiene determinante nulo, por lo que posee una solución **no trivial** $(c_1^*, c_2^*) \neq (0, 0)$.
3. Definimos la función $Y(x) = c_1^* y_1(x) + c_2^* y_2(x)$. Por el [Principio de Superposición](#form-u2-superposicion), $Y(x)$ es solución de la EDO homogénea y satisface las condiciones iniciales nulas $Y(x_0) = 0$ y $Y'(x_0) = 0$.
4. La función idénticamente nula $y(x) \equiv 0$ también satisface la misma EDO y las mismas condiciones iniciales en $x_0$. Por el **Teorema de Existencia y Unicidad** lineal, la solución del PVI es única en todo $I$, luego $Y(x) \equiv 0$, es decir:
   $$c_1^* y_1(x) + c_2^* y_2(x) = 0 \qquad \forall x \in I$$
   con $(c_1^*, c_2^*) \neq (0, 0)$. Esto contradice la hipótesis de que $\{y_1, y_2\}$ es LI. Por tanto, $W(y_1, y_2)(x) \neq 0$ para todo $x \in I$. $\qquad \blacksquare$

**Corolario — Solución general de la homogénea para $n = 2$ (Zill, Teor. 3.5):**
Si $\{y_1, y_2\}$ es un conjunto fundamental ($W \neq 0$ en $I$) y $Y(x)$ es *cualquier* solución, fijando $x_0 \in I$ con $Y(x_0) = k_1$, $Y'(x_0) = k_2$, el sistema $C_1 y_1(x_0) + C_2 y_2(x_0) = k_1$, $C_1 y_1'(x_0) + C_2 y_2'(x_0) = k_2$ tiene solución única $(C_1, C_2)$ porque su determinante es $W(x_0) \neq 0$. Por unicidad del PVI, $Y(x) \equiv C_1 y_1(x) + C_2 y_2(x)$ en todo $I$.

> **Guion mental (5 pasos para reconstruir en hoja en blanco):**
> 1. ($\Rightarrow$) Suponer LD ($c_1 y_1 + c_2 y_2 = 0$), derivar una vez y armar el sistema $2\times 2$.
> 2. Como $(c_1, c_2) \neq (0, 0)$, el determinante $W(x)$ debe valer $0$ en todo $I$.
> 3. ($\Leftarrow$) Por absurdo, suponer $W(x_0) = 0$ $\implies$ existe $(c_1^*, c_2^*) \neq (0, 0)$ tal que $Y = c_1^* y_1 + c_2^* y_2$ cumple $Y(x_0)=0, Y'(x_0)=0$.
> 4. Por superposición y **unicidad del PVI**, comparar con la solución trivial $y \equiv 0 \implies Y(x) \equiv 0$ en todo $I$.
> 5. Contradicción con LI $\implies W(x) \neq 0$ en todo $I$.

> ⚠️ **Trampa de examen (Soluciones vs. funciones arbitrarias):**
> Para dos *soluciones* de una misma EDO lineal homogénea de orden $2$, $W$ o es **idénticamente cero** en $I$ o **nunca se anula** en $I$. En cambio, para funciones *arbitrarias* que no provienen de una misma EDO lineal, puede ocurrir $W \equiv 0$ siendo LI (por ejemplo, $f_1(x) = x^2$ y $f_2(x) = x|x|$ en $\mathbb{R}$): en ese caso solo vale la implicación $W(x_0) \neq 0 \implies$ LI.

![Estructura del espacio de soluciones de una EDO lineal de orden n](../assets/u02_fig01_estructura_espacio_soluciones.svg){#fig-u2-01}
*Figura 2.1 — Arquitectura global de la resolución de una EDO lineal de orden $n$: la rama izquierda construye la solución complementaria $y_c$ mediante un conjunto fundamental validado por el Wronskiano; la rama derecha halla una solución particular $y_p$; ambas convergen en $y = y_c + y_p$.*

### Ejercicio 2.1 — Verificación de conjunto fundamental de soluciones mediante el Wronskiano (Apunte de cátedra) {#ej-u2-01}

**Enunciado:** Compruebe que $y_1 = e^{2x}$, $y_2 = xe^{2x}$ y $y_3 = e^{-x}$ constituyen un conjunto fundamental de soluciones de la ecuación diferencial:
$$y''' - 3y'' + 4y = 0$$
en el intervalo $I = (-\infty, +\infty)$, y escriba la solución general.

**Datos:** EDO lineal homogénea de orden $n = 3$, coeficientes constantes ($a_3 = 1 \neq 0$). Debemos verificar: (1) que las tres funciones satisfacen la EDO, y (2) que $W(y_1, y_2, y_3)(x) \neq 0$ para todo $x \in \mathbb{R}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Verificación de que cada función es solución:**
   - Para $y_1 = e^{2x}$: $y_1' = 2e^{2x}$, $y_1'' = 4e^{2x}$, $y_1''' = 8e^{2x}$.
     $$y_1''' - 3y_1'' + 4y_1 = (8 - 3\cdot 4 + 4)e^{2x} = (8 - 12 + 4)e^{2x} = 0 \quad \checkmark$$
   - Para $y_2 = xe^{2x}$:
     $$y_2' = (1 + 2x)e^{2x}, \quad y_2'' = (4 + 4x)e^{2x}, \quad y_2''' = (12 + 8x)e^{2x}$$
     $$y_2''' - 3y_2'' + 4y_2 = \bigl[(12 + 8x) - 3(4 + 4x) + 4x\bigr]e^{2x} = \bigl[(12 - 12) + (8 - 12 + 4)x\bigr]e^{2x} = 0 \quad \checkmark$$
   - Para $y_3 = e^{-x}$: $y_3' = -e^{-x}$, $y_3'' = e^{-x}$, $y_3''' = -e^{-x}$.
     $$y_3''' - 3y_3'' + 4y_3 = (-1 - 3\cdot 1 + 4)e^{-x} = 0 \quad \checkmark$$

2. **Cálculo explícito del Wronskiano $3 \times 3$:**
   $$W(y_1, y_2, y_3) = \begin{vmatrix} e^{2x} & xe^{2x} & e^{-x} \\ 2e^{2x} & (1 + 2x)e^{2x} & -e^{-x} \\ 4e^{2x} & (4 + 4x)e^{2x} & e^{-x} \end{vmatrix}$$
   Extraemos factor común de cada columna ($e^{2x}$ de la columna 1, $e^{2x}$ de la columna 2 y $e^{-x}$ de la columna 3), obteniendo $e^{2x}\cdot e^{2x}\cdot e^{-x} = e^{3x}$:
   $$W = e^{3x}\begin{vmatrix} 1 & x & 1 \\ 2 & 1 + 2x & -1 \\ 4 & 4 + 4x & 1 \end{vmatrix}$$
   Desarrollamos por cofactores a lo largo de la primera columna:
   $$\begin{aligned}
   W &= e^{3x}\!\left[1\cdot\begin{vmatrix} 1+2x & -1 \\ 4+4x & 1 \end{vmatrix} - 2\cdot\begin{vmatrix} x & 1 \\ 4+4x & 1 \end{vmatrix} + 4\cdot\begin{vmatrix} x & 1 \\ 1+2x & -1 \end{vmatrix}\right] \\
     &= e^{3x}\bigl[(1 + 2x + 4 + 4x) - 2(x - 4 - 4x) + 4(-x - 1 - 2x)\bigr] \\
     &= e^{3x}\bigl[(6x + 5) - 2(-3x - 4) + 4(-3x - 1)\bigr] \\
     &= e^{3x}\bigl[6x + 5 + 6x + 8 - 12x - 4\bigr] \\
     &= 9\,e^{3x}
   \end{aligned}$$

3. **Conclusión y solución general:**
   Como $e^{3x} > 0$ para todo $x \in \mathbb{R}$, resulta $W(x) = 9e^{3x} \neq 0$ en todo $(-\infty, +\infty)$. Luego $\{e^{2x}, xe^{2x}, e^{-x}\}$ es un conjunto fundamental de soluciones y la solución general es:
   $$y(x) = C_1 e^{2x} + C_2 x e^{2x} + C_3 e^{-x}, \qquad C_1, C_2, C_3 \in \mathbb{R}$$

**Verificación (Python / SymPy):**
SymPy confirmó `wronskian([exp(2*x), x*exp(2*x), exp(-x)], x) = 9*exp(3*x)` y los tres residuos de la EDO iguales a `0`.

**Errores típicos:**
- Omitir la verificación de que las funciones son efectivamente soluciones antes de aplicar el criterio del Wronskiano.
- Equivocar los signos del desarrollo por cofactores ($+, -, +$) o perder el término $1 + 2x$ al derivar $xe^{2x}$.

</details>

> 📚 **Fuente:** `1 Ec.difsuperior (2).pdf` (pp. 1–21); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 3.1.1–3.1.2 (PDF pp. 139–145 / libro pp. 105–111); `TP3-CA-22.pdf` (pp. 1–2)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 2](#final-2026-12-ej2), [Final Dic 2025 — Ej. 2](#final-2025-12-ej2), [Final Feb 2025 (1.°) — Ej. 1](#final-2025-02a-ej1), [Final 25/07/2023 — Ej. 2](#final-2023-07b-ej2), [Final 29/06/2021 — Ej. 1](#final-2021-06-ej1)

---

## 2.2 EDO lineales homogéneas con coeficientes constantes {#tema-u2-homogeneas-coef-constantes}

**Palabras clave:** ecuación característica, polinomio auxiliar, raíces reales distintas, raíces repetidas, raíces complejas conjugadas, fórmula de Euler, multiplicidad | **Requisitos previos:** [2.1 Teoría preliminar y Wronskiano](#tema-u2-teoria-preliminar-wronskiano)

### Sustitución exponencial y ecuación característica

Consideremos la EDO lineal homogénea de segundo orden con coeficientes constantes reales $a, b, c$ ($a \neq 0$):
$$a\,y'' + b\,y' + c\,y = 0$$
Proponiendo la solución exponencial $y(x) = e^{mx}$, sus derivadas son $y' = m e^{mx}$ y $y'' = m^2 e^{mx}$. Sustituyendo:
$$a m^2 e^{mx} + b m e^{mx} + c e^{mx} = (a m^2 + b m + c)\,e^{mx} = 0$$
Como $e^{mx} \neq 0$ para todo $x \in \mathbb{R}$ y todo $m \in \mathbb{C}$, $y = e^{mx}$ es solución si y solo si $m$ es raíz de la **ecuación auxiliar (o característica)**:
$$P(m) = a m^2 + b m + c = 0 \implies m_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$
La naturaleza de las raíces depende del discriminante $\Delta = b^2 - 4ac$.

::: formula {#form-u2-homogenea-constantes}
**Soluciones de la EDO lineal homogénea con coeficientes constantes**

Para $ay'' + by' + cy = 0$ (o en forma mónica $y'' + py' + qy = 0$) con ecuación auxiliar $P(m) = 0$:

| Caso | Discriminante / Raíces | Conjunto fundamental | Solución general real $y_c(x)$ |
| --- | --- | --- | --- |
| **I. Reales distintas** | $\Delta > 0$: $m_1 \neq m_2 \in \mathbb{R}$ | $\{e^{m_1 x},\; e^{m_2 x}\}$ | $c_1 e^{m_1 x} + c_2 e^{m_2 x}$ |
| **II. Reales iguales** | $\Delta = 0$: $m_1 = m_2 = -\frac{b}{2a}$ | $\{e^{m_1 x},\; x e^{m_1 x}\}$ | $(c_1 + c_2 x)\,e^{m_1 x}$ |
| **III. Complejas conjugadas** | $\Delta < 0$: $m_{1,2} = \alpha \pm i\beta$ ($\beta > 0$) | $\{e^{\alpha x}\cos\beta x,\; e^{\alpha x}\operatorname{sen}\beta x\}$ | $e^{\alpha x}\bigl(c_1\cos\beta x + c_2\operatorname{sen}\beta x\bigr)$ |

**Extensión a orden $n$ con multiplicidad $k$:**
- Raíz real $m$ de multiplicidad $k$: aporta $\{e^{mx},\; xe^{mx},\; \dots,\; x^{k-1}e^{mx}\}$.
- Par complejo conjugado $\alpha \pm i\beta$ de multiplicidad $k$: aporta $\{x^j e^{\alpha x}\cos\beta x,\; x^j e^{\alpha x}\operatorname{sen}\beta x\}_{j=0}^{k-1}$.

- **Hipótesis / Validez:** Coeficientes $a_k \in \mathbb{R}$ constantes y $a_n \neq 0$. El intervalo de validez es todo $(-\infty, +\infty)$.
:::

#### Demostración obligatoria #3 ("Hoja en blanco") — Solución general real de $y'' + ay' + by = 0$

Usando la forma mónica pedida en finales UCASAL $L[y] = y'' + ay' + by = 0$, su polinomio característico es $P(m) = m^2 + am + b = 0$, con raíces $m_{1,2} = \frac{-a \pm \sqrt{\Delta}}{2}$ donde $\Delta = a^2 - 4b$.

**Caso I — Dos raíces reales distintas ($\Delta > 0$, $m_1 \neq m_2$):**
1. Como $P(m_1) = 0$ y $P(m_2) = 0$, tanto $y_1 = e^{m_1 x}$ como $y_2 = e^{m_2 x}$ son soluciones en $\mathbb{R}$.
2. Verificamos su independencia lineal calculando el Wronskiano:
   $$W(e^{m_1 x}, e^{m_2 x}) = \begin{vmatrix} e^{m_1 x} & e^{m_2 x} \\ m_1 e^{m_1 x} & m_2 e^{m_2 x} \end{vmatrix} = (m_2 - m_1)\,e^{(m_1 + m_2)x}$$
   Como $m_2 \neq m_1$ y la exponencial nunca se anula, $W \neq 0$ para todo $x \in \mathbb{R}$.
3. Por el teorema de solución general ([Fórmula](#form-u2-wronskiano)), resulta:
   $$y(x) = c_1 e^{m_1 x} + c_2 e^{m_2 x}$$

**Caso II — Dos raíces reales iguales ($\Delta = 0$, $m_1 = m_2 = -a/2$):**
1. Una primera solución es $y_1 = e^{m_1 x}$. Como $m_1$ es raíz doble, $P(m) = (m - m_1)^2$, por lo que se cumplen simultáneamente $P(m_1) = 0$ y $P'(m_1) = 2(m_1 - m_1) = 0$.
2. Partimos de la identidad $L[e^{mx}] = P(m)\,e^{mx}$ y derivamos parcialmente respecto del parámetro $m$ (intercambiando $\frac{\partial}{\partial m}$ y $L$, ya que $x$ y $m$ son independientes):
   $$L\!\left[\frac{\partial}{\partial m}(e^{mx})\right] = \frac{\partial}{\partial m}\bigl[P(m)\,e^{mx}\bigr] \implies L[x\,e^{mx}] = \bigl[P'(m) + x\,P(m)\bigr]e^{mx}$$
3. Evaluando en $m = m_1$:
   $$L[x\,e^{m_1 x}] = \bigl[\underbrace{P'(m_1)}_{=\,0} + x\underbrace{P(m_1)}_{=\,0}\bigr]e^{m_1 x} = 0$$
   Luego $y_2 = x\,e^{m_1 x}$ también es solución.
4. Verificamos independencia lineal con el Wronskiano:
   $$W(e^{m_1 x}, x e^{m_1 x}) = \begin{vmatrix} e^{m_1 x} & x e^{m_1 x} \\ m_1 e^{m_1 x} & (1 + m_1 x)e^{m_1 x} \end{vmatrix} = e^{2m_1 x}\bigl[(1 + m_1 x) - m_1 x\bigr] = e^{2m_1 x} \neq 0 \quad \forall x \in \mathbb{R}$$
5. Concluimos la solución general: $y(x) = c_1 e^{m_1 x} + c_2 x e^{m_1 x} = (c_1 + c_2 x)e^{m_1 x}$.

**Caso III — Dos raíces complejas conjugadas ($\Delta < 0$, $m_{1,2} = \alpha \pm i\beta$ con $\beta = \frac{\sqrt{4b - a^2}}{2} > 0$):**
1. Formalmente obtenemos dos soluciones complejas: $e^{(\alpha + i\beta)x}$ y $e^{(\alpha - i\beta)x}$, cuya combinación es:
   $$y(x) = C_1 e^{(\alpha + i\beta)x} + C_2 e^{(\alpha - i\beta)x} = e^{\alpha x}\bigl(C_1 e^{i\beta x} + C_2 e^{-i\beta x}\bigr)$$
2. Aplicamos la **fórmula de Euler** ($e^{i\theta} = \cos\theta + i\operatorname{sen}\theta$):
   $$e^{i\beta x} = \cos(\beta x) + i\operatorname{sen}(\beta x), \qquad e^{-i\beta x} = \cos(\beta x) - i\operatorname{sen}(\beta x)$$
3. Como la EDO es lineal y homogénea, por el [Principio de Superposición](#form-u2-superposicion) **cualquier** elección de constantes $C_1, C_2 \in \mathbb{C}$ produce una solución. Hacemos dos elecciones estratégicas para obtener **funciones reales**:
   - **Elección 1 ($C_1 = \frac{1}{2},\ C_2 = \frac{1}{2}$):**
     $$y_1(x) = e^{\alpha x}\cdot\frac{e^{i\beta x} + e^{-i\beta x}}{2} = e^{\alpha x}\cdot\frac{2\cos(\beta x)}{2} = e^{\alpha x}\cos(\beta x)$$
   - **Elección 2 ($C_1 = \frac{1}{2i},\ C_2 = -\frac{1}{2i}$):**
     $$y_2(x) = e^{\alpha x}\cdot\frac{e^{i\beta x} - e^{-i\beta x}}{2i} = e^{\alpha x}\cdot\frac{2i\operatorname{sen}(\beta x)}{2i} = e^{\alpha x}\operatorname{sen}(\beta x)$$
4. Verificamos que $\{y_1, y_2\}$ es un conjunto fundamental real calculando su Wronskiano:
   $$\begin{aligned}
   W(y_1, y_2) &= \begin{vmatrix} e^{\alpha x}\cos\beta x & e^{\alpha x}\operatorname{sen}\beta x \\ e^{\alpha x}(\alpha\cos\beta x - \beta\operatorname{sen}\beta x) & e^{\alpha x}(\alpha\operatorname{sen}\beta x + \beta\cos\beta x) \end{vmatrix} \\
               &= e^{2\alpha x}\bigl[\alpha\cos\beta x\operatorname{sen}\beta x + \beta\cos^2\beta x - \alpha\operatorname{sen}\beta x\cos\beta x + \beta\operatorname{sen}^2\beta x\bigr] \\
               &= \beta\,e^{2\alpha x}\underbrace{(\cos^2\beta x + \operatorname{sen}^2\beta x)}_{=\,1} = \beta\,e^{2\alpha x} \neq 0 \qquad (\text{pues } \beta > 0)
   \end{aligned}$$
5. Por lo tanto, la **solución general real** es:
   $$y(x) = e^{\alpha x}\bigl(c_1\cos\beta x + c_2\operatorname{sen}\beta x\bigr), \qquad c_1, c_2 \in \mathbb{R} \qquad \blacksquare$$

> **Guion mental (5 pasos para reconstruir en hoja en blanco):**
> 1. Proponer $y = e^{mx} \implies P(m) = m^2 + am + b = 0$ (porque $e^{mx} \neq 0$).
> 2. Caso I ($\Delta > 0$): $e^{m_1 x}, e^{m_2 x}$ y $W = (m_2 - m_1)e^{(m_1+m_2)x} \neq 0$.
> 3. Caso II ($\Delta = 0$): derivar $L[e^{mx}] = P(m)e^{mx}$ respecto de $m$ usando $P(m_1)=P'(m_1)=0 \implies y_2 = xe^{m_1 x}$ y $W = e^{2m_1 x} \neq 0$.
> 4. Caso III ($\Delta < 0$): escribir $e^{\alpha x}(C_1 e^{i\beta x} + C_2 e^{-i\beta x})$, aplicar Euler y elegir $(C_1, C_2) = (\frac{1}{2}, \frac{1}{2})$ y $(\frac{1}{2i}, -\frac{1}{2i})$ para aislar $e^{\alpha x}\cos\beta x$ y $e^{\alpha x}\operatorname{sen}\beta x$.
> 5. Probar $W = \beta e^{2\alpha x} \neq 0$ ($\beta > 0$) y armar la combinación lineal real.

![Respuestas fundamentales según el discriminante de la ecuación característica](../assets/u02_fig02_raices_plano_complejo.svg){#fig-u2-02}
*Figura 2.2 — Comparación visual de las funciones fundamentales de $y'' + ay' + by = 0$ según el signo del discriminante: (a) decaimiento puramente exponencial ($\Delta > 0$); (b) aparición del factor secular $xe^{m_1 x}$ con máximo en $x = 1$ ($\Delta = 0$); (c) oscilaciones reales moduladas por la envolvente exponencial $\pm e^{\alpha x}$ ($\Delta < 0$).*

### Ejercicio 2.2 — Solución general por multiplicidades (Final 22/02/2022) y PVI con raíces complejas (TP3) {#ej-u2-02}

**Enunciado:**
- **Parte A (Final 22/02/2022, Ej. 1.a):** Suponga que $m_1 = 3$, $m_2 = -5$ y $m_3 = 1$ son raíces de multiplicidad uno, dos y tres, respectivamente, de una ecuación auxiliar. Escriba la solución general de la EDO lineal homogénea con coeficientes constantes correspondiente.
- **Parte B (TP3, Ej. 6.e modificado con CI):** Resuelva el PVI $y'' - 4y' + 5y = 0$, sujeto a $y(0) = 1$ e $y'(0) = 4$.

**Datos:**
- Parte A: suma de multiplicidades $n = 1 + 2 + 3 = 6$ (deben aparecer exactamente $6$ constantes arbitrarias).
- Parte B: EDO homogénea de orden $2$ con $a = 1, b = -4, c = 5$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Parte A — Construcción directa desde multiplicidades:**
Aplicando la [Fórmula](#form-u2-homogenea-constantes) a cada raíz:
- $m_1 = 3$ (multiplicidad $1$): aporta $c_1 e^{3x}$.
- $m_2 = -5$ (multiplicidad $2$): aporta $c_2 e^{-5x} + c_3 x e^{-5x}$.
- $m_3 = 1$ (multiplicidad $3$): aporta $c_4 e^{x} + c_5 x e^{x} + c_6 x^2 e^{x}$.

Por el Principio de Superposición, la solución general de la EDO de **6.° orden** es:
$$y(x) = c_1 e^{3x} + (c_2 + c_3 x)e^{-5x} + (c_4 + c_5 x + c_6 x^2)e^{x}$$
*(Chequeo: $6$ funciones LI y $6$ constantes reales arbitrarias).*

**Parte B — PVI con raíces complejas ($y'' - 4y' + 5y = 0,\ y(0)=1,\ y'(0)=4$):**
1. **Ecuación auxiliar:**
   $$m^2 - 4m + 5 = 0 \implies m_{1,2} = \frac{4 \pm \sqrt{(-4)^2 - 4(1)(5)}}{2} = \frac{4 \pm \sqrt{-4}}{2} = \frac{4 \pm 2i}{2} = 2 \pm i$$
   Identificamos $\alpha = 2$ y $\beta = 1$.

2. **Solución general real:**
   $$y(x) = e^{2x}(c_1\cos x + c_2\operatorname{sen} x)$$

3. **Cálculo de $y'(x)$ (regla del producto):**
   $$y'(x) = 2e^{2x}(c_1\cos x + c_2\operatorname{sen} x) + e^{2x}(-c_1\operatorname{sen} x + c_2\cos x)$$

4. **Imposición de las condiciones iniciales en $x = 0$:**
   - De $y(0) = 1$: $e^0(c_1\cdot 1 + c_2\cdot 0) = 1 \implies c_1 = 1$.
   - De $y'(0) = 4$: $2(1)(c_1) + (1)(c_2) = 4 \implies 2(1) + c_2 = 4 \implies c_2 = 2$.

5. **Solución particular:**
   $$y(x) = e^{2x}(\cos x + 2\operatorname{sen} x)$$

**Verificación (Python / SymPy):**
SymPy (`dsolve`) devolvió exactamente `y(x) = (2*sin(x) + cos(x))*exp(2*x)`.

**Errores típicos:**
- Usar $e^{2x}(c_1\cos x + i c_2\operatorname{sen} x)$ (dejar la unidad imaginaria $i$ en una solución real).
- En raíces de multiplicidad $k$, escribir hasta $x^k$ en lugar de $x^{k-1}$ (quedando con más constantes que el orden de la EDO).

</details>

> 📚 **Fuente:** `2 Ecuacdifsup1 (1).pdf` (pp. 1–23); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 3.3 (PDF pp. 153–159 / libro pp. 119–125); `TP3-CA-22.pdf` (pp. 2–3)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 2](#final-2026-12-ej2), [Final Feb 2026 — Ej. 2](#final-2026-02-ej2), [Final Dic 2025 — Ej. 2](#final-2025-12-ej2), [Final Feb 2025 (2.°) — Ej. 2](#final-2025-02b-ej2), [Final 27/02/2024 — Ej. 2](#final-2024-02b-ej2), [Final 25/07/2023 — Ej. 2](#final-2023-07b-ej2), [Final 22/02/2022 — Ej. 1](#final-2022-02-ej1), [Anexo A — Ej. 2](#final-anexo-a-ej2)

---

## 2.3 EDO lineales no homogéneas y Método de Coeficientes Indeterminados {#tema-u2-no-homogeneas-coef-indeterminados}

**Palabras clave:** solución complementaria, solución particular, coeficientes indeterminados, regla de duplicidad, principio de superposición no homogéneo | **Requisitos previos:** [2.1 Teoría preliminar y Wronskiano](#tema-u2-teoria-preliminar-wronskiano), [2.2 Homogéneas con coeficientes constantes](#tema-u2-homogeneas-coef-constantes)

### Estructura de la solución general $y = y_c + y_p$

::: formula {#form-u2-no-homogenea-estructura}
**Teorema de estructura de las EDO lineales no homogéneas**

Sea $y_p(x)$ **cualquier** solución particular (sin parámetros) de $L[y] = g(x)$ en $I$, y sea $y_c(x) = c_1 y_1(x) + \dots + c_n y_n(x)$ la solución general de la homogénea asociada $L[y] = 0$ en $I$. Entonces la **solución general** de $L[y] = g(x)$ en $I$ es:
$$y(x) = y_c(x) + y_p(x) = c_1 y_1(x) + \cdots + c_n y_n(x) + y_p(x)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $y_c(x)$ | Solución **complementaria** (de $L[y] = 0$) | $C^n(I)$ | Contiene las $n$ constantes arbitrarias |
| $y_p(x)$ | Solución **particular** (de $L[y] = g(x)$) | $C^n(I)$ | **Sin** constantes arbitrarias |
| $g(x)$ | Término no homogéneo (entrada / excitación) | $C(I)$ | No idénticamente nulo |

- **Hipótesis / Validez:** Coeficientes continuos en $I$ y $a_n(x) \neq 0$ en $I$. Si $g(x) = g_1(x) + \dots + g_k(x)$, por el **principio de superposición no homogéneo** se halla $y_{pi}$ para cada $g_i$ y se suma: $y_p = y_{p1} + \dots + y_{pk}$.
:::

#### Demostración obligatoria #5 ("Hoja en blanco") — Estructura $y = y_c + y_p$

**Hipótesis:** Sea $L$ un operador diferencial lineal de orden $n$ en un intervalo $I$, $L[y_p] = g(x)$ y $\{y_1, \dots, y_n\}$ un conjunto fundamental de soluciones de $L[y] = 0$ en $I$.

1. **Toda función de la forma $y = y_c + y_p$ es solución:**
   Aplicamos $L$ y usamos su linealidad:
   $$L[y_c + y_p] = L[y_c] + L[y_p] = 0 + g(x) = g(x) \quad \checkmark$$
2. **Toda solución $Y(x)$ de $L[y] = g(x)$ tiene esa forma:**
   Sea $Y(x)$ una solución cualquiera de $L[y] = g(x)$ en $I$. Definimos la función diferencia $u(x) = Y(x) - y_p(x)$. Aplicando $L$:
   $$L[u] = L[Y - y_p] = L[Y] - L[y_p] = g(x) - g(x) = 0$$
   Por lo tanto, $u(x)$ es solución de la EDO **homogénea** $L[y] = 0$.
3. Como $\{y_1, \dots, y_n\}$ es un conjunto fundamental de $L[y] = 0$, existen constantes únicas $C_1, \dots, C_n$ tales que $u(x) = C_1 y_1(x) + \dots + C_n y_n(x) = y_c(x)$.
4. Despejando $Y(x)$ de $u = Y - y_p$:
   $$Y(x) = y_c(x) + y_p(x) \qquad \blacksquare$$

> **Guion mental (4 pasos para reconstruir en hoja en blanco):**
> 1. ($\Leftarrow$) Probar $L[y_c + y_p] = L[y_c] + L[y_p] = 0 + g = g$.
> 2. ($\Rightarrow$) Tomar cualquier solución $Y$ y formar la resta $u = Y - y_p$.
> 3. Aplicar $L$ a $u$: $L[u] = g - g = 0$ $\implies u$ resuelve la homogénea.
> 4. Escribir $u = y_c$ (por conjunto fundamental) y despejar $Y = y_c + y_p$.

### Método de Coeficientes Indeterminados (Superposición)

**Condiciones estrictas de aplicabilidad:**
1. La EDO tiene **coeficientes constantes** $a_n, \dots, a_0 \in \mathbb{R}$.
2. El término independiente $g(x)$ está formado únicamente por **constantes, polinomios, exponenciales $e^{\alpha x}$, senos y cosenos** ($\operatorname{sen}\beta x, \cos\beta x$), o **sumas y productos finitos** de estas funciones. *(No aplica a $\ln x, \frac{1}{x}, \tan x, \sec x, \operatorname{arcsen} x$.)*

#### Tabla de soluciones particulares tentativas (sin duplicidad — Caso I)

| Término $g(x)$ | Forma tentativa de $y_p(x)$ |
| --- | --- |
| $k$ (constante) | $A$ |
| $3x + 4$ (polinomio grado $1$) | $Ax + B$ |
| $4x^2 - 6$ (polinomio grado $2$) | $Ax^2 + Bx + C$ |
| $x^3 - 4x^2 - 6$ (polinomio grado $3$) | $Ax^3 + Bx^2 + Cx + D$ |
| $\operatorname{sen}(\beta x)$ o $\cos(\beta x)$ | $A\cos(\beta x) + B\operatorname{sen}(\beta x)$ |
| $e^{\alpha x}$ | $A e^{\alpha x}$ |
| $(3x + 4)e^{\alpha x}$ | $(Ax + B)e^{\alpha x}$ |
| $4x^2 e^{\alpha x}$ | $(Ax^2 + Bx + C)e^{\alpha x}$ |
| $e^{\alpha x}\operatorname{sen}(\beta x)$ o $e^{\alpha x}\cos(\beta x)$ | $A e^{\alpha x}\cos(\beta x) + B e^{\alpha x}\operatorname{sen}(\beta x)$ |
| $x^2 \operatorname{sen}(\beta x)$ | $(Ax^2 + Bx + C)\cos(\beta x) + (Dx^2 + Ex + F)\operatorname{sen}(\beta x)$ |
| $x e^{\alpha x}\operatorname{sen}(\beta x)$ | $(Ax + B)e^{\alpha x}\cos(\beta x) + (Cx + D)e^{\alpha x}\operatorname{sen}(\beta x)$ |

**Regla de multiplicación por duplicidad (Caso II):** si algún término de la propuesta tentativa $y_{pi}$ **duplica** (salvo constante multiplicativa) a un término de la solución complementaria $y_c$, se debe multiplicar **todo el bloque** $y_{pi}$ por $x^s$, donde $s$ es el **menor entero positivo** que elimina por completo la duplicación con $y_c$.

::: formula {#form-u2-duplicidad-exp}
**Caso de duplicidad simple para excitación exponencial**

En $a y'' + b y' + c y = e^{kx}$ ($a \neq 0$), si $k$ es una raíz **simple** de la ecuación auxiliar $P(m) = am^2 + bm + c = 0$:
$$y_p(x) = A\,x\,e^{kx}, \qquad A = \frac{1}{2ak + b} = \frac{1}{P'(k)}$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $a, b, c$ | Coeficientes constantes de la EDO | $\mathbb{R}$ | $a \neq 0$ |
| $k$ | Exponente del término $e^{kx}$ | $\mathbb{R}$ (o $\mathbb{C}$) | Raíz **simple** de $P(m)=0$: $P(k)=0$ y $P'(k)\neq 0$ |
| $A$ | Coeficiente indeterminado exacto | $\mathbb{R}$ | $2ak + b \neq 0$ (si fuera $0$, $k$ sería raíz doble $\implies y_p = Ax^2 e^{kx}$) |

- **Hipótesis / Validez:** Exige que $k$ sea raíz de multiplicidad **uno** ($2ak + b \neq 0$).
:::

#### Demostración obligatoria #4 ("Hoja en blanco") — Duplicidad $y_p = Axe^{kx}$ con $A = \frac{1}{2ak + b}$

**Hipótesis:** Sean $a, b, c, k$ constantes ($a \neq 0$), y sea $k$ una raíz de **multiplicidad uno** de $P(m) = am^2 + bm + c = 0$. Entonces se cumplen dos condiciones simultáneas:
$$P(k) = ak^2 + bk + c = 0 \qquad \text{y} \qquad P'(k) = 2ak + b \neq 0 \tag{1}$$

1. **¿Por qué falla $y_p = Ae^{kx}$?** Al sustituir en $L[y] = ay'' + by' + cy$ obtenemos $A(ak^2 + bk + c)e^{kx} = A\cdot 0\cdot e^{kx} = 0 \neq e^{kx}$.
2. **Propuesta corregida por duplicidad:** proponemos $y_p(x) = A\,x\,e^{kx}$.
3. **Derivación paso a paso (regla del producto):**
   $$\begin{aligned}
   y_p' &= A\bigl(1\cdot e^{kx} + x\cdot k e^{kx}\bigr) = A(1 + kx)\,e^{kx} \\
   y_p'' &= A\bigl(k\,e^{kx} + (1 + kx)\,k e^{kx}\bigr) = A(2k + k^2 x)\,e^{kx}
   \end{aligned}$$
4. **Sustitución en $ay_p'' + by_p' + cy_p = e^{kx}$:**
   $$A\bigl[a(2k + k^2 x) + b(1 + kx) + cx\bigr]\,e^{kx} = e^{kx}$$
   Dividiendo por $e^{kx} \neq 0$ y agrupando los términos con $x$ y los términos constantes:
   $$A\bigl[\underbrace{(ak^2 + bk + c)}_{=\,0\text{ por (1)}}x + (2ak + b)\bigr] = 1$$
5. **Despeje de $A$:** como $P'(k) = 2ak + b \neq 0$ por ser $k$ raíz simple:
   $$A(2ak + b) = 1 \implies A = \frac{1}{2ak + b}$$
   Por lo tanto, $y_p(x) = \frac{1}{2ak + b}\,x\,e^{kx}$ es efectivamente una solución particular. $\qquad \blacksquare$

> **Guion mental (4 pasos para reconstruir en hoja en blanco):**
> 1. Escribir las dos consecuencias de que $k$ sea raíz simple: $ak^2 + bk + c = 0$ y $2ak + b \neq 0$.
> 2. Proponer $y_p = Axe^{kx}$ y calcular $y_p' = A(1+kx)e^{kx}$ e $y_p'' = A(2k+k^2x)e^{kx}$.
> 3. Sustituir, cancelar $e^{kx}$ y agrupar en $(\text{cte.})x + (2ak + b) = 1$.
> 4. Anular el coeficiente de $x$ y despejar $A = \frac{1}{2ak + b}$.

> ⚠️ **Trampa de examen (Errata conocida en el Final 01/07/2023):**
> El enunciado impreso del **Final 01/07/2023 (Ej. 2)** pide demostrar que $A = \frac{1}{2ak - b}$. Se trata de una **errata tipográfica de signo**: como acabamos de demostrar algebraicamente (y confirmar en SymPy), el denominador correcto es la derivada del polinomio auxiliar $P'(k) = 2ak + b$, es decir, **$A = \frac{1}{2ak + b}$**.

*(Nota breve sobre **Variación de Parámetros**: cuando $g(x)$ no pertenece a la tabla anterior —por ejemplo, $\tan x$, $\sec x$ o $\ln x$—, sobre la forma mónica $y'' + p(x)y' + q(x)y = f(x)$ se propone $y_p = u_1 y_1 + u_2 y_2$ con $u_1' = -\frac{y_2 f}{W}$ y $u_2' = \frac{y_1 f}{W}$, donde $W = W(y_1, y_2)$. En la práctica UCASAL de finales el foco central recae en coeficientes indeterminados).*

![Descomposición de y = y_c + y_p con duplicidad en coeficientes indeterminados](../assets/u02_fig03_duplicidad_coef_indeterminados.svg){#fig-u2-03}
*Figura 2.3 — Visualización de las tres componentes de la solución de $y'' - 3y' + 2y = e^x + 2x$ (Final 01/12/2026, Ej. 2.c) para $c_1 = 1,\ c_2 = 0{,}25$: la parte complementaria $y_c$, el término con duplicidad $y_{p1} = -xe^x$ y el aporte polinomial $y_{p2} = x + 1{,}5$.*

### Ejercicio 2.3 — Coeficientes indeterminados con duplicidad (Final 01/12/2026) {#ej-u2-03}

**Enunciado:** Resuelva por el método de coeficientes indeterminados:
$$y'' - 3y' + 2y = e^x + 2x$$

**Datos:** EDO lineal no homogénea de orden $2$ con coeficientes constantes ($a=1, b=-3, c=2$) y $g(x) = g_1(x) + g_2(x)$ con $g_1(x) = e^x$, $g_2(x) = 2x$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Solución complementaria $y_c$ (homogénea asociada $y'' - 3y' + 2y = 0$):**
   $$m^2 - 3m + 2 = 0 \implies (m - 1)(m - 2) = 0 \implies m_1 = 1,\quad m_2 = 2$$
   $$y_c(x) = c_1 e^x + c_2 e^{2x}$$

2. **Solución particular $y_{p1}$ para $g_1(x) = e^x$:**
   - La propuesta inicial sería $Ae^x$, pero **$e^x$ duplica** el término $c_1 e^x$ de $y_c$ ($k = 1$ es raíz simple de $m^2 - 3m + 2 = 0$).
   - Por la regla de duplicidad, proponemos $y_{p1}(x) = A x e^x$.
   - Derivadas: $y_{p1}' = A(1 + x)e^x$ y $y_{p1}'' = A(2 + x)e^x$.
   - Sustitución en la EDO:
     $$A\bigl[(2 + x) - 3(1 + x) + 2x\bigr]e^x = e^x \implies A\bigl[(2 - 3) + (1 - 3 + 2)x\bigr] = 1 \implies -A = 1 \implies A = -1$$
   - *(Chequeo directo con [Fórmula](#form-u2-duplicidad-exp): $A = \frac{1}{2(1)(1) + (-3)} = \frac{1}{-1} = -1$. ✓)*
   - Por lo tanto: $y_{p1}(x) = -x e^x$.

3. **Solución particular $y_{p2}$ para $g_2(x) = 2x$:**
   - Ningún término polinomial aparece en $y_c$ (no hay duplicidad). Proponemos $y_{p2}(x) = Bx + C$.
   - Derivadas: $y_{p2}' = B$, $y_{p2}'' = 0$.
   - Sustitución en la EDO:
     $$0 - 3B + 2(Bx + C) = 2x \implies 2Bx + (2C - 3B) = 2x + 0$$
   - Igualando coeficientes de igual potencia de $x$:
     - Coef. de $x$: $2B = 2 \implies B = 1$.
     - Término independiente: $2C - 3(1) = 0 \implies C = \frac{3}{2}$.
   - Por lo tanto: $y_{p2}(x) = x + \frac{3}{2}$.

4. **Solución general ($y = y_c + y_{p1} + y_{p2}$):**
   $$y(x) = c_1 e^x + c_2 e^{2x} - x e^x + x + \frac{3}{2}, \qquad c_1, c_2 \in \mathbb{R}$$

**Verificación (Python / SymPy):**
SymPy (`dsolve`) devolvió exactamente `C2*exp(2*x) + x + (C1 - x)*exp(x) + 3/2`.

**Errores típicos:**
- Proponer $y_{p1} = Ae^x$ ignorando la duplicidad con $c_1 e^x$ (se llega a $0 = e^x$).
- Proponer solo $y_{p2} = Bx$ sin el término constante $+C$ (impide cancelar $-3B$).

</details>

> 📚 **Fuente:** `3 Ecuacdifsup2 (3).pdf` (pp. 1–17); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 3.1.3 y 3.4 (PDF pp. 146–149, 160–168 / libro pp. 112–115, 126–134); `TP3-CA-22.pdf` (pp. 3–4)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 2](#final-2026-12-ej2), [Final Dic 2025 — Ej. 3](#final-2025-12-ej3), [Final 01/07/2023 — Ej. 2](#final-2023-07a-ej2), [Anexo A — Ej. 1](#final-anexo-a-ej1)

---

## 2.4 Sistema masa-resorte: movimiento libre no amortiguado y libre amortiguado {#tema-u2-masa-resorte-libre}

**Palabras clave:** sistema masa-resorte, ley de Hooke, movimiento armónico simple, forma alternativa, sobreamortiguado, críticamente amortiguado, subamortiguado, sistema inglés | **Requisitos previos:** [2.2 Homogéneas con coeficientes constantes](#tema-u2-homogeneas-coef-constantes)

### Deducción física desde la Ley de Hooke y la 2.ª Ley de Newton

Un resorte vertical de longitud natural $l$ y constante elástica $k > 0$ sostiene una masa $m$. Al colgarla, el resorte se estira una distancia estática $s$ hasta alcanzar el **equilibrio estático**, donde el peso $W = mg$ se equilibra exactamente con la fuerza de restitución $ks$ (Ley de Hooke):
$$mg - ks = 0 \implies k = \frac{mg}{s} = \frac{W}{s}$$
Fijamos el origen **$x = 0$ en la posición de equilibrio estático** y la convención de signos **$x > 0$ hacia abajo** (ver [Figura 2.4](#fig-u2-04)). Si la masa se desplaza una distancia dinámica $x(t)$ desde el equilibrio, el alargamiento total del resorte es $s + x(t)$ y la 2.ª Ley de Newton (en ausencia de amortiguamiento y fuerzas externas) establece:
$$m\frac{d^2 x}{dt^2} = mg - k(s + x) = \underbrace{(mg - ks)}_{=\,0} - kx = -kx \implies m\frac{d^2 x}{dt^2} + kx = 0$$
Esta ecuación es una EDO **ordinaria, de 2.° orden, 1.° grado, lineal, homogénea y con coeficientes constantes**.

![Esquema físico del sistema masa-resorte en sus tres estados](../assets/u02_fig04_esquema_masa_resorte.svg){#fig-u2-04}
*Figura 2.4 — Esquema físico del sistema masa-resorte vertical: (a) longitud natural $l$; (b) equilibrio estático ($x = 0$, $mg = ks$); (c) posición dinámica con eje $+x$ hacia abajo y diagrama de cuerpo libre completo.*

> ⚠️ **Trampa de examen (Unidades del sistema inglés y signos iniciales):**
> - **Peso $\neq$ masa:** cuando el enunciado da el peso $W$ en **libras ($\mathrm{lb}$)**, la masa en **slugs** se calcula siempre como $m = \frac{W}{g}$ con $g = 32\text{ pies/s}^2$. *(Si en cambio da $m$ en $\mathrm{kg}$ o $\mathrm{slug}$, se usa directamente).*
> - **Pulgadas $\to$ pies:** convertir **todas** las elongaciones y desplazamientos de pulgadas a pies dividiendo por $12$ (ej. $18\text{ pulgadas} = \frac{18}{12} = 1{,}5 = \frac{3}{2}\text{ pies}$).
> - **Signos de CI (eje $+x$ hacia abajo):** *"arriba del equilibrio"* $\implies x(0) < 0$; *"abajo del equilibrio"* $\implies x(0) > 0$; *"velocidad hacia arriba"* $\implies x'(0) < 0$; *"desde el reposo"* $\implies x'(0) = 0$.

### 1. Movimiento libre no amortiguado (MAS)

::: formula {#form-u2-masa-resorte-libre}
**Movimiento armónico simple (MAS) y forma alternativa**

$$\frac{d^2 x}{dt^2} + \omega_0^2\,x = 0, \quad \omega_0 = \sqrt{\frac{k}{m}}$$
$$x(t) = c_1\cos(\omega_0 t) + c_2\operatorname{sen}(\omega_0 t) = A\operatorname{sen}(\omega_0 t + \phi)$$
$$T = \frac{2\pi}{\omega_0}, \quad f = \frac{\omega_0}{2\pi}, \quad A = \sqrt{c_1^2 + c_2^2}, \quad \operatorname{sen}\phi = \frac{c_1}{A}, \quad \cos\phi = \frac{c_2}{A}, \quad \tan\phi = \frac{c_1}{c_2}$$

| Símbolo | Significado físico / matemático | Unidades (SI / Inglés) | Restricciones |
| --- | --- | --- | --- |
| $x(t)$ | Desplazamiento desde el equilibrio estático | $\mathrm{m}$ / $\mathrm{pie}$ | $+x$ hacia abajo |
| $m$ | Masa suspendida ($m = W/g$) | $\mathrm{kg}$ / $\mathrm{slug}$ | $m > 0$ |
| $k$ | Constante elástica del resorte ($k = W/s$) | $\mathrm{N/m}$ / $\mathrm{lb/pie}$ | $k > 0$ |
| $\omega_0$ | Frecuencia circular natural | $\mathrm{rad/s}$ | $\omega_0 = \sqrt{k/m}$ |
| $A, \phi$ | Amplitud y ángulo de fase | $\mathrm{m}$ (o $\mathrm{pie}$), $\mathrm{rad}$ | El cuadrante de $\phi$ lo fijan los signos de $c_1, c_2$ |

- **Hipótesis / Validez:** Sin fricción ($\beta = 0$) ni fuerzas externas ($f(t) = 0$). La energía mecánica se conserva y la oscilación es perpetua con amplitud constante $A$.
:::

### 2. Movimiento libre amortiguado

Incorporando una fuerza de amortiguamiento viscoso proporcional a la velocidad instantánea, $-\beta\frac{dx}{dt}$ ($\beta > 0$), la 2.ª Ley de Newton conduce a:
$$m\frac{d^2 x}{dt^2} + \beta\frac{dx}{dt} + kx = 0 \iff \frac{d^2 x}{dt^2} + 2\lambda\frac{dx}{dt} + \omega_0^2\,x = 0$$

::: formula {#form-u2-masa-resorte-amortiguado}
**Ecuación y raíces del movimiento libre amortiguado**

$$\frac{d^2 x}{dt^2} + 2\lambda\frac{dx}{dt} + \omega_0^2\,x = 0, \qquad 2\lambda = \frac{\beta}{m}, \quad \omega_0^2 = \frac{k}{m} \;\Longrightarrow\; r_{1,2} = -\lambda \pm \sqrt{\lambda^2 - \omega_0^2}$$

| Símbolo | Significado físico / matemático | Unidades (SI / Inglés) | Restricciones |
| --- | --- | --- | --- |
| $\beta$ | Constante de amortiguamiento viscoso | $\mathrm{N\cdot s/m}$ / $\mathrm{lb\cdot s/pie}$ | $\beta > 0$ |
| $\lambda$ | Parámetro de amortiguamiento ($\beta / 2m$) | $\mathrm{s}^{-1}$ | $\lambda > 0$ |
| $\omega_d$ | Cuasifrecuencia (solo subamortiguado) | $\mathrm{rad/s}$ | $\omega_d = \sqrt{\omega_0^2 - \lambda^2}$ |

- **Hipótesis / Validez:** Como $\lambda > 0$ y $\omega_0 > 0$, en los **tres** casos las raíces tienen parte real estrictamente negativa, por lo que $\lim_{t\to\infty} x(t) = 0$.
:::

#### Tabla comparativa de los tres regímenes de amortiguamiento

| Régimen | Condición | Raíces $r_{1,2}$ | Solución general $x(t)$ | Comportamiento físico |
| --- | --- | --- | --- | --- |
| **Sobreamortiguado** | $\lambda^2 > \omega_0^2$ ($\beta^2 > 4mk$) | Reales negativas distintas | $e^{-\lambda t}\bigl(c_1 e^{t\sqrt{\lambda^2-\omega_0^2}} + c_2 e^{-t\sqrt{\lambda^2-\omega_0^2}}\bigr)$ | Lento y **no oscilatorio**; cruza $x=0$ a lo sumo una vez. |
| **Críticamente amortiguado** | $\lambda^2 = \omega_0^2$ ($\beta^2 = 4mk$) | Real negativa doble ($-\lambda$) | $e^{-\lambda t}(c_1 + c_2 t)$ | Retorno más rápido **sin oscilar**; frontera entre oscilar y no. |
| **Subamortiguado** | $\lambda^2 < \omega_0^2$ ($\beta^2 < 4mk$) | Complejas $-\lambda \pm i\omega_d$ | $e^{-\lambda t}(c_1\cos\omega_d t + c_2\operatorname{sen}\omega_d t) = Ae^{-\lambda t}\operatorname{sen}(\omega_d t + \phi)$ | Oscilación cuya amplitud decae dentro de $\pm Ae^{-\lambda t}$; cuasiperíodo $T_d = 2\pi/\omega_d$. |

![Comparación de los tres regímenes de amortiguamiento con envolvente exponencial](../assets/u02_fig05_regimenes_amortiguamiento.svg){#fig-u2-05}
*Figura 2.5 — Comparación de los tres regímenes de movimiento libre amortiguado para $\omega_0 = 4$ y condiciones iniciales $x(0) = 1$, $x'(0) = 0$. En el caso subamortiguado ($\lambda = 0{,}6$), la curva oscila acotada exactamente por la envolvente exponencial $\pm A e^{-\lambda t}$.*

### Ejercicio 2.4 — Masa-resorte libre amortiguado en sistema inglés (Final 25/07/2023 / TP4 Ej. 6) {#ej-u2-04}

**Enunciado:** Una pesa de $4\text{ libras}$ estira $2\text{ pies}$ un resorte. La pesa se suelta, partiendo del reposo, a $18\text{ pulgadas}$ arriba de la posición de equilibrio; el movimiento ocurre en un medio que ocasiona una fuerza de amortiguamiento numéricamente igual a $\frac{7}{8}$ de la velocidad instantánea. Deduzca la ecuación de movimiento $x(t)$ y clasifique el régimen.

**Datos:** $W = 4\text{ lb}$, $s = 2\text{ pies}$, $g = 32\text{ pies/s}^2$, $\beta = \frac{7}{8}\text{ lb}\cdot\text{s/pie}$, $x(0) = -18\text{ pulg}$, $x'(0) = 0\text{ pies/s}$. *(Nota: en el final también se pide resolver por Transformada de Laplace; aquí lo resolvemos por coeficientes constantes como método de Unidad 2).*

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Conversión rigurosa de unidades al sistema inglés:**
   - Masa: $m = \dfrac{W}{g} = \dfrac{4\text{ lb}}{32\text{ pies/s}^2} = \dfrac{1}{8}\text{ slug}$.
   - Constante del resorte (Ley de Hooke): $k = \dfrac{W}{s} = \dfrac{4\text{ lb}}{2\text{ pies}} = 2\text{ lb/pie}$.
   - Condición inicial de posición (*$18\text{ pulgadas}$ **arriba** del equilibrio*):
     $$x(0) = -\frac{18}{12}\text{ pies} = -\frac{3}{2}\text{ pies}$$
   - Condición inicial de velocidad (*desde el reposo*): $x'(0) = 0\text{ pies/s}$.

2. **Planteo y normalización de la EDO:**
   $$\frac{1}{8}x'' + \frac{7}{8}x' + 2x = 0$$
   Multiplicando toda la ecuación por $8$:
   $$x'' + 7x' + 16x = 0, \qquad x(0) = -\frac{3}{2},\quad x'(0) = 0$$

3. **Ecuación característica y clasificación del régimen:**
   $$r^2 + 7r + 16 = 0 \implies r_{1,2} = \frac{-7 \pm \sqrt{49 - 64}}{2} = \frac{-7 \pm \sqrt{-15}}{2} = -\frac{7}{2} \pm \frac{\sqrt{15}}{2}\,i$$
   Como $\Delta = -15 < 0$, el movimiento es **subamortiguado** con $\lambda = \frac{7}{2}\text{ s}^{-1}$ y $\omega_d = \frac{\sqrt{15}}{2}\text{ rad/s}$.

4. **Solución general e imposición de condiciones iniciales:**
   $$x(t) = e^{-\frac{7}{2}t}\!\left(c_1\cos\frac{\sqrt{15}}{2}t + c_2\operatorname{sen}\frac{\sqrt{15}}{2}t\right)$$
   - Evaluando en $t = 0$: $x(0) = c_1 = -\dfrac{3}{2}$.
   - Derivando respecto de $t$:
     $$x'(t) = -\frac{7}{2}e^{-\frac{7}{2}t}\!\left(c_1\cos\frac{\sqrt{15}}{2}t + c_2\operatorname{sen}\frac{\sqrt{15}}{2}t\right) + e^{-\frac{7}{2}t}\!\left(-c_1\frac{\sqrt{15}}{2}\operatorname{sen}\frac{\sqrt{15}}{2}t + c_2\frac{\sqrt{15}}{2}\cos\frac{\sqrt{15}}{2}t\right)$$
   - Evaluando $x'(0) = 0$:
     $$-\frac{7}{2}c_1 + \frac{\sqrt{15}}{2}c_2 = 0 \implies c_2 = \frac{7}{\sqrt{15}}c_1 = \frac{7}{\sqrt{15}}\!\left(-\frac{3}{2}\right) = -\frac{21}{2\sqrt{15}} = -\frac{21\sqrt{15}}{30} = -\frac{7\sqrt{15}}{10}$$

5. **Ecuación de movimiento:**
   $$x(t) = e^{-\frac{7}{2}t}\!\left(-\frac{3}{2}\cos\frac{\sqrt{15}}{2}t - \frac{7\sqrt{15}}{10}\operatorname{sen}\frac{\sqrt{15}}{2}t\right)\;[\mathrm{pies}]$$

**Verificación (Python / SymPy):**
SymPy (`dsolve`) confirmó exactamente `-(7*sqrt(15)*sin(sqrt(15)*t/2) + 15*cos(sqrt(15)*t/2))*exp(-7*t/2)/10`, equivalente a $-\frac{3}{2}\cos(\dots) - \frac{7\sqrt{15}}{10}\operatorname{sen}(\dots)$.

**Errores típicos:**
- Usar $m = 4$ (el peso en libras) en lugar de $m = 4/32 = 1/8\text{ slug}$.
- Olvidar convertir $18\text{ pulgadas}$ a pies ($1{,}5\text{ pies}$) o poner signo positivo $+3/2$ en lugar de $-3/2$.

</details>

> 📚 **Fuente:** `3 Ecuacdifsup2 (3).pdf` (pp. 18–27); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 3.8.1–3.8.2 (PDF pp. 184–190 / libro pp. 150–156); `TP3-CA-22.pdf` (pp. 4–6)
> 📝 **Evaluado en finales:** [Final Feb 2025 (2.°) — Ej. 3](#final-2025-02b-ej3), [Final Nov 2024 — Ej. 2](#final-2024-11-ej2), [Final 27/02/2024 — Ej. 2](#final-2024-02b-ej2), [Final 25/07/2023 — Ej. 3](#final-2023-07b-ej3)

---

## 2.5 Movimiento forzado, resonancia pura y Circuito LRC en serie {#tema-u2-masa-resorte-forzado-lrc}

**Palabras clave:** movimiento forzado, solución transitoria, solución estacionaria, resonancia pura, circuito LRC en serie, analogía electromecánica, sobreamortiguamiento | **Requisitos previos:** [2.3 EDO no homogéneas y coeficientes indeterminados](#tema-u2-no-homogeneas-coef-indeterminados), [2.4 Masa-resorte libre](#tema-u2-masa-resorte-libre), [1.4 Modelos de Informática (Circuito RC)](#tema-u1-modelos-informatica)

### Movimiento forzado con amortiguamiento: transitorio vs. estacionario

Si además actúa una fuerza externa $f(t)$ sobre la masa, la 2.ª Ley de Newton da una EDO lineal **no homogénea**:
$$\underbrace{m\frac{d^2 x}{dt^2}}_{\text{inercia}} + \underbrace{\beta\frac{dx}{dt}}_{\text{amortiguamiento}} + \underbrace{kx}_{\text{restitución elástica}} = \underbrace{f(t)}_{\text{fuerza externa}} \iff \frac{d^2 x}{dt^2} + 2\lambda\frac{dx}{dt} + \omega_0^2\,x = F(t)$$
con $2\lambda = \beta/m$, $\omega_0^2 = k/m$ y $F(t) = f(t)/m$. Su solución general es $x(t) = x_c(t) + x_p(t)$ ([Fórmula](#form-u2-no-homogenea-estructura)):

- **$x_c(t)$ — Solución transitoria:** como $\beta > 0$ ($\lambda > 0$), $x_c(t)$ decae exponencialmente ($\lim_{t\to\infty} x_c(t) = 0$) en los tres regímenes (sobre, crítico y subamortiguado). Es una función **no periódica** cuya influencia se vuelve despreciable a tiempos largos.
- **$x_p(t)$ — Solución estacionaria (o permanente):** representa la respuesta sostenida que impone la entrada $f(t)$. Si $f(t)$ es periódica (ej. $F_0\cos\omega t$ o $F_0\operatorname{sen}\omega t$), entonces $x_p(t)$ es **periódica** con la misma frecuencia $\omega$.
- **Clave conceptual de final (Final Dic 2025, Ej. 3.b):** la solución general presenta la **suma de una función no periódica y una función periódica** precisamente en un **movimiento forzado amortiguado ($\beta > 0$) bajo una fuerza externa periódica**.

### Movimiento forzado NO amortiguado y resonancia pura

El movimiento forzado **no amortiguado** ocurre cuando $\beta = 0$ ($\lambda = 0$): desaparece la solución transitoria y el sistema queda gobernado por $x'' + \omega_0^2 x = F(t)$. Cuando la fuerza externa es armónica de frecuencia $\omega$ y coincide con la frecuencia natural $\omega_0 = \sqrt{k/m}$, la propuesta de coeficientes indeterminados duplica a $x_c$ y aparece un factor $t$ que provoca **amplitud ilimitada (resonancia pura)**.

::: formula {#form-u2-forzado-resonancia}
**Movimiento forzado no amortiguado y resonancia pura**

Para $\dfrac{d^2 x}{dt^2} + \omega_0^2\,x = \dfrac{F_0}{m}\cos(\omega t)$ con reposo inicial $x(0) = 0,\ x'(0) = 0$:

$$x(t) = \begin{cases} \dfrac{F_0}{m(\omega_0^2 - \omega^2)}\bigl(\cos\omega t - \cos\omega_0 t\bigr), & \text{si } \omega \neq \omega_0 \quad (\text{acotada}) \\[10pt] \dfrac{F_0}{2m\omega_0}\,t\,\operatorname{sen}(\omega_0 t), & \text{si } \omega = \omega_0 \quad (\textbf{resonancia pura}) \end{cases}$$

| Símbolo | Significado físico / matemático | Unidades (SI / Inglés) | Restricciones |
| --- | --- | --- | --- |
| $\omega_0$ | Frecuencia circular natural ($\sqrt{k/m}$) | $\mathrm{rad/s}$ | $\omega_0 > 0$ |
| $\omega$ | Frecuencia circular de la fuerza externa | $\mathrm{rad/s}$ | $\omega > 0$ |
| $F_0$ | Amplitud de la fuerza externa $f(t)$ | $\mathrm{N}$ / $\mathrm{lb}$ | $F_0 > 0$ |
| $C = \frac{F_0}{2m\omega_0}$ | Pendiente de la envolvente lineal en resonancia | $\mathrm{m/s}$ / $\mathrm{pie/s}$ | Envuelve a $x(t)$ entre $\pm Ct$ |

- **Hipótesis / Validez:** Modelo idealizado con $\beta = 0$. En sistemas reales siempre existe algo de amortiguamiento ($\beta > 0$), que limita la amplitud máxima aunque sigue pudiendo provocar daños estructurales graves si $\omega \approx \omega_0$. *(Nota de notación: en el Final 13/12/2022 las letras $\omega$ y $\omega_0$ aparecen intercambiadas respecto de la convención habitual; el significado físico es idéntico).*
:::

![Movimiento forzado amortiguado y resonancia pura con envolvente lineal](../assets/u02_fig06_forzado_y_resonancia.svg){#fig-u2-06}
*Figura 2.6 — (a) Movimiento forzado amortiguado ($x'' + 2x' + 2x = 4\cos t + 2\operatorname{sen} t$, $x(0)=0, x'(0)=7$): la parte transitoria no periódica $x_c(t) = 5e^{-t}\operatorname{sen} t$ se extingue y sobrevive solo la respuesta estacionaria periódica $x_p(t) = 2\operatorname{sen} t$. (b) Resonancia pura ($\beta = 0,\ \omega = \omega_0 = 2$): la amplitud crece indefinidamente entre las rectas envolventes $\pm Ct = \pm 0{,}5t$.*

### Circuito $LRC$ en serie y analogía electromecánica

Aplicando la **2.ª Ley de Kirchhoff** a un inductor $L$, resistor $R$ y capacitor $C$ en serie (extendiendo el [circuito $RC$](#form-u1-circuito-rc), ver [Figura 2.7](#fig-u2-07)):
$$L\frac{di}{dt} + R\,i + \frac{1}{C}\,q = E(t)$$
Como $i(t) = \frac{dq}{dt}$ y $\frac{di}{dt} = \frac{d^2 q}{dt^2}$, obtenemos la ecuación diferencial del circuito $LRC$ en serie:

::: formula {#form-u2-circuito-lrc}
**Circuito $LRC$ en serie y criterio de sobreamortiguamiento**

$$L\frac{d^2 q}{dt^2} + R\frac{dq}{dt} + \frac{1}{C}\,q = E(t) \qquad \text{Discriminante: } \Delta = R^2 - \frac{4L}{C}$$

| Símbolo | Significado físico / matemático | Unidades (SI) | Restricciones |
| --- | --- | --- | --- |
| $L$ | Inductancia | henrios [$\mathrm{H}$] | $L > 0$ |
| $R$ | Resistencia eléctrica | ohmios [$\Omega$] | $R \ge 0$ |
| $C$ | Capacitancia | faradios [$\mathrm{F}$] | $C > 0$ |
| $q(t), i(t)$ | Carga del capacitor y corriente ($i = dq/dt$) | $\mathrm{C}$, $\mathrm{A}$ | — |
| $E(t)$ | Fuerza electromotriz aplicada | voltios [$\mathrm{V}$] | Si $E \equiv 0$, circuito libre |

- **Clasificación eléctrica (análogo directo al masa-resorte):**
  - **Sobreamortiguado:** $R^2 - \dfrac{4L}{C} > 0 \iff R > 2\sqrt{\dfrac{L}{C}}$ (dos raíces reales negativas distintas; descarga sin oscilar).
  - **Críticamente amortiguado:** $R^2 - \dfrac{4L}{C} = 0 \iff R = 2\sqrt{\dfrac{L}{C}}$ (raíz real negativa doble).
  - **Subamortiguado:** $R^2 - \dfrac{4L}{C} < 0 \iff R < 2\sqrt{\dfrac{L}{C}}$ (oscilación amortiguada de carga y corriente).
:::

| Sistema mecánico (masa-resorte) | Sistema eléctrico (circuito $LRC$ en serie) | Rol físico |
| --- | --- | --- |
| Masa $m$ | Inductancia $L$ | Inercia / oposición al cambio de flujo |
| Amortiguamiento $\beta$ | Resistencia $R$ | Disipación de energía |
| Constante elástica $k$ | Recíproco de capacitancia $1/C$ | Almacenamiento de energía potencial |
| Desplazamiento $x(t)$ / Velocidad $x'(t)$ | Carga $q(t)$ / Corriente $i(t)$ | Variable de estado y su derivada |
| Fuerza externa $f(t)$ | Tensión aplicada $E(t)$ | Excitación externa |

![Circuito eléctrico LRC en serie gobernado por la 2.ª Ley de Kirchhoff](../assets/u02_fig07_circuito_lrc.svg){#fig-u2-07}
*Figura 2.7 — Circuito $LRC$ en serie. Las caídas de tensión $v_L = L\,di/dt$, $v_R = R\,i$ y $v_C = q/C$ igualan a la fuente $E(t)$, generando una EDO lineal de 2.° orden matemáticamente idéntica al sistema masa-resorte forzado amortiguado.*

### Ejercicio 2.5 — Movimiento forzado, resonancia pura (Final 13/12/2022) y sobreamortiguamiento LRC (Final Feb 2025) {#ej-u2-05}

**Enunciado:**
- **Parte A (Final 13/12/2022, Ej. 1):** Un sistema masa-resorte sin amortiguamiento parte del equilibrio estático en reposo ($x(0) = 0,\ x'(0) = 0$) sujeto a una fuerza externa periódica $F_0\cos(\omega t)$. Escriba la ecuación estándar con $\omega_0^2 = k/m$ y resuélvala en forma general para: (i) $\omega \neq \omega_0$ y (ii) $\omega = \omega_0$ (resonancia pura).
- **Parte B (Final Febrero 2025, Ej. 2):** En un circuito $LRC$ en serie con $L = 1\text{ H}$ y $C = 0{,}005\text{ F}$, determine para qué valores de $R$ el circuito es **sobreamortiguado** y halle la respuesta libre de la carga ($E(t) = 0$) cuando $R = 30\,\Omega$.

**Datos:**
- Parte A: $\beta = 0$, $x(0) = 0$, $x'(0) = 0$, $f_0 = F_0/m$.
- Parte B: $L = 1\text{ H}$, $C = 0{,}005\text{ F}$ ($\implies 1/C = 200\text{ F}^{-1}$), $R = 30\,\Omega$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Parte A — Movimiento forzado no amortiguado y resonancia pura:**

1. **Ecuación estándar:** dividiendo $mx'' + kx = F_0\cos(\omega t)$ por $m$ y definiendo $\omega_0^2 = k/m$ y $f_0 = F_0/m$:
   $$x'' + \omega_0^2\,x = f_0\cos(\omega t), \qquad x(0) = 0,\quad x'(0) = 0$$
2. **Solución complementaria (común a ambos subcasos):**
   $$r^2 + \omega_0^2 = 0 \implies r_{1,2} = \pm i\omega_0 \implies x_c(t) = c_1\cos(\omega_0 t) + c_2\operatorname{sen}(\omega_0 t)$$

3. **Subcaso (i) $\omega \neq \omega_0$ (sin duplicidad):**
   - Proponemos $x_p(t) = A\cos(\omega t) + B\operatorname{sen}(\omega t)$.
   - Derivadas: $x_p' = -A\omega\operatorname{sen}(\omega t) + B\omega\cos(\omega t)$ y $x_p'' = -A\omega^2\cos(\omega t) - B\omega^2\operatorname{sen}(\omega t)$.
   - Sustituimos en $x_p'' + \omega_0^2 x_p = f_0\cos(\omega t)$:
     $$A(\omega_0^2 - \omega^2)\cos(\omega t) + B(\omega_0^2 - \omega^2)\operatorname{sen}(\omega t) = f_0\cos(\omega t)$$
   - Como $\omega_0^2 - \omega^2 \neq 0$, resulta $A = \dfrac{f_0}{\omega_0^2 - \omega^2}$ y $B = 0$.
   - Solución general:
     $$x(t) = c_1\cos(\omega_0 t) + c_2\operatorname{sen}(\omega_0 t) + \frac{f_0}{\omega_0^2 - \omega^2}\cos(\omega t)$$
   - Aplicando $x(0) = 0$: $c_1 + \dfrac{f_0}{\omega_0^2 - \omega^2} = 0 \implies c_1 = -\dfrac{f_0}{\omega_0^2 - \omega^2}$.
   - Aplicando $x'(0) = 0$: $c_2\omega_0 = 0 \implies c_2 = 0$.
   - **Solución del PVI ($\omega \neq \omega_0$):**
     $$x(t) = \frac{F_0}{m(\omega_0^2 - \omega^2)}\bigl(\cos\omega t - \cos\omega_0 t\bigr)$$

4. **Subcaso (ii) $\omega = \omega_0$ (resonancia pura — duplicidad):**
   - Como $\cos(\omega_0 t)$ aparece en $x_c$, multiplicamos la propuesta por $t$:
     $$x_p(t) = t\bigl(A\cos\omega_0 t + B\operatorname{sen}\omega_0 t\bigr)$$
   - Derivadas paso a paso:
     $$\begin{aligned}
     x_p' &= (A\cos\omega_0 t + B\operatorname{sen}\omega_0 t) + t(-A\omega_0\operatorname{sen}\omega_0 t + B\omega_0\cos\omega_0 t) \\
     x_p'' &= 2(-A\omega_0\operatorname{sen}\omega_0 t + B\omega_0\cos\omega_0 t) - \omega_0^2 t(A\cos\omega_0 t + B\operatorname{sen}\omega_0 t)
     \end{aligned}$$
   - Sustituimos en $x_p'' + \omega_0^2 x_p = f_0\cos(\omega_0 t)$ (el término con $t$ se cancela exactamente):
     $$-2A\omega_0\operatorname{sen}(\omega_0 t) + 2B\omega_0\cos(\omega_0 t) = f_0\cos(\omega_0 t)$$
   - Igualando coeficientes: $A = 0$ y $B = \dfrac{f_0}{2\omega_0}$.
   - Solución general: $x(t) = c_1\cos(\omega_0 t) + c_2\operatorname{sen}(\omega_0 t) + \dfrac{f_0}{2\omega_0}\,t\,\operatorname{sen}(\omega_0 t)$.
   - Aplicando $x(0) = 0 \implies c_1 = 0$; aplicando $x'(0) = 0 \implies c_2\omega_0 + 0 = 0 \implies c_2 = 0$.
   - **Solución en resonancia pura ($\omega = \omega_0$):**
     $$x(t) = \frac{F_0}{2m\omega_0}\,t\,\operatorname{sen}(\omega_0 t)$$
   - *(Confirmación por L'Hôpital: $\lim_{\omega\to\omega_0} \frac{f_0(\cos\omega t - \cos\omega_0 t)}{\omega_0^2 - \omega^2} = \lim_{\omega\to\omega_0} \frac{-f_0 t\operatorname{sen}(\omega t)}{-2\omega} = \frac{f_0}{2\omega_0}t\operatorname{sen}(\omega_0 t)$. ✓)*

**Parte B — Condición de sobreamortiguamiento en el circuito $LRC$:**

1. **Condición general de sobreamortiguamiento** ([Fórmula](#form-u2-circuito-lrc)):
   $$R^2 - \frac{4L}{C} > 0 \implies R > 2\sqrt{\frac{L}{C}} = 2\sqrt{\frac{1}{0{,}005}} = 2\sqrt{200} = 20\sqrt{2} \approx 28{,}28\,\Omega$$
2. **Respuesta libre para $R = 30\,\Omega$ ($> 28{,}28\,\Omega$):**
   $$1\cdot q'' + 30\,q' + 200\,q = 0 \implies r^2 + 30r + 200 = 0 \implies (r + 10)(r + 20) = 0$$
   Raíces reales negativas distintas: $r_1 = -10\text{ s}^{-1}$, $r_2 = -20\text{ s}^{-1}$.
   $$q(t) = c_1 e^{-10t} + c_2 e^{-20t}\;[\mathrm{C}]$$
   *(La carga decae suavemente hacia cero sin oscilar, confirmando el sobreamortiguamiento).*

**Verificación (Python / SymPy):**
SymPy confirmó exactamente las dos ramas de la Parte A, el límite $\omega \to \omega_0$ y las raíces $[-20, -10]$ para el circuito $LRC$ con $L=1, R=30, C=0{,}005$.

**Errores típicos:**
- En resonancia pura, olvidar el factor $t$ en $x_p(t)$ o perder el factor $2$ en el denominador de $\frac{F_0}{2m\omega_0}$.
- En el circuito $LRC$, confundir la condición de sobreamortiguamiento con $R^2 - 4LC > 0$ (olvidando que el término capacitivo es $1/C$, no $C$).

</details>

> 📚 **Fuente:** `3 Ecuacdifsup2 (3).pdf` (pp. 28–30); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 3.8.3–3.8.4 (PDF pp. 190–199 / libro pp. 156–165)
> 📝 **Evaluado en finales:** [Final Dic 2025 — Ej. 3](#final-2025-12-ej3), [Final Feb 2025 (1.°) — Ej. 2](#final-2025-02a-ej2), [Final Dic 2024 — Ej. 3](#final-2024-12-ej3), [Final 27/02/2024 — Ej. 2](#final-2024-02b-ej2), [Final 01/07/2023 — Ej. 3](#final-2023-07a-ej3), [Final 13/12/2022 — Ej. 1](#final-2022-12-ej1), [Anexo A — Ej. 1](#final-anexo-a-ej1), [Anexo B — Ej. 2](#final-anexo-b-ej2)

---

## Autoevaluación rápida — Unidad 2

1. **Si $y_1, y_2$ son dos soluciones de $y'' + a(x)y' + b(x)y = 0$ en $I$ y sabemos que $W(y_1, y_2)(x_0) = 0$ en un único punto $x_0 \in I$, ¿puede $W$ ser distinto de cero en otro punto $x_1 \in I$?**

<details class="solucion">
<summary>Ver respuesta</summary>

**No.** Si $W(x_0) = 0$, como probamos en la demostración del Wronskiano, existe una combinación lineal no trivial $Y = c_1^* y_1 + c_2^* y_2$ con $Y(x_0)=0, Y'(x_0)=0$, que por unicidad del PVI es idénticamente nula en todo $I$. Por lo tanto $\{y_1, y_2\}$ es LD y $W(x) \equiv 0$ en **todo** $I$.

</details>

2. **En $ay'' + by' + cy = e^{kx}$, ¿por qué falla la fórmula $A = \frac{1}{2ak + b}$ si $k$ es raíz de multiplicidad $2$?**

<details class="solucion">
<summary>Ver respuesta</summary>

Porque si $k$ es raíz doble de $P(m) = am^2 + bm + c$, entonces no solo se anula $P(k) = 0$ sino también su derivada $P'(k) = 2ak + b = 0$, haciendo nulo el denominador. En ese caso se debe proponer $y_p = Ax^2 e^{kx}$ (duplicidad doble), resultando $A = \frac{1}{2a}$.

</details>

3. **En un sistema masa-resorte forzado, ¿qué diferencia física y matemática existe entre la solución transitoria $x_c(t)$ y la estacionaria $x_p(t)$ cuando hay amortiguamiento $\beta > 0$?**

<details class="solucion">
<summary>Ver respuesta</summary>

$x_c(t)$ depende de las condiciones iniciales y contiene el factor decreciente $e^{-\lambda t}$ ($\lambda > 0$), por lo que es **no periódica** y tiende a $0$ cuando $t \to \infty$ (transitoria). En cambio, $x_p(t)$ depende solo de la fuerza externa $f(t)$ y domina el movimiento a tiempos largos (estacionaria); si $f(t)$ es periódica, $x_p(t)$ también lo es.

</details>

4. **¿Qué condición sobre $R, L$ y $C$ hace que un circuito $LRC$ en serie pase de subamortiguado a sobreamortiguado?**

<details class="solucion">
<summary>Ver respuesta</summary>

Debe superarse la resistencia crítica $R_{\text{crít}} = 2\sqrt{L/C}$. Cuando $R < 2\sqrt{L/C}$ es subamortiguado (oscila), en $R = 2\sqrt{L/C}$ es críticamente amortiguado y para $R > 2\sqrt{L/C}$ es sobreamortiguado (dos raíces reales negativas distintas, sin oscilación).

</details>
