# Unidad 3 — Transformada de Laplace e Introducción a Transformada $z$

> **Perfil de examen (UCASAL — Ingeniería en Informática): MÁXIMA PRIORIDAD** — presente en el **100% de los finales** (~30–40% del puntaje total).
> **Restricción crítica de mesa:** **NO se permite tabla de Transformada de Laplace** (como máximo, tabla de integrales). Toda esta unidad está construida para dominar de memoria las **9 transformadas básicas** ([Tabla Mínima de Memoria](#form-u3-tabla-memoria)) y **deducir cualquier otra mediante propiedades y demostraciones** (concentra las demostraciones obligatorias **#6 a #11**). La Transformada $z$ se cubre de manera acotada según programa.

---

## 3.1 Definición, linealidad, condiciones de existencia y Tabla Mínima de Memoria {#tema-u3-definicion-existencia-basicas}

**Palabras clave:** transformada de Laplace, integral impropia, linealidad, función continua por tramos, orden exponencial, condición suficiente, tabla mínima de memoria | **Requisitos previos:** [1.3 Métodos de resolución](#tema-u1-metodos-resolucion), [2.2 Homogéneas con coeficientes constantes](#tema-u2-homogeneas-coef-constantes)

### Intuición e importancia ingenieril

En [Unidad 2](#tema-u2-no-homogeneas-coef-indeterminados), resolver una EDO exigía hallar primero $y_c$, luego $y_p$ y finalmente imponer condiciones iniciales, además de limitarse a entradas suaves. La **Transformada de Laplace** opera como un "cambio de coordenadas funcional": lleva un problema diferencial con entradas discontinuas, periódicas o impulsivas desde el **dominio del tiempo $t$** al **dominio algebraico complejo $s$**, donde derivar se convierte en multiplicar por $s$ e integrar en dividir por $s$, absorbiendo automáticamente las condiciones iniciales en $t = 0$.

::: formula {#form-u3-definicion-laplace}
**Definición formal de la Transformada de Laplace**

Sea $f(t)$ una función definida para $t \ge 0$. Su Transformada de Laplace es la función $F(s)$ definida por la integral impropia:
$$\mathcal{L}\{f(t)\} = F(s) = \int_0^{\infty} e^{-st}\,f(t)\,dt = \lim_{b \to \infty} \int_0^{b} e^{-st}\,f(t)\,dt$$
siempre y cuando dicho límite exista y sea finito.

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $f(t)$ | Señal o función en el dominio temporal | $t \in [0, \infty)$ | Solo importa su comportamiento para $t \ge 0$ |
| $s$ | Parámetro de frecuencia compleja | $s \in \mathbb{R}$ (o $\mathbb{C}$), $\mathrm{s}^{-1}$ | Restringido al semiplano donde la integral converge |
| $e^{-st}$ | Núcleo (kernel) de transformación | Adimensional | Amortigua $f(t)$ cuando $s$ es suficientemente grande |
| $F(s)$ | Imagen o transformada de Laplace | $\mathcal{L}\{f(t)\}$ | Convención: minúscula en $t$, mayúscula en $s$ |

- **Hipótesis / Validez:** Por tratarse de una integral impropia de límite superior infinito, siempre debe verificarse el dominio de convergencia en $s$.
:::

### Propiedad de linealidad *(Demostración obligatoria #11 — parte)*

Si $\mathcal{L}\{f(t)\} = F(s)$ y $\mathcal{L}\{g(t)\} = G(s)$ existen para $s > c$, y $\alpha, \beta \in \mathbb{R}$ son constantes:
$$\mathcal{L}\bigl\{\alpha f(t) + \beta g(t)\bigr\} = \alpha\,\mathcal{L}\{f(t)\} + \beta\,\mathcal{L}\{g(t)\} = \alpha F(s) + \beta G(s)$$

**Demostración ("Hoja en blanco"):**
Partimos de la [definición](#form-u3-definicion-laplace) y aplicamos sucesivamente la linealidad de la integral definida y del límite (válida porque ambos límites individuales existen y son finitos para $s > c$):
$$\begin{aligned}
\mathcal{L}\{\alpha f(t) + \beta g(t)\}
&= \lim_{b \to \infty} \int_0^b e^{-st}\bigl[\alpha f(t) + \beta g(t)\bigr]\,dt \\
&= \lim_{b \to \infty}\left[\alpha\int_0^b e^{-st}f(t)\,dt + \beta\int_0^b e^{-st}g(t)\,dt\right] \\
&= \alpha\lim_{b \to \infty}\int_0^b e^{-st}f(t)\,dt + \beta\lim_{b \to \infty}\int_0^b e^{-st}g(t)\,dt \\
&= \alpha\,\mathcal{L}\{f(t)\} + \beta\,\mathcal{L}\{g(t)\} \qquad \blacksquare
\end{aligned}$$

> **Guion mental (3 pasos):** (1) Escribir la integral impropia como $\lim_{b\to\infty}\int_0^b$. (2) Distribuir $e^{-st}$ y separar la integral en dos por linealidad. (3) Separar el límite y reconocer $\alpha F(s) + \beta G(s)$.

### Condiciones suficientes para la existencia

- **Función continua por tramos (o por partes) en $[0, \infty)$:** en todo subintervalo finito $[0, b]$ tiene a lo sumo un número **finito** de discontinuidades, y en cada una existen y son finitos los límites laterales izquierdo y derecho (discontinuidades de salto finito).
- **Función de orden exponencial $c$:** existen constantes reales $c \in \mathbb{R}$, $M > 0$ y $T > 0$ tales que:
  $$\lvert f(t) \rvert \le M\,e^{ct} \qquad \text{para todo } t > T$$
  *(Cumplen: $1$, $t^n$, $e^{at}$, $\operatorname{sen} kt$, $\cos kt$, $\mathcal{U}(t-a)$. **NO** cumple: $e^{t^2}$, pues $\frac{e^{t^2}}{e^{ct}} = e^{t^2 - ct} \to \infty$ para todo $c \in \mathbb{R}$.)*

::: formula {#form-u3-existencia}
**Teorema — Condiciones suficientes para la existencia de $\mathcal{L}\{f(t)\}$**

Si $f(t)$ es **continua por tramos** en $[0, \infty)$ y de **orden exponencial $c$**, entonces la Transformada de Laplace $\mathcal{L}\{f(t)\} = F(s)$ **existe** para todo $s > c$. Además, cumple el comportamiento asintótico:
$$\lim_{s \to \infty} F(s) = 0$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $c$ | Exponente de cota exponencial | $c \in \mathbb{R}$ | Fija la abscisa de convergencia $s > c$ |
| $M, T$ | Constantes de acotación | $M > 0,\ T > 0$ | $\lvert f(t) \rvert \le Me^{ct}$ para $t > T$ |

- **Hipótesis / Validez:** Las condiciones son **suficientes, pero NO necesarias**. El teorema de comportamiento asintótico ($\lim_{s\to\infty} F(s) = 0$) sirve como chequeo instantáneo: por ejemplo, $F(s) = s$ o $F(s) = \frac{s^2 - 1}{s^2 + 1}$ NO pueden ser transformadas de funciones continuas por tramos de orden exponencial.
:::

> ⚠️ **Trampa de examen (V/F clásico — Final 25/07/2023, Ej. 4.i):**
> *"Si $f$ no es continua por tramos en $[0, \infty)$, entonces $\mathcal{L}\{f(t)\}$ no existe."* $\to$ **FALSO.**
> La continuidad por tramos y el orden exponencial son condiciones **suficientes, NO necesarias**. **Contraejemplo clásico:** $f(t) = t^{-1/2}$ tiene una discontinuidad infinita en $t = 0^+$ (no es continua por tramos en $[0, \infty)$), pero la integral impropia converge y su transformada **sí existe**: $\mathcal{L}\{t^{-1/2}\} = \sqrt{\pi/s}$ para todo $s > 0$ (ver [Figura 3.1b](#fig-u3-01)).

![Orden exponencial y contraejemplo de condición suficiente en Laplace](../assets/u03_fig01_existencia_orden_exponencial.svg){#fig-u3-01}
*Figura 3.1 — (a) Una función continua por tramos acotada entre $\pm Me^{ct}$ es de orden exponencial $c$ (su transformada converge para $s > c$), mientras que $g(t) = e^{0{,}52t^2}$ sobrepasa toda exponencial. (b) Contraejemplo de condición suficiente: $f(t) = t^{-1/2}$ diverge en $t = 0^+$, pero el área bajo $e^{-st}t^{-1/2}$ es finita para todo $s > 0$.*

### Tabla Mínima de Memoria (imprescindible sin tabla en el final)

Como en el final UCASAL **no se permite tabla de Transformada de Laplace**, basta memorizar estas **9 filas** y dominar las propiedades de las secciones [3.2](#tema-u3-inversa-derivadas-edo)–[3.5](#tema-u3-periodicas-dirac):

::: formula {#form-u3-tabla-memoria}
**Tabla Mínima de Memoria — Transformadas Básicas de Laplace**

| Función $f(t)$ | Transformada $F(s) = \mathcal{L}\{f(t)\}$ | Dominio de $s$ | Deducción rápida / regla de memoria |
| --- | --- | --- | --- |
| $1$ | $\dfrac{1}{s}$ | $s > 0$ | $\int_0^\infty e^{-st}\,dt = \left[-\frac{e^{-st}}{s}\right]_0^\infty$ |
| $t^n$ ($n = 0,1,2,\dots$) | $\dfrac{n!}{s^{n+1}}$ | $s > 0$ | Integración por partes reiterada: $\mathcal{L}\{t^n\} = \frac{n}{s}\mathcal{L}\{t^{n-1}\}$ |
| $e^{at}$ | $\dfrac{1}{s - a}$ | $s > a$ | $\int_0^\infty e^{-(s-a)t}\,dt = \frac{1}{s-a}$ |
| $\operatorname{sen}(kt)$ | $\dfrac{k}{s^2 + k^2}$ | $s > 0$ | **S**eno $\to$ **c**onstante $k$ arriba, signo **$+$** abajo |
| $\cos(kt)$ | $\dfrac{s}{s^2 + k^2}$ | $s > 0$ | **C**oseno $\to$ **$s$** arriba, signo **$+$** abajo |
| $\operatorname{senh}(kt)$ | $\dfrac{k}{s^2 - k^2}$ | $s > \lvert k \rvert$ | Linealidad sobre $\frac{e^{kt} - e^{-kt}}{2}$ (signo **$-$** abajo) |
| $\cosh(kt)$ | $\dfrac{s}{s^2 - k^2}$ | $s > \lvert k \rvert$ | Linealidad sobre $\frac{e^{kt} + e^{-kt}}{2}$ (signo **$-$** abajo) |
| $\mathcal{U}(t - a)$ ($a \ge 0$) | $\dfrac{e^{-as}}{s}$ | $s > 0$ | $\int_a^\infty e^{-st}\,dt$ (demostrada en [Tema 3.3](#form-u3-escalon)) |
| $\delta(t - t_0)$ ($t_0 \ge 0$) | $e^{-st_0}$ | todo $s$ | Límite de pulso rectangular (demostrada en [Tema 3.5](#form-u3-dirac)); si $t_0=0 \to 1$ |

- **Hipótesis / Validez:** Para reconstruir $\operatorname{sen}(kt)$ y $\cos(kt)$ sin tabla si falla la memoria: integrar por partes dos veces $\int_0^\infty e^{-st}\operatorname{sen}(kt)\,dt = \frac{k}{s}\int_0^\infty e^{-st}\cos(kt)\,dt = \frac{k}{s^2} - \frac{k^2}{s^2}\mathcal{L}\{\operatorname{sen} kt\}$ y despejar $\mathcal{L}\{\operatorname{sen} kt\} = \frac{k}{s^2+k^2}$.
:::

**Deducción rápida de $\operatorname{senh}(kt)$ y $\cosh(kt)$ por linealidad:**
$$\mathcal{L}\{\cosh(kt)\} = \frac{1}{2}\bigl(\mathcal{L}\{e^{kt}\} + \mathcal{L}\{e^{-kt}\}\bigr) = \frac{1}{2}\!\left(\frac{1}{s - k} + \frac{1}{s + k}\right) = \frac{1}{2}\cdot\frac{(s + k) + (s - k)}{s^2 - k^2} = \frac{s}{s^2 - k^2}$$
$$\mathcal{L}\{\operatorname{senh}(kt)\} = \frac{1}{2}\bigl(\mathcal{L}\{e^{kt}\} - \mathcal{L}\{e^{-kt}\}\bigr) = \frac{1}{2}\!\left(\frac{1}{s - k} - \frac{1}{s + k}\right) = \frac{1}{2}\cdot\frac{(s + k) - (s - k)}{s^2 - k^2} = \frac{k}{s^2 - k^2}$$

### Ejercicio 3.1 — Transformadas mediante linealidad y propiedades básicas (Final Dic 2024 Ej. 4.a y Final Dic 2025 Ej. 4.a.1) {#ej-u3-01}

**Enunciado:**
- **Parte A (Final Dic 2024, Ej. 4.a):** Sabiendo que $\cosh(bt) = \frac{e^{bt} + e^{-bt}}{2}$, determine aplicando propiedades $\mathcal{L}\bigl\{-e^{at}\cosh(bt)\bigr\}$.
- **Parte B (Final Dic 2025, Ej. 4.a.1):** Explique qué teoremas o propiedades se aplican para resolver $\mathcal{L}\bigl\{t\,e^{-2t}\cos(2t)\bigr\}$ y obtenga el resultado exacto.

**Datos:** $a, b \in \mathbb{R}$ en Parte A; en Parte B, producto de $t$, exponencial $e^{-2t}$ y $\cos(2t)$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Parte A — $\mathcal{L}\{-e^{at}\cosh(bt)\}$:**

1. Sustituimos la identidad hiperbólica y distribuimos $-e^{at}$:
   $$-e^{at}\cosh(bt) = -e^{at}\cdot\frac{e^{bt} + e^{-bt}}{2} = -\frac{1}{2}e^{(a + b)t} - \frac{1}{2}e^{(a - b)t}$$
2. Aplicamos **linealidad** y la transformada básica $\mathcal{L}\{e^{ct}\} = \frac{1}{s - c}$ ($s > c$):
   $$\mathcal{L}\bigl\{-e^{at}\cosh(bt)\bigr\} = -\frac{1}{2}\cdot\frac{1}{s - (a + b)} - \frac{1}{2}\cdot\frac{1}{s - (a - b)}$$
3. Llevamos a denominador común (usando diferencia de cuadrados $(s - a - b)(s - a + b) = (s - a)^2 - b^2$):
   $$\mathcal{L}\bigl\{-e^{at}\cosh(bt)\bigr\} = -\frac{1}{2}\cdot\frac{(s - a + b) + (s - a - b)}{(s - a)^2 - b^2} = -\frac{1}{2}\cdot\frac{2(s - a)}{(s - a)^2 - b^2} = -\frac{s - a}{(s - a)^2 - b^2}$$
   **Dominio de validez:** $s > a + \lvert b \rvert$ (para que simultáneamente $s > a + b$ y $s > a - b$).
   *(Chequeo alternativo: aplicando el [1.° Teorema de Traslación](#form-u3-primer-traslacion) sobre $-\cosh(bt)$, obtenemos $-\left.\frac{s}{s^2 - b^2}\right|_{s \to s-a} = -\frac{s-a}{(s-a)^2 - b^2}$. ✓)*

**Parte B — $\mathcal{L}\{t\,e^{-2t}\cos(2t)\}$:**

1. **Teoremas que se aplican (en orden lógico):**
   - **Transformada básica:** $\mathcal{L}\{\cos(2t)\} = \dfrac{s}{s^2 + 4}$ ($s > 0$).
   - **Derivada de una transformada** ([Fórmula](#form-u3-derivada-s)): multiplicar por $t$ equivale a $-\dfrac{d}{ds}$.
   - **Primer Teorema de Traslación** ([Fórmula](#form-u3-primer-traslacion)): multiplicar por $e^{-2t}$ desplaza $s \to s + 2$.
2. **Cálculo paso a paso:**
   - Primero $\mathcal{L}\{t\cos(2t)\}$:
     $$\mathcal{L}\{t\cos(2t)\} = -\frac{d}{ds}\!\left(\frac{s}{s^2 + 4}\right) = -\frac{1\cdot(s^2 + 4) - s\cdot(2s)}{(s^2 + 4)^2} = -\frac{4 - s^2}{(s^2 + 4)^2} = \frac{s^2 - 4}{(s^2 + 4)^2}$$
   - Luego aplicamos el desplazamiento $s \to s + 2$ (por el factor $e^{-2t}$):
     $$\mathcal{L}\{t\,e^{-2t}\cos(2t)\} = \left.\frac{s^2 - 4}{(s^2 + 4)^2}\right|_{s \to s + 2} = \frac{(s + 2)^2 - 4}{\bigl((s + 2)^2 + 4\bigr)^2} = \frac{s^2 + 4s + 4 - 4}{(s^2 + 4s + 8)^2} = \frac{s(s + 4)}{(s^2 + 4s + 8)^2}$$
     válida para $s > -2$.

**Verificación (Python / SymPy):**
- Parte A: `laplace_transform(-exp(a*t)*cosh(b*t), t, s)` devolvió `-(s - a)/((s - a - b)*(s - a + b))`. ✓
- Parte B: `laplace_transform(t*exp(-2*t)*cos(2*t), t, s)` devolvió `s*(s + 4)/(s**2 + 4*s + 8)**2`. ✓

**Errores típicos:**
- En la Parte A, olvidar el signo menos impreso delante de $e^{at}$ o no restringir el dominio a $s > a + \lvert b \rvert$.
- En la Parte B, derivar *después* de desplazar con un signo incorrecto o equivocar el signo de la regla del cociente (olvidar el menos de $-\frac{d}{ds}$).

</details>

> 📚 **Fuente:** `A Transformada de Laplace-1.pdf` (pp. 1–21); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 4.1 (PDF pp. 228–232 / libro pp. 194–198); `TP4-CA-22.pdf` (pp. 1–2)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 3](#final-2026-12-ej3), [Final Feb 2026 — Ej. 3](#final-2026-02-ej3), [Final Dic 2025 — Ej. 4](#final-2025-12-ej4), [Final Feb 2025 (2.°) — Ej. 3](#final-2025-02b-ej3), [Final Dic 2024 — Ej. 4](#final-2024-12-ej4), [Final 27/02/2024 — Ej. 3](#final-2024-02b-ej3), [Final 25/07/2023 — Ej. 3](#final-2023-07b-ej3), [Final 25/07/2023 — Ej. 4](#final-2023-07b-ej4), [Final 13/12/2022 — Ej. 3](#final-2022-12-ej3), [Final 22/02/2022 — Ej. 2](#final-2022-02-ej2), [Final 29/06/2021 — Ej. 3](#final-2021-06-ej3)

---

## 3.2 Transformada inversa, transformada de derivadas y resolución de EDO lineales {#tema-u3-inversa-derivadas-edo}

**Palabras clave:** transformada inversa, fracciones parciales, fracciones impropias, transformada de derivadas, resolución de PVI por Laplace | **Requisitos previos:** [3.1 Definición y tabla mínima](#tema-u3-definicion-existencia-basicas)

### Transformada inversa y técnicas algebraicas sin tabla

Si $\mathcal{L}\{f(t)\} = F(s)$, entonces decimos que $f(t)$ es una **transformada inversa de Laplace** de $F(s)$ y escribimos $\mathcal{L}^{-1}\{F(s)\} = f(t)$. El operador $\mathcal{L}^{-1}$ también es **lineal**:
$$\mathcal{L}^{-1}\{\alpha F(s) + \beta G(s)\} = \alpha\,\mathcal{L}^{-1}\{F(s)\} + \beta\,\mathcal{L}^{-1}\{G(s)\}$$

**Herramientas algebraicas para volver a la Tabla Mínima de Memoria:**
1. **Ajuste de constantes:** multiplicar y dividir por $k$ o $n!$ (ej.: $\frac{1}{s^2+9} = \frac{1}{3}\cdot\frac{3}{s^2+9} \to \frac{1}{3}\operatorname{sen} 3t$).
2. **Completar cuadrados:** en cuadráticos irreducibles $s^2 + bs + c = \left(s + \frac{b}{2}\right)^2 + \left(c - \frac{b^2}{4}\right)$ para preparar el 1.° Teorema de Traslación.
3. **Fracciones parciales:** cuando $\deg(\text{numerador}) < \deg(\text{denominador})$, descomponer según factores lineales distintos, repetidos o cuadráticos irreducibles.

> ⚠️ **Trampa de examen (Fracciones impropias — Final Dic 2025 4.a.2 y Final Feb 2022 Ej. 3):**
> Si $\deg(\text{numerador}) \ge \deg(\text{denominador})$, entonces $\lim_{s\to\infty} F(s) \neq 0$ y **NO** se puede aplicar fracciones parciales directamente. Se debe efectuar **división polinómica previa**:
> $$\frac{s^2 - 1}{s^2 + 1} = \frac{(s^2 + 1) - 2}{s^2 + 1} = 1 - \frac{2}{s^2 + 1}$$
> Recordando que $\mathcal{L}^{-1}\{1\} = \delta(t)$ ([Tema 3.5](#form-u3-dirac)), resulta $\mathcal{L}^{-1}\left\{\frac{s^2-1}{s^2+1}\right\} = \delta(t) - 2\operatorname{sen} t$.

### Transformada de derivadas

::: formula {#form-u3-derivadas}
**Teorema de la Transformada de Derivadas**

Si $f, f', \dots, f^{(n-1)}$ son continuas en $[0, \infty)$ y de orden exponencial, y $f^{(n)}$ es continua por tramos en $[0, \infty)$, entonces:
$$\mathcal{L}\bigl\{f^{(n)}(t)\bigr\} = s^n F(s) - s^{n-1}f(0) - s^{n-2}f'(0) - \cdots - s\,f^{(n-2)}(0) - f^{(n-1)}(0)$$

Casos más usados en exámenes:
$$\begin{aligned}
\mathcal{L}\{f'(t)\} &= s\,F(s) - f(0) \\
\mathcal{L}\{f''(t)\} &= s^2\,F(s) - s\,f(0) - f'(0) \\
\mathcal{L}\{f'''(t)\} &= s^3\,F(s) - s^2\,f(0) - s\,f'(0) - f''(0)
\end{aligned}$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $F(s)$ | $\mathcal{L}\{f(t)\}$ | Dominio $s$ | $s > c$ (cota exponencial) |
| $f(0), f'(0), \dots$ | Condiciones iniciales en $t = 0$ (o $0^+$) | Valores reales conocidos | Exige condiciones **en el origen $t = 0$** |
| $n$ | Orden de la derivada | Entero $n \ge 1$ | El polinomio en $s$ decrece de $s^n$ a $s^0$ |

- **Hipótesis / Validez:** **Deducción rápida para $n = 1$ (por partes):** con $u = e^{-st}$ ($du = -se^{-st}\,dt$) y $dv = f'(t)\,dt$ ($v = f(t)$), resulta $\int_0^\infty e^{-st}f'(t)\,dt = \bigl[e^{-st}f(t)\bigr]_0^\infty + s\int_0^\infty e^{-st}f(t)\,dt = -f(0) + sF(s)$ (el límite en $\infty$ es $0$ por orden exponencial). Aplicando la misma regla a $f'$ se obtiene $n=2$, y por inducción el orden $n$.
:::

### Procedimiento general para resolver EDO lineales con coeficientes constantes por Laplace

Para un PVI lineal $a_n y^{(n)} + \dots + a_1 y' + a_0 y = g(t)$ con $y(0), y'(0), \dots, y^{(n-1)}(0)$ conocidos (ver [Figura 3.2](#fig-u3-02)):
1. **Transformar ambos miembros:** aplicar $\mathcal{L}\{\cdot\}$ por linealidad y usar la [Fórmula](#form-u3-derivadas), sustituyendo inmediatamente los valores numéricos de las condiciones iniciales en $t = 0$.
2. **Despejar $Y(s)$ algebraicamente:** agrupar todos los términos con $Y(s)$ como $P(s)Y(s) = Q(s) + G(s)$, donde $P(s) = a_n s^n + \dots + a_0$ es el polinomio característico y $Q(s)$ reúne las condiciones iniciales. Despejar $Y(s) = \frac{Q(s) + G(s)}{P(s)}$.
3. **Descomponer $Y(s)$:** aplicar división polinómica (si es impropia), completar cuadrados, fracciones parciales o identificar productos para convolución/traslación.
4. **Antitransformar:** aplicar $\mathcal{L}^{-1}\{\cdot\}$ término a término para obtener directamente la **solución particular $y(t)$** del PVI (sin constantes arbitrarias).

![Diagrama de flujo del método de Laplace para resolver un PVI lineal](../assets/u03_fig02_flujo_laplace_edo.svg){#fig-u3-02}
*Figura 3.2 — Esquema operativo del método de la Transformada de Laplace para resolver un PVI lineal con coeficientes constantes: el operador $\mathcal{L}$ traslada el problema al dominio algebraico $s$ absorbiendo las condiciones iniciales, y $\mathcal{L}^{-1}$ devuelve la solución particular $y(t)$.*

### Ejercicio 3.2 — PVI por Laplace (Final 01/12/2026 Ej. 3.b) y antitransformada de fracción impropia (Final Dic 2025 / Feb 2022) {#ej-u3-02}

**Enunciado:**
- **Parte A (Final 01/12/2026, Ej. 3.b):** Use la Transformada de Laplace para resolver $y'' + 2y' + y = e^{-t}$, con $y(0) = 0$ e $y'(0) = 1$.
- **Parte B (Final Feb 2022 Ej. 3 y Final Dic 2025 Ej. 4.a.2):** Obtenga detalladamente $\mathcal{L}^{-1}\!\left\{\dfrac{s^2 - 1}{s^2 + 1}\right\}$ y $\mathcal{L}^{-1}\!\left\{\dfrac{s^2 - 1}{s^2 + 1}\,e^{-s}\right\}$.

**Datos:** Parte A: $y(0) = 0$, $y'(0) = 1$. Parte B: función racional impropia ($\deg N = \deg D = 2$).

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Parte A — PVI $y'' + 2y' + y = e^{-t},\ y(0)=0,\ y'(0)=1$:**

1. **Aplicar $\mathcal{L}\{\cdot\}$ a toda la EDO:**
   $$\bigl[s^2 Y(s) - s\,y(0) - y'(0)\bigr] + 2\bigl[s\,Y(s) - y(0)\bigr] + Y(s) = \mathcal{L}\{e^{-t}\}$$
2. **Sustituir $y(0) = 0$, $y'(0) = 1$ y $\mathcal{L}\{e^{-t}\} = \dfrac{1}{s + 1}$:**
   $$(s^2 Y(s) - 1) + 2s Y(s) + Y(s) = \frac{1}{s + 1}$$
3. **Agrupar y despejar $Y(s)$:**
   $$(s^2 + 2s + 1)Y(s) = 1 + \frac{1}{s + 1} \implies (s + 1)^2 Y(s) = 1 + \frac{1}{s + 1}$$
   $$Y(s) = \frac{1}{(s + 1)^2} + \frac{1}{(s + 1)^3}$$
4. **Antitransformar usando el [1.° Teorema de Traslación](#form-u3-primer-traslacion) ($a = -1$) y $\mathcal{L}\{t^n\} = \frac{n!}{s^{n+1}}$:**
   - $\mathcal{L}^{-1}\!\left\{\dfrac{1}{(s+1)^2}\right\} = e^{-t}\,\mathcal{L}^{-1}\!\left\{\dfrac{1!}{s^2}\right\} = t\,e^{-t}$.
   - $\mathcal{L}^{-1}\!\left\{\dfrac{1}{(s+1)^3}\right\} = \dfrac{1}{2!}\,e^{-t}\,\mathcal{L}^{-1}\!\left\{\dfrac{2!}{s^3}\right\} = \dfrac{1}{2}\,t^2\,e^{-t}$.
5. **Solución del PVI:**
   $$y(t) = t\,e^{-t} + \frac{1}{2}\,t^2\,e^{-t} = \frac{t(t + 2)}{2}\,e^{-t}$$

**Parte B — Fracciones impropias:**

1. **División polinómica (cociente $1$, resto $-2$):**
   $$\frac{s^2 - 1}{s^2 + 1} = \frac{(s^2 + 1) - 2}{s^2 + 1} = 1 - \frac{2}{s^2 + 1}$$
2. **Primera antitransformada (Final 22/02/2022, Ej. 3):**
   Por linealidad, $\mathcal{L}^{-1}\{1\} = \delta(t)$ y $\mathcal{L}^{-1}\!\left\{\frac{1}{s^2+1}\right\} = \operatorname{sen} t$:
   $$\mathcal{L}^{-1}\!\left\{\frac{s^2 - 1}{s^2 + 1}\right\} = \mathcal{L}^{-1}\{1\} - 2\,\mathcal{L}^{-1}\!\left\{\frac{1}{s^2 + 1}\right\} = \delta(t) - 2\operatorname{sen} t$$
3. **Segunda antitransformada con retardo $e^{-s}$ (Final Dic 2025, Ej. 4.a.2):**
   Aplicando linealidad, la transformada del impulso desplazado $\mathcal{L}^{-1}\{e^{-s}\} = \delta(t - 1)$ y el [2.° Teorema de Traslación](#form-u3-segundo-traslacion) con $a = 1$:
   $$\mathcal{L}^{-1}\!\left\{\frac{s^2 - 1}{s^2 + 1}\,e^{-s}\right\} = \mathcal{L}^{-1}\{e^{-s}\} - 2\,\mathcal{L}^{-1}\!\left\{\frac{e^{-s}}{s^2 + 1}\right\} = \delta(t - 1) - 2\operatorname{sen}(t - 1)\,\mathcal{U}(t - 1)$$

**Verificación (Python / SymPy):**
- Parte A: `dsolve` devolvió `t*(t + 2)*exp(-t)/2`. Además $y(0)=0$, $y'(0)=1$ y $y''+2y'+y=e^{-t}$. ✓
- Parte B: `apart((s**2 - 1)/(s**2 + 1), s)` devolvió `1 - 2/(s**2 + 1)`. ✓

**Errores típicos:**
- En la Parte A, olvidar el factor $\frac{1}{2!}$ al antitransformar $\frac{1}{(s+1)^3}$ (escribir $t^2 e^{-t}$ en vez de $\frac{1}{2}t^2 e^{-t}$).
- En la Parte B, omitir el término impulsivo $\delta(t)$ o $\delta(t-1)$ al ignorar que la fracción es impropia, o no desplazar el argumento de $\operatorname{sen}$ a $(t - 1)$.

</details>

> 📚 **Fuente:** `A Transformada de Laplace-1.pdf` (pp. 22–36); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 4.2 (PDF pp. 233–240 / libro pp. 199–206); `TP4-CA-22.pdf` (pp. 2–3)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 3](#final-2026-12-ej3), [Final Feb 2026 — Ej. 4](#final-2026-02-ej4), [Final Dic 2025 — Ej. 4](#final-2025-12-ej4), [Final Feb 2025 (2.°) — Ej. 3](#final-2025-02b-ej3), [Final 27/02/2024 — Ej. 4](#final-2024-02b-ej4), [Final 06/02/2024 — Ej. 3](#final-2024-02a-ej3), [Final 06/02/2024 — Ej. 4](#final-2024-02a-ej4), [Final Nov 2023 — Ej. 4](#final-2023-11-ej4), [Final 25/07/2023 — Ej. 3](#final-2023-07b-ej3), [Final 22/02/2022 — Ej. 3](#final-2022-02-ej3), [Anexo A — Ej. 3](#final-anexo-a-ej3)

---

## 3.3 Teoremas de traslación, función escalón unitario y cambio de escala {#tema-u3-traslacion-escalon-escala}

**Palabras clave:** primer teorema de traslación, segundo teorema de traslación, función escalón unitario, Heaviside, cambio de escala en tiempo, cambio de escala en frecuencia | **Requisitos previos:** [3.1 Definición y tabla mínima](#tema-u3-definicion-existencia-basicas), [3.2 Transformada inversa y derivadas](#tema-u3-inversa-derivadas-edo)

### 1. Primer Teorema de Traslación (en el eje $s$) *(Demostración obligatoria #10 — parte 1)*

::: formula {#form-u3-primer-traslacion}
**Primer Teorema de Traslación (traslación en el eje $s$)**

Si $\mathcal{L}\{f(t)\} = F(s)$ para $s > c$ y $a \in \mathbb{R}$:
$$\mathcal{L}\bigl\{e^{at} f(t)\bigr\} = F(s - a) = \left.\mathcal{L}\{f(t)\}\right|_{s \to s - a} \qquad (s > c + a)$$
**Forma inversa:** $\mathcal{L}^{-1}\bigl\{F(s - a)\bigr\} = \mathcal{L}^{-1}\bigl\{\left.F(s)\right|_{s \to s - a}\bigr\} = e^{at} f(t)$.

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $a$ | Tasa de crecimiento/decaimiento exponencial | $a \in \mathbb{R}$ | Desplaza el eje $s$ en $+a$ ($s \to s - a$) |
| $F(s - a)$ | Transformada de $f$ evaluada en $s - a$ | $s > c + a$ | Si aparece $s + 2$, entonces $a = -2$ |

- **Hipótesis / Validez:** $f$ debe admitir transformada de Laplace $F(s)$ para $s > c$.
:::

**Demostración ("Hoja en blanco"):**
Por la [definición de Laplace](#form-u3-definicion-laplace) y producto de potencias de igual base ($e^{-st}e^{at} = e^{-(s-a)t}$):
$$\mathcal{L}\{e^{at} f(t)\} = \int_0^{\infty} e^{-st}\,e^{at}\,f(t)\,dt = \int_0^{\infty} e^{-(s - a)t}\,f(t)\,dt = F(s - a)$$
válida siempre que $s - a > c \iff s > c + a$. $\qquad \blacksquare$

> **Guion mental (3 pasos):** (1) Escribir $\int_0^\infty e^{-st}e^{at}f(t)\,dt$. (2) Agrupar exponentes $e^{-(s-a)t}$. (3) Reconocer exactamente la definición de $F$ evaluada en $s - a$ ($s > c + a$).

### 2. Función escalón unitario (Heaviside) *(Demostración obligatoria #8)*

La **función escalón unitario** $\mathcal{U}(t - a)$ (con $a \ge 0$) actúa como un "interruptor ideal" que vale $0$ antes de $t = a$ y se enciende a $1$ a partir de $t = a$:
$$\mathcal{U}(t - a) = \begin{cases} 0, & 0 \le t < a \\ 1, & t \ge a \end{cases}$$

::: formula {#form-u3-escalon}
**Transformada de la función escalón unitario**

$$\mathcal{L}\bigl\{\mathcal{U}(t - a)\bigr\} = \frac{e^{-as}}{s} \qquad (a \ge 0,\; s > 0)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $a$ | Instante de encendido del escalón | $a \ge 0$ [s] | Si $a = 0$, $\mathcal{L}\{\mathcal{U}(t)\} = 1/s$ |
| $\mathcal{U}(t - a)$ | Escalón unitario de Heaviside | Adimensional ($\in \{0, 1\}$) | Discontinuidad de salto $+1$ en $t = a$ |

- **Hipótesis / Validez:** Requiere $s > 0$ para que $\lim_{b\to\infty} e^{-sb} = 0$.
:::

**Demostración ("Hoja en blanco"):**
Partimos la integral impropia en $t = a$:
$$\begin{aligned}
\mathcal{L}\{\mathcal{U}(t - a)\}
&= \int_0^a e^{-st}\cdot 0\,dt + \int_a^{\infty} e^{-st}\cdot 1\,dt \\
&= \lim_{b \to \infty} \int_a^b e^{-st}\,dt = \lim_{b \to \infty}\left[-\frac{e^{-st}}{s}\right]_a^b \\
&= \lim_{b \to \infty}\left(-\frac{e^{-sb}}{s} + \frac{e^{-sa}}{s}\right) = 0 + \frac{e^{-as}}{s} = \frac{e^{-as}}{s} \qquad (s > 0) \qquad \blacksquare
\end{aligned}$$

> **Guion mental (3 pasos):** (1) Escribir la definición por tramos de $\mathcal{U}(t-a)$. (2) Partir $\int_0^\infty = \int_0^a 0 + \int_a^\infty e^{-st}\,dt$. (3) Integrar, evaluar el límite $b\to\infty$ ($s>0 \implies e^{-sb}\to 0$) y obtener $\frac{e^{-as}}{s}$.

#### Las 4 manipulaciones gráficas clásicas con Heaviside (Finales Nov 2023, Feb 2024 y Feb 2025)

| Manipulación | Expresión con escalón | Efecto visual sobre $f(t)$ | Transformada de Laplace |
| --- | --- | --- | --- |
| **(a) Recorte sin desplazamiento** | $f(t)\,\mathcal{U}(t - a)$ | Vale $0$ en $[0, a)$; conserva $f(t)$ en $[a, \infty)$ | $e^{-as}\,\mathcal{L}\{f(t + a)\}$ |
| **(b) Recorte inicial** | $f(t) - f(t)\,\mathcal{U}(t - a)$ | Conserva $f(t)$ en $[0, a)$; se apaga a $0$ en $[a, \infty)$ | $F(s) - e^{-as}\,\mathcal{L}\{f(t + a)\}$ |
| **(c) Desplazamiento + recorte** | $f(t - b)\,\mathcal{U}(t - b)$ | Vale $0$ en $[0, b)$; traslada $f$ entera a $t = b$ | $e^{-bs}\,F(s)$ |
| **(d) Ventana en $[a, b)$** | $f(t)\bigl[\mathcal{U}(t - a) - \mathcal{U}(t - b)\bigr]$ | Solo activa $f(t)$ dentro de $[a, b)$; $0$ fuera | $e^{-as}\mathcal{L}\{f(t+a)\} - e^{-bs}\mathcal{L}\{f(t+b)\}$ |

*(Nota sobre la variante del Final 06/02/2024, Ej. 2.i.f: $f(t - a)\mathcal{U}(t - a) - f(t - a)\mathcal{U}(t - b) = f(t - a)\bigl[\mathcal{U}(t - a) - \mathcal{U}(t - b)\bigr]$ es la función $f$ **desplazada** $a$ unidades a la derecha y recortada en el intervalo $[a, b)$; su transformada es $e^{-as}F(s) - e^{-bs}\mathcal{L}\{f(t + b - a)\}$.)*

![Las cuatro manipulaciones clásicas con función escalón unitario y sus transformadas](../assets/u03_fig03_cuatro_manipulaciones_heaviside.svg){#fig-u3-03}
*Figura 3.3 — Comparación directa de las cuatro manipulaciones gráficas con la función escalón unitario $\mathcal{U}(t - a)$ evaluadas habitualmente en finales UCASAL, junto con su Transformada de Laplace exacta. La línea punteada gris muestra la señal base $f(t)$.*

### 3. Segundo Teorema de Traslación (en el eje $t$, ambas formas) *(Demostración obligatoria #10 — parte 2)*

::: formula {#form-u3-segundo-traslacion}
**Segundo Teorema de Traslación (traslación en el eje $t$ — ambas formas)**

Si $\mathcal{L}\{f(t)\} = F(s)$ y $a > 0$:
$$\textbf{Forma estándar:}\qquad \mathcal{L}\bigl\{f(t - a)\,\mathcal{U}(t - a)\bigr\} = e^{-as}\,F(s)$$
$$\textbf{Forma alternativa:}\qquad \mathcal{L}\bigl\{g(t)\,\mathcal{U}(t - a)\bigr\} = e^{-as}\,\mathcal{L}\bigl\{g(t + a)\bigr\}$$
**Forma inversa:** $\mathcal{L}^{-1}\bigl\{e^{-as}\,F(s)\bigr\} = f(t - a)\,\mathcal{U}(t - a)$, donde $f(t) = \mathcal{L}^{-1}\{F(s)\}$.

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $a$ | Retardo temporal | $a > 0$ [s] | Exige coincidencia con $\mathcal{U}(t - a)$ |
| $f(t-a)\mathcal{U}(t-a)$ | Función desplazada y activada en $a$ | $t \ge 0$ | Vale $0$ en $[0, a)$ |
| $g(t)\mathcal{U}(t-a)$ | Función **sin desplazar** recortada en $a$ | $t \ge 0$ | Se reemplaza $t \to t + a$ dentro de $\mathcal{L}$ |

- **Hipótesis / Validez:** La forma estándar exige que $f$ y $\mathcal{U}$ tengan exactamente el mismo desplazamiento $(t - a)$. Cuando no coinciden (ej. $t^2\mathcal{U}(t-2)$ o $\cos t\,\mathcal{U}(t-\pi)$), la **forma alternativa** evita errores algebraicos.
:::

**Demostración completa de AMBAS formas ("Hoja en blanco"):**

- **Forma estándar:** partimos la integral en $t = a$ (en $[0, a)$ el escalón vale $0$):
  $$\mathcal{L}\{f(t - a)\,\mathcal{U}(t - a)\} = \int_0^a e^{-st}\cdot 0\,dt + \int_a^{\infty} e^{-st}\,f(t - a)\,dt = \int_a^{\infty} e^{-st}\,f(t - a)\,dt$$
  Hacemos el cambio de variable $v = t - a \implies t = v + a,\ dv = dt$. Cuando $t = a \to v = 0$; cuando $t \to \infty \to v \to \infty$:
  $$\int_a^{\infty} e^{-st}\,f(t - a)\,dt = \int_0^{\infty} e^{-s(v + a)}\,f(v)\,dv = e^{-as}\int_0^{\infty} e^{-sv}\,f(v)\,dv = e^{-as}\,\mathcal{L}\{f(t)\} = e^{-as}\,F(s)$$
- **Forma alternativa:** partimos de $g(t)\,\mathcal{U}(t - a)$ y hacemos el mismo cambio $u = t - a \implies t = u + a,\ du = dt$:
  $$\mathcal{L}\{g(t)\,\mathcal{U}(t - a)\} = \int_a^{\infty} e^{-st}\,g(t)\,dt = \int_0^{\infty} e^{-s(u + a)}\,g(u + a)\,du = e^{-as}\int_0^{\infty} e^{-su}\,g(u + a)\,du = e^{-as}\,\mathcal{L}\{g(t + a)\} \qquad \blacksquare$$

> **Guion mental (4 pasos):** (1) Partir $\int_0^\infty$ en $t = a$ (el tramo $[0, a)$ se anula). (2) Sustituir $v = t - a \implies t = v + a,\ dv = dt$, nuevos límites $[0, \infty)$. (3) Factorizar $e^{-as}$ fuera de la integral. (4) Identificar $F(s)$ (forma estándar) o $\mathcal{L}\{g(t+a)\}$ (forma alternativa).

### 4. Propiedades de Cambio de Escala en tiempo y en frecuencia *(Demostración obligatoria #11)*

::: formula {#form-u3-cambio-escala}
**Teorema de Cambio de Escala (tiempo y frecuencia)**

Si $\mathcal{L}\{g(t)\} = G(s)$ (o $\mathcal{L}\{f(t)\} = F(s)$):
$$\textbf{En tiempo ($a > 0$):}\qquad \mathcal{L}\bigl\{g(at)\bigr\} = \frac{1}{a}\,G\!\left(\frac{s}{a}\right)$$
$$\textbf{En frecuencia ($k > 0$):}\qquad \mathcal{L}^{-1}\bigl\{F(ks)\bigr\} = \frac{1}{k}\,f\!\left(\frac{t}{k}\right)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $a$ | Factor de compresión/expansión temporal | $a > 0$ | Comprimir en $t$ expande en $s$ |
| $k$ | Factor de escalamiento frecuencial | $k > 0$ | Equivalente a tomar $a = 1/k$ |

- **Hipótesis / Validez:** Ambas propiedades son estrictamente equivalentes; exigen constante positiva ($a > 0,\ k > 0$) para conservar la orientación de los límites $[0, \infty)$.
:::

**Demostración completa ("Hoja en blanco"):**
- **Escalamiento en tiempo (Final 22/02/2022, Ej. 2.b):**
  $$\mathcal{L}\{g(at)\} = \int_0^{\infty} e^{-st}\,g(at)\,dt$$
  Hacemos el cambio $u = at \implies t = \frac{u}{a},\ dt = \frac{du}{a}$. Como $a > 0$, los límites siguen siendo $u = 0$ y $u \to \infty$:
  $$\mathcal{L}\{g(at)\} = \int_0^{\infty} e^{-s(u/a)}\,g(u)\,\frac{du}{a} = \frac{1}{a}\int_0^{\infty} e^{-\left(\frac{s}{a}\right)u}\,g(u)\,du = \frac{1}{a}\,G\!\left(\frac{s}{a}\right)$$
- **Escalamiento en frecuencia (Final 13/12/2022, Ej. 2.b):**
  Reemplazamos $a = \frac{1}{k}$ ($k > 0$) y $g = f$ en el resultado anterior:
  $$\mathcal{L}\!\left\{f\!\left(\frac{t}{k}\right)\right\} = \frac{1}{1/k}\,F\!\left(\frac{s}{1/k}\right) = k\,F(ks)$$
  Dividiendo por $k$ y aplicando $\mathcal{L}^{-1}$ a ambos miembros:
  $$\mathcal{L}\!\left\{\frac{1}{k}\,f\!\left(\frac{t}{k}\right)\right\} = F(ks) \;\Longrightarrow\; \mathcal{L}^{-1}\bigl\{F(ks)\bigr\} = \frac{1}{k}\,f\!\left(\frac{t}{k}\right) \qquad \blacksquare$$

> **Guion mental (4 pasos):** (1) Escribir $\int_0^\infty e^{-st}g(at)\,dt$. (2) Sustituir $u = at,\ t = u/a,\ dt = du/a$ ($a > 0$ preserva $[0,\infty)$). (3) Sacar $\frac{1}{a}$ y leer $G(s/a)$. (4) Sustituir $a = 1/k$, dividir por $k$ y aplicar $\mathcal{L}^{-1}$.

### Ejercicio 3.3 — Combinación de teoremas de traslación con escalón (Finales Nov 2024, Feb 2022 y Jul 2023) {#ej-u3-03}

**Enunciado:** Calcule detalladamente las siguientes transformadas de Laplace:
- **(a) Final Noviembre 2024, Ej. 3.a:** $\mathcal{L}\bigl\{e^{at}\,f(t - k)\,\mathcal{U}(t - k)\bigr\}$, si $\mathcal{L}\{f(t)\} = F(s)$.
- **(b) Final 22/02/2022, Ej. 3:** $\mathcal{L}\bigl\{3e^{-3t}\,\mathcal{U}(t - 2)\bigr\}$.
- **(c) Final 25/07/2023, Ej. 4.iii:** $\mathcal{L}\bigl\{\operatorname{sen} t\,\mathcal{U}(t - \pi)\bigr\}$.

**Datos:** Aplicar combinación del 1.° y 2.° Teorema de Traslación (ambas formas).

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**(a) $\mathcal{L}\{e^{at} f(t - k)\,\mathcal{U}(t - k)\}$:**
- **Camino 1 (1.° Teorema afuera + 2.° Teorema adentro):**
  El factor $e^{at}$ multiplica a $h(t) = f(t - k)\mathcal{U}(t - k)$, por lo que primero aplicamos el [1.° Teorema](#form-u3-primer-traslacion) ($s \to s - a$):
  $$\mathcal{L}\{e^{at}\,f(t - k)\,\mathcal{U}(t - k)\} = \left.\mathcal{L}\{f(t - k)\,\mathcal{U}(t - k)\}\right|_{s \to s - a}$$
  Por el [2.° Teorema](#form-u3-segundo-traslacion) (forma estándar), $\mathcal{L}\{f(t - k)\mathcal{U}(t - k)\} = e^{-ks}F(s)$. Evaluando en $s \to s - a$:
  $$= \left.e^{-ks}\,F(s)\right|_{s \to s - a} = e^{-k(s - a)}\,F(s - a) = e^{ak}\,e^{-ks}\,F(s - a)$$
- *(Chequeo por Camino 2 — forma alternativa con $g(t) = e^{at}f(t-k)$: $g(t+k) = e^{a(t+k)}f(t) = e^{ak}e^{at}f(t) \implies e^{-ks}\mathcal{L}\{e^{ak}e^{at}f(t)\} = e^{ak}e^{-ks}F(s-a)$. ✓)*

**(b) $\mathcal{L}\{3e^{-3t}\,\mathcal{U}(t - 2)\}$:**
- Usamos la **forma alternativa** del [2.° Teorema](#form-u3-segundo-traslacion) con $g(t) = 3e^{-3t}$ y $a = 2$:
  $$g(t + 2) = 3e^{-3(t + 2)} = 3e^{-6}\,e^{-3t}$$
  $$\mathcal{L}\{3e^{-3t}\,\mathcal{U}(t - 2)\} = e^{-2s}\,\mathcal{L}\{3e^{-6}\,e^{-3t}\} = 3e^{-6}\,e^{-2s}\cdot\frac{1}{s + 3} = \frac{3e^{-2(s + 3)}}{s + 3} \qquad (s > -3)$$

**(c) $\mathcal{L}\{\operatorname{sen} t\,\mathcal{U}(t - \pi)\}$:**
- Usamos la **forma alternativa** con $g(t) = \operatorname{sen} t$ y $a = \pi$:
  $$g(t + \pi) = \operatorname{sen}(t + \pi) = \operatorname{sen} t\cos\pi + \cos t\operatorname{sen}\pi = -\operatorname{sen} t$$
  $$\mathcal{L}\{\operatorname{sen} t\,\mathcal{U}(t - \pi)\} = e^{-\pi s}\,\mathcal{L}\{-\operatorname{sen} t\} = -e^{-\pi s}\cdot\frac{1}{s^2 + 1} = -\frac{e^{-\pi s}}{s^2 + 1} \qquad (s > 0)$$

**Verificación (Python / SymPy):**
SymPy confirmó exactamente `3*exp(-2*s - 6)/(s + 3)` en (b) y `-exp(-pi*s)/(s**2 + 1)` en (c).

**Errores típicos:**
- En (a), desplazar $F(s)$ a $F(s-a)$ pero olvidar desplazar también el exponente $e^{-ks}$ a $e^{-k(s-a)}$ (perdiendo el factor $e^{ak}$).
- En (c), responder $+\frac{e^{-\pi s}}{s^2+1}$ olvidando el cambio de signo $\operatorname{sen}(t + \pi) = -\operatorname{sen} t$.

</details>

> 📚 **Fuente:** `B Transformada de Laplace-2 (2) (1).pdf` (pp. 1–37); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 4.3 (PDF pp. 241–251 / libro pp. 207–217); `TP4-CA-22.pdf` (p. 3)
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 3](#final-2026-12-ej3), [Final Feb 2026 — Ej. 3](#final-2026-02-ej3), [Final Feb 2026 — Ej. 4](#final-2026-02-ej4), [Final Dic 2025 — Ej. 4](#final-2025-12-ej4), [Final Feb 2025 (1.°) — Ej. 3](#final-2025-02a-ej3), [Final Dic 2024 — Ej. 4](#final-2024-12-ej4), [Final Nov 2024 — Ej. 3](#final-2024-11-ej3), [Final Nov 2024 — Ej. 4](#final-2024-11-ej4), [Final 06/02/2024 — Ej. 2](#final-2024-02a-ej2), [Final Nov 2023 — Ej. 2](#final-2023-11-ej2), [Final 25/07/2023 — Ej. 3](#final-2023-07b-ej3), [Final 25/07/2023 — Ej. 4](#final-2023-07b-ej4), [Final 13/12/2022 — Ej. 2](#final-2022-12-ej2), [Final 22/02/2022 — Ej. 2](#final-2022-02-ej2), [Final 22/02/2022 — Ej. 3](#final-2022-02-ej3), [Final 29/06/2021 — Ej. 3](#final-2021-06-ej3), [Anexo A — Ej. 4](#final-anexo-a-ej4), [Anexo B — Ej. 3](#final-anexo-b-ej3)

---

## 3.4 Derivadas de transformadas, convolución, transformada de una integral y Volterra {#tema-u3-derivadas-convolucion-integral}

**Palabras clave:** derivada de una transformada, convolución, falsa distributividad, transformada de una integral, ecuación integral de Volterra, doble camino | **Requisitos previos:** [3.1 Definición y tabla mínima](#tema-u3-definicion-existencia-basicas), [3.3 Teoremas de traslación y escala](#tema-u3-traslacion-escalon-escala)

### 1. Derivadas de una transformada (multiplicación por $t^n$)

::: formula {#form-u3-derivada-s}
**Derivadas de una Transformada de Laplace**

Si $F(s) = \mathcal{L}\{f(t)\}$ y $n = 1, 2, 3, \dots$:
$$\mathcal{L}\bigl\{t^n f(t)\bigr\} = (-1)^n\,\frac{d^n}{ds^n}F(s)$$

- **Deducción rápida ($n = 1$):** $\dfrac{dF}{ds} = \int_0^{\infty} \dfrac{\partial}{\partial s}\bigl(e^{-st}f(t)\bigr)\,dt = -\int_0^{\infty} e^{-st}\,t f(t)\,dt = -\mathcal{L}\{t f(t)\}$.
- **Ejemplo esencial sin tabla:** $\mathcal{L}\{t\operatorname{sen}(kt)\} = -\dfrac{d}{ds}\!\left(\dfrac{k}{s^2+k^2}\right) = \dfrac{2ks}{(s^2+k^2)^2}$.
:::

### 2. Convolución y Teorema de Convolución

Si $f$ y $g$ son continuas por tramos en $[0, \infty)$, su **convolución** $(f * g)(t)$ es la función:
$$(f * g)(t) = \int_0^t f(\tau)\,g(t - \tau)\,d\tau$$
y satisface la propiedad **conmutativa** $(f * g)(t) = (g * f)(t)$.

::: formula {#form-u3-convolucion}
**Teorema de Convolución (directo e inverso)**

Si $f$ y $g$ son continuas por tramos en $[0, \infty)$ y de orden exponencial:
$$\mathcal{L}\{f * g\} = \mathcal{L}\{f(t)\}\,\mathcal{L}\{g(t)\} = F(s)\,G(s)$$
$$\mathcal{L}^{-1}\bigl\{F(s)\,G(s)\bigr\} = (f * g)(t) = \int_0^t f(\tau)\,g(t - \tau)\,d\tau$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $*$ | Producto de convolución | Operación binaria conmutativa | **NO** es multiplicación ordinaria |
| $\tau$ | Variable muda de integración | $\tau \in [0, t]$ | Desaparece tras evaluar los límites |

- **Idea clave de la demostración (ver [Figura 3.4](#fig-u3-04)):** escribiendo $F(s)G(s) = \int_0^\infty f(\tau)\left(\int_0^\infty e^{-s(\tau+\beta)}g(\beta)\,d\beta\right)d\tau$, haciendo $t = \tau + \beta$ ($dt = d\beta$, $t \in [\tau, \infty)$) e invirtiendo el orden de integración en la región triangular $0 \le \tau \le t < \infty$, resulta $\int_0^\infty e^{-st}\left(\int_0^t f(\tau)g(t-\tau)\,d\tau\right)dt = \mathcal{L}\{f * g\}$.
:::

> ⚠️ **Trampa de examen (V/F clásico — Falsa distributividad en Laplace, Final 25/07/2023 Ej. 4.ii):**
> *"Si $\mathcal{L}\{f\} = F(s)$ y $\mathcal{L}\{g\} = G(s)$, entonces $\mathcal{L}^{-1}\{F(s)G(s)\} = \mathcal{L}^{-1}\{F(s)\}\cdot\mathcal{L}^{-1}\{G(s)\}$."* $\to$ **FALSO.**
> El producto en el dominio $s$ corresponde a la **convolución** $(f * g)(t)$, **nunca** al producto puntual $f(t)\cdot g(t)$. **Contraejemplo inmediato:** tomando $F(s) = G(s) = \frac{1}{s}$ ($f(t) = g(t) = 1$), resulta $\mathcal{L}^{-1}\!\left\{\frac{1}{s^2}\right\} = t \neq 1 \cdot 1 = 1$.

![Región de integración del Teorema de Convolución en el plano (t, τ)](../assets/u03_fig04_region_integracion_convolucion.svg){#fig-u3-04}
*Figura 3.4 — Cambio de orden de integración en el Teorema de Convolución: integrar primero $t$ desde $\tau$ hasta $\infty$ (flecha roja punteada) equivale a integrar primero $\tau$ desde $0$ hasta $t$ (flecha azul sólida) y luego $t$ desde $0$ hasta $\infty$.*

### 3. Transformada de una integral *(Demostración obligatoria #9)*

::: formula {#form-u3-integral}
**Transformada de una integral (directa e inversa)**

$$\mathcal{L}\!\left\{\int_0^t f(\tau)\,d\tau\right\} = \frac{F(s)}{s} \qquad \Longleftrightarrow \qquad \mathcal{L}^{-1}\!\left\{\frac{F(s)}{s}\right\} = \int_0^t f(\tau)\,d\tau$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $F(s)$ | $\mathcal{L}\{f(t)\}$ | Dominio $s$ | $s > \max(0, c)$ |
| $g(t) = \int_0^t f(\tau)\,d\tau$ | Primitiva nula en $0$ ($g(0) = 0$) | $t \ge 0$ | $g'(t) = f(t)$ donde $f$ es continua |

- **Hipótesis / Validez:** $f(t)$ continua por tramos en $[0, \infty)$ y de orden exponencial $c$.
:::

#### Demostración completa por dos vías ("Hoja en blanco")

- **Vía 1 — Directa (vía Transformada de la Derivada, totalmente autocontenida):**
  1. Definimos $g(t) = \int_0^t f(\tau)\,d\tau$. Claramente $g(0) = \int_0^0 f(\tau)\,d\tau = 0$.
  2. Por el Teorema Fundamental del Cálculo, $g'(t) = f(t)$ (salvo en los puntos aislados de salto de $f$).
  3. Aplicamos la [Transformada de la Derivada](#form-u3-derivadas) a $g(t)$:
     $$\mathcal{L}\{g'(t)\} = s\,\mathcal{L}\{g(t)\} - g(0)$$
  4. Como $g'(t) = f(t)$ y $g(0) = 0$:
     $$F(s) = s\,\mathcal{L}\{g(t)\} - 0 \implies \mathcal{L}\!\left\{\int_0^t f(\tau)\,d\tau\right\} = \frac{F(s)}{s} \qquad (s > \max(0, c))$$

- **Vía 2 — Como corolario del Teorema de Convolución:**
  Elegimos $h(t) = 1$, cuya transformada es $H(s) = \frac{1}{s}$. Entonces:
  $$(f * 1)(t) = \int_0^t f(\tau)\cdot 1\,d\tau = \int_0^t f(\tau)\,d\tau$$
  Por el [Teorema de Convolución](#form-u3-convolucion):
  $$\mathcal{L}\!\left\{\int_0^t f(\tau)\,d\tau\right\} = \mathcal{L}\{f * 1\} = F(s)\cdot H(s) = \frac{F(s)}{s} \qquad \blacksquare$$

> **Guion mental (4 pasos — Vía 1):** (1) Definir $g(t) = \int_0^t f(\tau)\,d\tau$. (2) Anotar $g(0) = 0$ y $g'(t) = f(t)$. (3) Aplicar $\mathcal{L}\{g'\} = s\mathcal{L}\{g\} - g(0)$. (4) Despejar $\mathcal{L}\{g\} = F(s)/s$.

### 4. Ecuaciones integrales de Volterra e integro-diferenciales

- **Ecuación integral de Volterra:** $f(t) = g(t) + \int_0^t f(\tau)h(t - \tau)\,d\tau = g(t) + (f * h)(t)$. Al aplicar $\mathcal{L}$ queda $F(s) = G(s) + F(s)H(s) \implies F(s) = \frac{G(s)}{1 - H(s)}$, y se antitransforma.
- **Ecuación integro-diferencial (ej. circuito $LRC$ en corriente $i$):** $L\frac{di}{dt} + Ri + \frac{1}{C}\int_0^t i(\tau)\,d\tau = E(t)$. Al aplicar $\mathcal{L}$: $L[sI(s) - i(0)] + RI(s) + \frac{1}{C}\frac{I(s)}{s} = E(s)$, convirtiéndose en álgebra elemental en $I(s)$.

### Ejercicio 3.4 — Resolución por doble camino, cuadráticos repetidos y Volterra (Finales 2022–2025) {#ej-u3-04}

**Enunciado:**
- **Parte A (Final 27/02/2024, Ej. 3.b):** Calcule de **dos maneras diferentes** $\mathcal{L}^{-1}\!\left\{\dfrac{1}{s(s^2 + 1)}\right\}$.
- **Parte B (Final Nov 2024 Ej. 3.b y Final 13/12/2022 Ej. 3):** Deduzca sin tabla: (i) $\mathcal{L}^{-1}\!\left\{\dfrac{2k^3}{(s^2 + k^2)^2}\right\}$ y (ii) $\mathcal{L}^{-1}\!\left\{\dfrac{s^2}{(s^2 + 1)^2}\right\}$.
- **Parte C (Final Feb 2025 2.° llamado, Ej. 4.b):** Resuelva por Laplace la ecuación integral de Volterra:
  $$f(t) + \int_0^t (t - \tau)\,f(\tau)\,d\tau = t$$

**Datos:** Aplicar fracciones parciales, transformada de una integral, convolución e identidades trigonométricas producto-a-suma.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Parte A — Doble camino para $\mathcal{L}^{-1}\!\left\{\dfrac{1}{s(s^2 + 1)}\right\}$:**

- **Camino 1 (Fracciones parciales):**
  $$\frac{1}{s(s^2 + 1)} = \frac{A}{s} + \frac{Bs + C}{s^2 + 1} \implies 1 = A(s^2 + 1) + (Bs + C)s = (A + B)s^2 + Cs + A$$
  Igualando coeficientes: $A = 1$, $C = 0$ y $A + B = 0 \implies B = -1$. Entonces:
  $$\mathcal{L}^{-1}\!\left\{\frac{1}{s} - \frac{s}{s^2 + 1}\right\} = 1 - \cos t$$
- **Camino 2 (Transformada de una integral, [Fórmula](#form-u3-integral)):**
  Tomando $F(s) = \dfrac{1}{s^2 + 1} \implies f(t) = \operatorname{sen} t$:
  $$\mathcal{L}^{-1}\!\left\{\frac{1}{s}\cdot\frac{1}{s^2 + 1}\right\} = \int_0^t \operatorname{sen}\tau\,d\tau = \bigl[-\cos\tau\bigr]_0^t = -\cos t - (-\cos 0) = 1 - \cos t$$
  *(Ambos caminos coinciden exactamente. ✓)*

**Parte B — Patrones con denominadores cuadráticos repetidos (sin tabla):**

- **(i) $\mathcal{L}^{-1}\!\left\{\dfrac{2k^3}{(s^2 + k^2)^2}\right\}$:**
  Factorizamos como producto: $\dfrac{2k^3}{(s^2+k^2)^2} = 2k\cdot\dfrac{k}{s^2+k^2}\cdot\dfrac{k}{s^2+k^2}$.
  Por [Convolución](#form-u3-convolucion) con $f(t) = g(t) = \operatorname{sen}(kt)$:
  $$\mathcal{L}^{-1}\!\left\{\frac{2k^3}{(s^2 + k^2)^2}\right\} = 2k\int_0^t \operatorname{sen}(k\tau)\,\operatorname{sen}\bigl(k(t - \tau)\bigr)\,d\tau$$
  Usamos la identidad $\operatorname{sen} A\operatorname{sen} B = \frac{1}{2}\bigl[\cos(A - B) - \cos(A + B)\bigr]$ con $A = k\tau$ y $B = kt - k\tau$ (notemos $A - B = k(2\tau - t)$ y $A + B = kt$):
  $$\begin{aligned}
  &= 2k\cdot\frac{1}{2}\int_0^t \bigl[\cos\bigl(k(2\tau - t)\bigr) - \cos(kt)\bigr]\,d\tau \\
  &= k\left[\frac{\operatorname{sen}\bigl(k(2\tau - t)\bigr)}{2k} - \tau\cos(kt)\right]_{\tau = 0}^{\tau = t} \\
  &= k\left[\left(\frac{\operatorname{sen}(kt)}{2k} - t\cos(kt)\right) - \left(\frac{\operatorname{sen}(-kt)}{2k} - 0\right)\right] \\
  &= k\left[\frac{2\operatorname{sen}(kt)}{2k} - t\cos(kt)\right] = \operatorname{sen}(kt) - kt\cos(kt)
  \end{aligned}$$

- **(ii) $\mathcal{L}^{-1}\!\left\{\dfrac{s^2}{(s^2 + 1)^2}\right\}$:**
  - *Camino 1 (Convolución $\cos t * \cos t$):* con $F(s) = G(s) = \frac{s}{s^2+1}$ y $\cos A\cos B = \frac{1}{2}[\cos(A-B) + \cos(A+B)]$:
    $$\int_0^t \cos\tau\cos(t-\tau)\,d\tau = \frac{1}{2}\int_0^t \bigl[\cos(2\tau - t) + \cos t\bigr]\,d\tau = \frac{1}{2}\left[\frac{\operatorname{sen}(2\tau-t)}{2} + \tau\cos t\right]_0^t = \frac{\operatorname{sen} t + t\cos t}{2}$$
  - *Camino 2 (Álgebra + resultado (i) con $k=1$):*
    $$\frac{s^2}{(s^2+1)^2} = \frac{(s^2+1) - 1}{(s^2+1)^2} = \frac{1}{s^2+1} - \frac{1}{2}\cdot\frac{2}{(s^2+1)^2} \implies \operatorname{sen} t - \frac{1}{2}(\operatorname{sen} t - t\cos t) = \frac{\operatorname{sen} t + t\cos t}{2}$$

**Parte C — Ecuación de Volterra $f(t) + \int_0^t (t - \tau)f(\tau)\,d\tau = t$:**

1. Reconocemos la convolución $\int_0^t (t - \tau)f(\tau)\,d\tau = (t * f)(t)$.
2. Aplicamos $\mathcal{L}\{\cdot\}$ (con $\mathcal{L}\{t\} = \frac{1}{s^2}$):
   $$F(s) + \frac{1}{s^2}\,F(s) = \frac{1}{s^2}$$
3. Factorizamos $F(s)$ y despejamos:
   $$F(s)\left(\frac{s^2 + 1}{s^2}\right) = \frac{1}{s^2} \implies F(s) = \frac{1}{s^2 + 1}$$
4. Antitransformamos:
   $$f(t) = \mathcal{L}^{-1}\!\left\{\frac{1}{s^2 + 1}\right\} = \operatorname{sen} t$$

**Verificación (Python / SymPy):**
SymPy confirmó: (A) `1 - cos(t)`; (B.i) `-k*t*cos(k*t) + sin(k*t)`; (B.ii) `(t*cos(t) + sin(t))/2`; (C) `F(s) = 1/(s**2 + 1)` $\to$ `f(t) = sin(t)`.

**Errores típicos:**
- Multiplicar punto a punto $\mathcal{L}^{-1}\{s/(s^2+1)\}\cdot\mathcal{L}^{-1}\{s/(s^2+1)\} = \cos^2 t$ (error grave de falsa distributividad).
- Al evaluar $\operatorname{sen}(k(2\tau - t))$ en $\tau = 0$, olvidar que $\operatorname{sen}(-kt) = -\operatorname{sen}(kt)$ y cancelar los dos senos erróneamente.

</details>

> 📚 **Fuente:** `B Transformada de Laplace-2 (2) (1).pdf` (pp. 38–59); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 4.4.1–4.4.2 (PDF pp. 252–257 / libro pp. 218–223)
> 📝 **Evaluado en finales:** [Final Feb 2026 — Ej. 4](#final-2026-02-ej4), [Final Dic 2025 — Ej. 4](#final-2025-12-ej4), [Final Feb 2025 (2.°) — Ej. 4](#final-2025-02b-ej4), [Final Feb 2025 (1.°) — Ej. 4](#final-2025-02a-ej4), [Final Dic 2024 — Ej. 4](#final-2024-12-ej4), [Final Nov 2024 — Ej. 3](#final-2024-11-ej3), [Final 27/02/2024 — Ej. 3](#final-2024-02b-ej3), [Final 06/02/2024 — Ej. 2](#final-2024-02a-ej2), [Final 06/02/2024 — Ej. 4](#final-2024-02a-ej4), [Final 25/07/2023 — Ej. 4](#final-2023-07b-ej4), [Final 13/12/2022 — Ej. 3](#final-2022-12-ej3), [Anexo B — Ej. 4](#final-anexo-b-ej4)

---

## 3.5 Transformada de funciones periódicas e Impulso Unitario (Delta de Dirac) {#tema-u3-periodicas-dirac}

**Palabras clave:** función periódica, serie geométrica, impulso unitario, delta de Dirac, regla de L'Hôpital, pulso rectangular | **Requisitos previos:** [3.1 Definición y tabla mínima](#tema-u3-definicion-existencia-basicas), [3.3 Teoremas de traslación y escala](#tema-u3-traslacion-escalon-escala)

### 1. Transformada de una función periódica *(Demostración obligatoria #6)*

::: formula {#form-u3-periodica}
**Transformada de Laplace de una función periódica**

Si $f(t)$ es continua por tramos en $[0, \infty)$, de orden exponencial y periódica de período $T > 0$ ($f(t + T) = f(t)$ para todo $t \ge 0$), entonces:
$$\mathcal{L}\{f(t)\} = \frac{1}{1 - e^{-sT}}\int_0^T e^{-st}\,f(t)\,dt \qquad (s > 0)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $T$ | Período fundamental de la señal | $T > 0$ [s] | $f(t + nT) = f(t)$ para todo $n \in \mathbb{N}_0$ |
| $1/(1 - e^{-sT})$ | Factor de repetición periódica (serie geométrica) | $s > 0$ | Converge porque $0 < e^{-sT} < 1$ |

- **Hipótesis / Validez:** Solo se necesita integrar en el **primer período** $[0, T]$.
:::

#### Demostración completa ("Hoja en blanco" — descomposición + serie geométrica)

1. **Descomposición del dominio $[0, \infty)$ en períodos de longitud $T$:**
   $$\mathcal{L}\{f(t)\} = \int_0^{\infty} e^{-st}f(t)\,dt = \sum_{n=0}^{\infty}\int_{nT}^{(n+1)T} e^{-st}f(t)\,dt$$
2. **Cambio de variable en cada subintegral:**
   En la $n$-ésima integral hacemos $u = t - nT \implies t = u + nT,\ dt = du$. Cuando $t = nT \to u = 0$; cuando $t = (n+1)T \to u = T$:
   $$\int_{nT}^{(n+1)T} e^{-st}f(t)\,dt = \int_0^T e^{-s(u + nT)}\,f(u + nT)\,du$$
3. **Aplicación de la periodicidad $f(u + nT) = f(u)$ y factorización de $e^{-nsT}$:**
   $$= e^{-nsT}\int_0^T e^{-su}f(u)\,du$$
4. **Suma de la serie geométrica:**
   Como la integral en $[0, T]$ no depende de $n$, la extraemos fuera de la sumatoria:
   $$\mathcal{L}\{f(t)\} = \left(\int_0^T e^{-su}f(u)\,du\right)\sum_{n=0}^{\infty}\left(e^{-sT}\right)^n$$
   Para todo $s > 0$ y $T > 0$, la razón cumple $0 < r = e^{-sT} < 1$, por lo que la serie geométrica $\sum_{n=0}^{\infty} r^n = \frac{1}{1 - r}$ converge exactamente a $\frac{1}{1 - e^{-sT}}$:
   $$\mathcal{L}\{f(t)\} = \frac{1}{1 - e^{-sT}}\int_0^T e^{-st}\,f(t)\,dt \qquad \blacksquare$$

*(Alternativa rápida del apunte p. 61: separar $\int_0^\infty = \int_0^T + \int_T^\infty$, sustituir $u = t - T$ en la segunda para obtener $\mathcal{L}\{f\} = \int_0^T e^{-st}f(t)\,dt + e^{-sT}\mathcal{L}\{f\}$, y despejar $\mathcal{L}\{f\}$.)*

> **Guion mental (4 pasos):** (1) Partir $\int_0^\infty = \sum_{n=0}^\infty \int_{nT}^{(n+1)T}$. (2) Cambiar $u = t - nT$ y usar $f(u+nT)=f(u)$. (3) Sacar $e^{-nsT}$ y la integral $\int_0^T$ fuera de la suma. (4) Sumar la geométrica $\sum (e^{-sT})^n = \frac{1}{1-e^{-sT}}$ ($s > 0$).

### 2. Impulso unitario / Delta de Dirac $\delta(t - t_0)$ *(Demostración obligatoria #7)*

Para modelar una fuerza o descarga eléctrica de **gran intensidad y duración muy breve** (golpe de martillo, cortocircuito instantáneo) se define primero el **pulso rectangular de área unitaria** centrado en $t_0 > 0$ (con $0 < a < t_0$):
$$\delta_a(t - t_0) = \begin{cases} 0, & 0 \le t < t_0 - a \\ \dfrac{1}{2a}, & t_0 - a \le t < t_0 + a \\ 0, & t \ge t_0 + a \end{cases}$$
El área bajo este pulso vale siempre $(2a)\cdot\frac{1}{2a} = 1$. La **función delta de Dirac** se define como el límite:
$$\delta(t - t_0) = \lim_{a \to 0^+} \delta_a(t - t_0), \qquad \text{con } \delta(t - t_0) = 0\ (t \neq t_0) \quad \text{y} \quad \int_0^{\infty} \delta(t - t_0)\,dt = 1$$

::: formula {#form-u3-dirac}
**Transformada de Laplace del impulso unitario (Delta de Dirac)**

$$\mathcal{L}\bigl\{\delta(t - t_0)\bigr\} = e^{-st_0} \quad (t_0 > 0) \qquad \text{y} \qquad \mathcal{L}\bigl\{\delta(t)\bigr\} = 1 \quad (t_0 = 0)$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $t_0$ | Instante de aplicación del impulso | $t_0 \ge 0$ [s] | En $t_0 = 0$, límite $t_0 \to 0^+$ da $1$ |
| $\delta_a(t-t_0)$ | Pulso rectangular aproximante | Altura $\frac{1}{2a}$, ancho $2a$ | Área constante igual a $1$ |

- **Hipótesis / Validez:** Es una *función generalizada* (distribución), no una función ordinaria continua por tramos. **Propiedad de muestreo:** $\int_0^\infty f(t)\delta(t-t_0)\,dt = f(t_0)$ si $t_0 > 0$.
:::

#### Demostración completa ("Hoja en blanco" — límite + Regla de L'Hôpital)

1. **Escribir el pulso rectangular en términos de escalones unitarios** (con $0 < a < t_0$):
   $$\delta_a(t - t_0) = \frac{1}{2a}\Bigl[\mathcal{U}\bigl(t - (t_0 - a)\bigr) - \mathcal{U}\bigl(t - (t_0 + a)\bigr)\Bigr]$$
2. **Aplicar linealidad y $\mathcal{L}\{\mathcal{U}(t - c)\} = \frac{e^{-cs}}{s}$ ([Fórmula](#form-u3-escalon)):**
   $$\mathcal{L}\{\delta_a(t - t_0)\} = \frac{1}{2a}\left[\frac{e^{-s(t_0 - a)}}{s} - \frac{e^{-s(t_0 + a)}}{s}\right] = \frac{e^{-st_0}e^{sa} - e^{-st_0}e^{-sa}}{2sa} = e^{-st_0}\cdot\frac{e^{sa} - e^{-sa}}{2sa}$$
3. **Tomar el límite cuando $a \to 0^+$ usando la Regla de L'Hôpital:**
   Al evaluar en $a = 0$ obtenemos la indeterminación $\dfrac{e^0 - e^0}{0} = \dfrac{0}{0}$. Derivamos numerador y denominador respecto de la variable **$a$** (manteniendo $s$ fijo):
   $$\lim_{a \to 0^+}\frac{e^{sa} - e^{-sa}}{2sa} \stackrel{\text{L'H}}{=} \lim_{a \to 0^+}\frac{s\,e^{sa} - (-s)\,e^{-sa}}{2s} = \lim_{a \to 0^+}\frac{s(e^{sa} + e^{-sa})}{2s} = \frac{1 + 1}{2} = 1$$
4. **Conclusión:**
   $$\mathcal{L}\{\delta(t - t_0)\} = \lim_{a \to 0^+}\mathcal{L}\{\delta_a(t - t_0)\} = e^{-st_0}\cdot 1 = e^{-st_0}$$
   En particular, cuando $t_0 \to 0^+$: $\mathcal{L}\{\delta(t)\} = e^{0} = 1$. $\qquad \blacksquare$

> **Guion mental (4 pasos):** (1) Escribir $\delta_a(t-t_0)$ como resta de dos escalones dividido $2a$. (2) Transformar y factorizar $e^{-st_0}\frac{e^{sa}-e^{-sa}}{2sa}$. (3) Identificar $0/0$ al tomar $a\to 0^+$ y aplicar L'Hôpital respecto de $a$. (4) Obtener $e^{-st_0}$ (y $1$ si $t_0 = 0$).

![Señal periódica cuadrada y aproximación del impulso unitario Delta de Dirac](../assets/u03_fig05_periodica_y_dirac.svg){#fig-u3-05}
*Figura 3.5 — (a) Onda cuadrada periódica de período $T = 2$ ($E = 1$ en $[0, 1)$, $0$ en $[1, 2)$). (b) Aproximación del impulso unitario $\delta(t - t_0)$ mediante pulsos rectangulares de área constante $1$ cuando $a \to 0^+$.*

### Ejercicio 3.5 — Transformada de onda periódica (Apunte p. 62) y PVI con impulso de Dirac (Apunte p. 71 / Final Dic 2022) {#ej-u3-05}

**Enunciado:**
- **Parte A (Periódica):** Halle $\mathcal{L}\{E(t)\}$ para la onda cuadrada periódica de período $T = 2$ de la [Figura 3.5a](#fig-u3-05): $E(t) = 1$ si $0 \le t < 1$, $E(t) = 0$ si $1 \le t < 2$.
- **Parte B (Dirac — Final 13/12/2022 Ej. 3 y Apunte p. 71):** (i) Calcule $\mathcal{L}\{4 - 4\delta(t - 4)\}$; (ii) Resuelva $y'' + y = 4\delta(t - 2\pi)$ con $y(0) = 1,\ y'(0) = 0$.

**Datos:** $T = 2$ en Parte A; impulso en $t_0 = 4$ en (B.i) y en $t_0 = 2\pi$ en (B.ii).

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Parte A — Onda cuadrada periódica ($T = 2$):**
Aplicando la [Fórmula](#form-u3-periodica):
$$\mathcal{L}\{E(t)\} = \frac{1}{1 - e^{-2s}}\left(\int_0^1 e^{-st}\cdot 1\,dt + \int_1^2 e^{-st}\cdot 0\,dt\right) = \frac{1}{1 - e^{-2s}}\left[-\frac{e^{-st}}{s}\right]_0^1 = \frac{1}{1 - e^{-2s}}\cdot\frac{1 - e^{-s}}{s}$$
Factorizando la diferencia de cuadrados $1 - e^{-2s} = (1 - e^{-s})(1 + e^{-s})$ y simplificando $(1 - e^{-s})$:
$$\mathcal{L}\{E(t)\} = \frac{1 - e^{-s}}{s(1 - e^{-s})(1 + e^{-s})} = \frac{1}{s(1 + e^{-s})} \qquad (s > 0)$$

**Parte B — Delta de Dirac:**
- **(i) $\mathcal{L}\{4 - 4\delta(t - 4)\}$:** por linealidad, $\mathcal{L}\{1\} = \frac{1}{s}$ y [Fórmula](#form-u3-dirac):
  $$\mathcal{L}\{4 - 4\delta(t - 4)\} = \frac{4}{s} - 4e^{-4s} \qquad (s > 0)$$
- **(ii) PVI $y'' + y = 4\delta(t - 2\pi),\ y(0) = 1,\ y'(0) = 0$:**
  1. Transformamos ambos miembros:
     $$\bigl[s^2 Y(s) - s(1) - 0\bigr] + Y(s) = 4e^{-2\pi s} \implies (s^2 + 1)Y(s) = s + 4e^{-2\pi s}$$
  2. Despejamos $Y(s)$:
     $$Y(s) = \frac{s}{s^2 + 1} + 4\frac{e^{-2\pi s}}{s^2 + 1}$$
  3. Antitransformamos usando la [Tabla Mínima](#form-u3-tabla-memoria) y el [2.° Teorema](#form-u3-segundo-traslacion):
     $$y(t) = \cos t + 4\operatorname{sen}(t - 2\pi)\,\mathcal{U}(t - 2\pi) = \cos t + 4\operatorname{sen} t\,\mathcal{U}(t - 2\pi)$$
     *(ya que $\operatorname{sen}(t - 2\pi) = \operatorname{sen} t$).* En forma por tramos:
     $$y(t) = \begin{cases} \cos t, & 0 \le t < 2\pi \\ \cos t + 4\operatorname{sen} t, & t \ge 2\pi \end{cases}$$
  *(Interpretación física: en $t = 2\pi$ la posición es continua ($y = 1$), pero la velocidad salta abruptamente de $0$ a $+4$ debido al impulso instantáneo).*

**Verificación (Python / SymPy):**
SymPy confirmó que $\frac{\int_0^1 e^{-st}dt}{1 - e^{-2s}} = \frac{e^s}{s(e^s + 1)} = \frac{1}{s(1 + e^{-s})}$. ✓

**Errores típicos:**
- En Parte A, integrar desde $0$ hasta $\infty$ en lugar de solo $[0, T]$.
- En (B.ii), confundir $\mathcal{L}\{\delta(t - t_0)\} = e^{-st_0}$ con $\frac{e^{-st_0}}{s}$ (esta última es la transformada del *escalón*, no del impulso).

</details>

> 📚 **Fuente:** `B Transformada de Laplace-2 (2) (1).pdf` (pp. 60–72); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 4.4.3 y 4.5 (PDF pp. 257–264 / libro pp. 223–230); `TP4-CA-22.pdf` (p. 4)
> 📝 **Evaluado en finales:** [Final Dic 2025 — Ej. 4](#final-2025-12-ej4), [Final Feb 2025 (1.°) — Ej. 4](#final-2025-02a-ej4), [Final Nov 2024 — Ej. 4](#final-2024-11-ej4), [Final 27/02/2024 — Ej. 4](#final-2024-02b-ej4), [Final Nov 2023 — Ej. 2](#final-2023-11-ej2), [Final 01/07/2023 — Ej. 4](#final-2023-07a-ej4), [Final 13/12/2022 — Ej. 2](#final-2022-12-ej2), [Final 13/12/2022 — Ej. 3](#final-2022-12-ej3)

---

## 3.6 Sistemas de EDO por Laplace: redes eléctricas de dos mallas y resortes acoplados {#tema-u3-sistemas-edo-redes}

**Palabras clave:** sistemas de EDO, redes eléctricas, leyes de Kirchhoff, dos mallas, resortes acoplados, regla de Cramer en dominio s | **Requisitos previos:** [3.2 Transformada inversa y derivadas](#tema-u3-inversa-derivadas-edo), [3.3 Teoremas de traslación y escala](#tema-u3-traslacion-escalon-escala), [2.5 Circuito LRC en serie](#tema-u2-masa-resorte-forzado-lrc)

### Resolución sistemática de sistemas lineales acoplados

La Transformada de Laplace convierte un **sistema de EDO lineales acopladas** con coeficientes constantes y condiciones iniciales en $t = 0$ en un simple **sistema algebraico lineal** en el dominio $s$, resoluble por sustitución, reducción o Regla de Cramer.

::: formula {#form-u3-redes-dos-mallas}
**Red eléctrica de dos mallas ($L, R_1, R_2, C$) — Leyes de Kirchhoff**

Con la 1.ª Ley de Kirchhoff en el nodo superior ($i_1 = i_2 + i_3$) y la 2.ª Ley de Kirchhoff en ambas mallas ([Figura 3.6](#fig-u3-06)):
$$\begin{cases} L\dfrac{di_2}{dt} + L\dfrac{di_3}{dt} + R_1 i_2 = E(t) & (\text{Malla 1: } L, R_1, E) \\[8pt] -R_1\dfrac{di_2}{dt} + R_2\dfrac{di_3}{dt} + \dfrac{1}{C} i_3 = 0 & (\text{Malla 2 derivada: } R_1, R_2, C) \end{cases}$$

| Símbolo | Significado físico / matemático | Unidades (SI) | Restricciones |
| --- | --- | --- | --- |
| $i_1(t)$ | Corriente principal por el inductor $L$ | $\mathrm{A}$ | $i_1 = i_2 + i_3$ (Ley de nodos) |
| $i_2(t), i_3(t)$ | Corrientes en rama central ($R_1$) y derecha ($R_2, C$) | $\mathrm{A}$ | Incógnitas acopladas del sistema |
| $L, R_1, R_2, C$ | Parámetros pasivos constantes | $\mathrm{H},\ \Omega,\ \Omega,\ \mathrm{F}$ | Positivos |

- **Origen de la 2.ª ecuación:** recorriendo la Malla 2 (en sentido horario) se tiene $-R_1 i_2 + R_2 i_3 + \frac{1}{C}q_3 = 0$. Derivando respecto de $t$ y usando $\frac{dq_3}{dt} = i_3$ se elimina $q_3$ para quedar únicamente en función de $i_2$ e $i_3$.
:::

*(Nota sobre **resortes acoplados** en `TP4-CA-22.pdf`, Ej. 12: dos masas $m_1, m_2$ unidas por un resorte central $k_c$ y sujetas a paredes por $k_1, k_2$ obedecen $m_1 x_1'' = -k_1 x_1 + k_c(x_2 - x_1)$ y $m_2 x_2'' = -k_c(x_2 - x_1) - k_2 x_2$; se resuelven exactamente igual pasando a $X_1(s), X_2(s)$ y aplicando Cramer).*

![Red eléctrica de dos mallas con inductor, dos resistores y capacitor](../assets/u03_fig06_red_electrica_dos_mallas.svg){#fig-u3-06}
*Figura 3.6 — Esquema de la red eléctrica de dos mallas evaluada en el Final 01/07/2023 (Ej. 4.b). En el nodo superior se cumple $i_1(t) = i_2(t) + i_3(t)$; las corrientes $i_2$ e $i_3$ se obtienen resolviendo el sistema algebraico en el dominio $s$.*

### Ejercicio 3.6 — Red eléctrica de dos mallas con entrada por tramos (Final 01/07/2023, Ej. 4.b) {#ej-u3-06}

**Enunciado:** En la red eléctrica de la [Figura 3.6](#fig-u3-06), una de las ecuaciones diferenciales es:
$$-R_1\frac{di_2}{dt} + R_2\frac{di_3}{dt} + \frac{1}{C}i_3 = 0$$
1. Determine la otra ecuación diferencial del sistema.
2. Aplique Laplace para encontrar $i_2(t)$ si $R_1 = 10\,\Omega$, $R_2 = 5\,\Omega$, $L = 1\text{ H}$, $C = 0{,}2\text{ F}$, $i_2(0) = 0$, $i_3(0) = 0$, y:
   $$E(t) = \begin{cases} 120, & 0 < t < 2 \\ 0, & t > 2 \end{cases}$$

**Datos:** $L = 1$, $R_1 = 10$, $R_2 = 5$, $1/C = 5$, $i_2(0) = i_3(0) = 0$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Segunda ecuación diferencial (Malla 1):**
   Aplicamos la 2.ª Ley de Kirchhoff a la malla izquierda ($E$, $L$, $R_1$):
   $$L\frac{di_1}{dt} + R_1 i_2 = E(t)$$
   Sustituyendo $i_1 = i_2 + i_3$ (1.ª Ley de Kirchhoff):
   $$L\frac{di_2}{dt} + L\frac{di_3}{dt} + R_1 i_2 = E(t)$$
   Con los valores numéricos ($L = 1$, $R_1 = 10$, $R_2 = 5$, $1/C = 5$), el sistema queda:
   $$\begin{cases} i_2' + i_3' + 10i_2 = E(t) \\ -10i_2' + 5i_3' + 5i_3 = 0 \end{cases} \;\Longleftrightarrow\; \begin{cases} i_2' + i_3' + 10i_2 = E(t) \\ -2i_2' + i_3' + i_3 = 0 \end{cases}$$

2. **Expresión de $E(t)$ con escalón unitario y transformada:**
   $$E(t) = 120 - 120\,\mathcal{U}(t - 2) \implies E(s) = \frac{120}{s}(1 - e^{-2s})$$

3. **Transformación del sistema (usando $i_2(0) = i_3(0) = 0$):**
   $$\begin{cases} (s + 10)I_2(s) + s\,I_3(s) = E(s) \\ -2s\,I_2(s) + (s + 1)I_3(s) = 0 \end{cases}$$

4. **Despeje de $I_2(s)$ por sustitución:**
   De la segunda ecuación: $I_3(s) = \dfrac{2s}{s + 1}\,I_2(s)$.
   Sustituyendo en la primera:
   $$\left[(s + 10) + \frac{2s^2}{s + 1}\right]I_2(s) = E(s) \implies \frac{(s^2 + 11s + 10) + 2s^2}{s + 1}\,I_2(s) = E(s)$$
   $$\frac{3s^2 + 11s + 10}{s + 1}\,I_2(s) = E(s)$$
   Factorizamos el numerador: $3s^2 + 11s + 10 = (s + 2)(3s + 5)$. Por lo tanto:
   $$I_2(s) = \underbrace{\frac{120(s + 1)}{s(s + 2)(3s + 5)}}_{H(s)}\,(1 - e^{-2s})$$

5. **Descomposición en fracciones parciales de $H(s)$:**
   $$H(s) = \frac{120(s + 1)}{s(s + 2)(3s + 5)} = \frac{A}{s} + \frac{B}{s + 2} + \frac{C}{3s + 5}$$
   - En $s = 0$: $A = \dfrac{120(1)}{(2)(5)} = 12$.
   - En $s = -2$: $B = \dfrac{120(-1)}{(-2)(-1)} = -60$.
   - En $s = -5/3$: $C = \dfrac{120(-2/3)}{(-5/3)(1/3)} = \dfrac{-80}{-5/9} = 144$.
   Por lo tanto:
   $$H(s) = \frac{12}{s} - \frac{60}{s + 2} + \frac{144}{3s + 5} = \frac{12}{s} - \frac{60}{s + 2} + \frac{48}{s + 5/3}$$

6. **Antitransformada de $H(s)$ y aplicación del [2.° Teorema](#form-u3-segundo-traslacion):**
   $$h(t) = \mathcal{L}^{-1}\{H(s)\} = 12 - 60e^{-2t} + 48e^{-\frac{5}{3}t}$$
   Como $I_2(s) = H(s) - e^{-2s}H(s)$, resulta:
   $$i_2(t) = h(t) - h(t - 2)\,\mathcal{U}(t - 2)$$
   O en forma por tramos:
   $$i_2(t) = \begin{cases} 12 - 60e^{-2t} + 48e^{-\frac{5}{3}t}, & 0 \le t < 2 \\ -60e^{-2t} + 60e^{-2(t - 2)} + 48e^{-\frac{5}{3}t} - 48e^{-\frac{5}{3}(t - 2)}, & t \ge 2 \end{cases}\;[\mathrm{A}]$$

**Verificación (Python / SymPy y sentido físico):**
SymPy confirmó `H(s) = 144/(3*s + 5) - 60/(s + 2) + 12/s` y `h(t) = 12 - 60*exp(-2*t) + 48*exp(-5*t/3)`. Chequeo físico: $h(0) = 12 - 60 + 48 = 0\text{ A}$ ✓; si la fuente permaneciera en $120\text{ V}$, a $t \to \infty$ el capacitor se abre ($i_3 \to 0$) y el inductor se cortocircuita, dando $i_2(\infty) = E/R_1 = 120/10 = 12\text{ A}$ ✓.

**Errores típicos:**
- Olvidar multiplicar por $\frac{1}{3}$ al llevar $\frac{144}{3s + 5}$ a la forma estándar $\frac{48}{s + 5/3}$.
- No desplazar el argumento de $h(t)$ a $h(t - 2)$ en el término multiplicado por $e^{-2s}$.

</details>

> 📚 **Fuente:** `B Transformada de Laplace-2 (2) (1).pdf` (pp. 73–80); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 4.6 (PDF pp. 265–269 / libro pp. 231–235); `TP4-CA-22.pdf` (p. 3)
> 📝 **Evaluado en finales:** [Final 06/02/2024 — Ej. 3](#final-2024-02a-ej3), [Final Nov 2023 — Ej. 3](#final-2023-11-ej3), [Final 01/07/2023 — Ej. 4](#final-2023-07a-ej4), [Final 22/02/2022 — Ej. 1](#final-2022-02-ej1)

---

## 3.7 Introducción acotada a la Transformada $z$ y Región de Convergencia (ROC) {#tema-u3-transformada-z}

**Palabras clave:** transformada z, señal discreta, región de convergencia, ROC, escalón discreto | **Requisitos previos:** [3.1 Definición y tabla mínima](#tema-u3-definicion-existencia-basicas)

> **Alcance acotado (`00_REGLAS_MATERIA.md`):** En los finales UCASAL la Transformada $z$ aparece con preguntas conceptuales puntuales (ej. Final 06/02/2024, Ej. 4.b: *"Define transformada $z$ y dé un ejemplo"*). Se cubren la definición formal, el concepto de **Región de Convergencia (ROC)** y el ejemplo elemental $a^n u[n]$ (particularizado al escalón discreto $u[n]$).

### Definición y significado

La **Transformada $z$** es la contraparte en **tiempo discreto** de la Transformada de Laplace: transforma una secuencia numérica $x[n]$ ($n \in \mathbb{Z}$) en una función de variable compleja $z \in \mathbb{C}$, permitiendo analizar señales y sistemas digitales mediante polos y ceros en el plano complejo.

::: formula {#form-u3-transformada-z}
**Definición formal de la Transformada $z$**

$$X(z) = \mathcal{Z}\bigl\{x[n]\bigr\} = \sum_{n = -\infty}^{\infty} x[n]\,z^{-n}$$
$$\text{Forma unilateral causal: } X(z) = \sum_{n = 0}^{\infty} x[n]\,z^{-n}$$

| Símbolo | Significado físico / matemático | Dominio / Unidades | Restricciones |
| --- | --- | --- | --- |
| $x[n]$ | Señal o secuencia en tiempo discreto | $n \in \mathbb{Z}$ (muestra entera) | Causal si $x[n] = 0$ para $n < 0$ |
| $z$ | Variable compleja del dominio transformado | $z \in \mathbb{C}$ | Excluye polos de $X(z)$ |
| $X(z)$ | Transformada $z$ de la secuencia $x[n]$ | Serie de Laurent en $z$ | Debe ir acompañada de su **ROC** |
| $\text{ROC}$ | Región de Convergencia en el plano $z$ | $\{z \in \mathbb{C} : \sum \lvert x[n]z^{-n}\rvert < \infty\}$ | Nunca contiene polos |

- **Concepto de Región de Convergencia (ROC):** es el conjunto de todos los valores complejos $z \in \mathbb{C}$ para los cuales la serie de potencias converge absolutamente. Sin especificar la ROC, la expresión racional de $X(z)$ no define unívocamente a la secuencia $x[n]$. Para señales causales ($x[n] = 0$ si $n < 0$), la ROC es siempre el **exterior de un círculo** $\lvert z \rvert > R$ (ver [Figura 3.7](#fig-u3-07)).
:::

![Región de Convergencia (ROC) en el plano complejo z para el escalón discreto](../assets/u03_fig07_roc_transformada_z.svg){#fig-u3-07}
*Figura 3.7 — Representación de la Región de Convergencia (ROC) en el plano complejo $z$ para $x[n] = a^n u[n]$ (ilustrada para el escalón discreto unitario $u[n]$, con $a = 1$): cero en $z = 0$, polo en $z = 1$ y convergencia absoluta en el exterior $\lvert z \rvert > 1$.*

### Ejercicio 3.7 — Transformada $z$ y ROC de la exponencial causal y del escalón discreto (Final 06/02/2024 Ej. 4.b / TP4 Ej. 15.a) {#ej-u3-07}

**Enunciado:** Calcule la Transformada $z$ y la Región de Convergencia (ROC) de la señal causal $x[n] = a^n u[n]$ ($a \in \mathbb{C}$), donde $u[n] = 1$ si $n \ge 0$ y $0$ si $n < 0$. Particularice luego para el **escalón unitario discreto** $u[n]$.

**Datos:** Señal causal ($n \ge 0$); fórmula de la serie geométrica $\sum_{n=0}^{\infty} r^n = \frac{1}{1 - r}$ válida si y solo si $\lvert r \rvert < 1$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Planteo y resolución:**

1. **Aplicar la definición bilateral ([Fórmula](#form-u3-transformada-z)):**
   Como $u[n] = 0$ para $n < 0$ y $u[n] = 1$ para $n \ge 0$, los términos negativos se anulan:
   $$X(z) = \sum_{n=-\infty}^{\infty} a^n u[n]\,z^{-n} = \sum_{n=0}^{\infty} a^n z^{-n} = \sum_{n=0}^{\infty}\bigl(a\,z^{-1}\bigr)^n$$
2. **Evaluar la serie geométrica de razón $r = a\,z^{-1}$:**
   La serie converge absolutamente si y solo si:
   $$\lvert a\,z^{-1} \rvert < 1 \iff \frac{\lvert a \rvert}{\lvert z \rvert} < 1 \iff \lvert z \rvert > \lvert a \rvert$$
   Bajo esta condición, su suma es:
   $$X(z) = \frac{1}{1 - a\,z^{-1}} = \frac{1}{1 - \frac{a}{z}} = \frac{z}{z - a}, \qquad \text{ROC: } \lvert z \rvert > \lvert a \rvert$$
3. **Caso particular — Escalón unitario discreto $u[n]$ ($a = 1$):**
   $$\mathcal{Z}\bigl\{u[n]\bigr\} = \frac{1}{1 - z^{-1}} = \frac{z}{z - 1}, \qquad \text{ROC: } \lvert z \rvert > 1$$
   *(Cero en $z = 0$, polo en $z = 1$, excluido de la ROC como muestra la [Figura 3.7](#fig-u3-07).)*

**Verificación (dimensional / convergencia):**
En $z = 2$ (pertenece a $\lvert z \rvert > 1$), la serie $\sum_{n=0}^{\infty} 2^{-n} = 1 + \frac{1}{2} + \frac{1}{4} + \dots = 2$, que coincide con $\frac{2}{2 - 1} = 2$. En $z = 1$ diverge ($1 + 1 + 1 + \dots \to \infty$). ✓

**Errores típicos:**
- Escribir $X(z) = \frac{z}{z - a}$ **omitiendo la ROC** (respuesta incompleta en examen).
- Invertir la desigualdad de la ROC escribiendo $\lvert z \rvert < \lvert a \rvert$ para una secuencia causal.

</details>

> 📚 **Fuente:** `Transformada Z-1.pdf` (pp. 1–6); `cap05.pdf` Sec. 5.1–5.2 (pp. 1–16); `TP4-CA-22.pdf` (p. 4)
> 📝 **Evaluado en finales:** [Final 06/02/2024 — Ej. 4](#final-2024-02a-ej4)

---

## Autoevaluación rápida — Unidad 3

1. **Verdadero o Falso (Final 25/07/2023):** *"Si $f$ no es continua por tramos en $[0, \infty)$, entonces $\mathcal{L}\{f(t)\}$ no existe."*

<details class="solucion">
<summary>Ver respuesta</summary>

**Falso.** Ser continua por tramos y de orden exponencial son condiciones **suficientes, no necesarias** para la existencia de $\mathcal{L}\{f(t)\}$. Por ejemplo, $f(t) = t^{-1/2}$ tiene una discontinuidad infinita en $t = 0^+$, pero $\mathcal{L}\{t^{-1/2}\} = \sqrt{\pi/s}$ existe para todo $s > 0$.

</details>

2. **Verdadero o Falso (Final 25/07/2023):** *"Si $\mathcal{L}\{f(t)\} = F(s)$ y $\mathcal{L}\{g(t)\} = G(s)$, entonces $\mathcal{L}^{-1}\{F(s)G(s)\} = \mathcal{L}^{-1}\{F(s)\}\cdot\mathcal{L}^{-1}\{G(s)\}$."*

<details class="solucion">
<summary>Ver respuesta</summary>

**Falso.** El producto en el dominio $s$ corresponde a la **convolución** $(f * g)(t) = \int_0^t f(\tau)g(t-\tau)\,d\tau$, no al producto ordinario $f(t)\cdot g(t)$. Contraejemplo: $\mathcal{L}^{-1}\{\frac{1}{s}\cdot\frac{1}{s}\} = \mathcal{L}^{-1}\{\frac{1}{s^2}\} = t \neq 1\cdot 1$.

</details>

3. **Al antitransformar una función racional $F(s) = \frac{N(s)}{D(s)}$ donde $\deg N(s) \ge \deg D(s)$, ¿qué paso obligatorio precede a las fracciones parciales?**

<details class="solucion">
<summary>Ver respuesta</summary>

Se debe realizar **división polinómica** para separar la parte entera (polinomio en $s$) de una fracción propia. La constante $1$ antitransforma a la delta de Dirac $\delta(t)$ (y $e^{-as}$ a $\delta(t-a)$).

</details>

4. **Sin tabla, ¿cómo distinguís rápidamente si aplicar la forma estándar o la alternativa del 2.° Teorema de Traslación en $\mathcal{L}\{h(t)\,\mathcal{U}(t - a)\}$?**

<details class="solucion">
<summary>Ver respuesta</summary>

Si el argumento de $h$ ya coincide con $(t - a)$, aplicás directo la forma estándar $e^{-as}F(s)$. Si no coincide (como en $\operatorname{sen} t\,\mathcal{U}(t - \pi)$ o $3e^{-3t}\mathcal{U}(t - 2)$), usás la **forma alternativa**: sacás $e^{-as}$ afuera y reemplazás cada $t$ dentro de $h$ por $(t + a)$ antes de transformar.

</details>
