# Unidad 4 — Series de Fourier y Aplicaciones

> **Prioridad de examen UCASAL (Informática):** **Muy alta / en alza** — presente en el **93% de los finales** (hasta el **50% del puntaje** en el final del 01/12/2026). Combina demostración teórica de coeficientes, convergencia de Dirichlet en puntos remotos, fenómeno de Gibbs, simetrías y extensiones de medio intervalo, suma de series numéricas y aplicación a EDO con fuerza impulsora periódica.
> **Convención uniforme adoptada:** siguiendo a Zill y Cullen (Sec. 10.2, p. libro 496 / PDF p. 530), los apuntes de cátedra (`FourierSeries - 1.pdf`, p. 25) y el banco de finales (01/12/2026, Ej. 5), se utiliza de forma consistente el término constante **$\dfrac{a_0}{2}$** en toda la unidad.
> **Alcance filtrado (Informática):** se excluyen series complejas de Fourier, teoría de Sturm-Liouville y desarrollos de Fourier-Bessel/Legendre (Zill Sec. 10.4–10.6).

---

## 4.1 Funciones periódicas, ortogonalidad y deducción de los coeficientes de Fourier {#tema-u4-ortogonalidad-coeficientes}

**Palabras clave:** función periódica, período fundamental, producto interno de funciones, sistema trigonométrico ortogonal, coeficientes de Fourier, convención a0/2 | **Requisitos previos:** [Movimiento armónico simple](#tema-u2-masa-resorte-libre), [Transformada de funciones periódicas](#tema-u3-periodicas-dirac)

### Intuición ingenieril
En señales digitales, electrónica y vibraciones mecánicas aparecen excitaciones periódicas no sinusoidales (ondas cuadradas, triangulares, diente de sierra o trenes de pulsos). Una serie de potencias de Taylor aproxima bien una función en torno a un punto local, pero **no respeta la periodicidad** ni admite discontinuidades de salto. Jean-Baptiste Fourier propuso descomponer toda señal periódica de período $T = 2L$ como una superposición infinita de armónicos sinusoidales de frecuencias $n\omega = \dfrac{n\pi}{L}$ ($n = 0, 1, 2, \dots$), cuya **ortogonalidad** permite aislar cada amplitud individual mediante una única integral.

### Funciones periódicas y producto interno
Una función $f : \mathbb{R} \to \mathbb{R}$ es **periódica** si existe una constante $T > 0$ tal que:
$$f(x + T) = f(x) \qquad \forall x \in \mathbb{R}$$
Al menor $T > 0$ que satisface esta igualdad se lo llama **período fundamental**. La frecuencia angular fundamental es $\omega = \dfrac{2\pi}{T} = \dfrac{\pi}{L}$, donde $L = \dfrac{T}{2}$ es el **semiperíodo**.

Una propiedad operativa esencial es la **invarianza de la integral sobre un período completo**: para cualquier número real $c$,
$$\int_{c}^{c + T} f(x)\,dx = \int_{-L}^{L} f(x)\,dx = \int_{0}^{T} f(x)\,dx$$
En el espacio vectorial de las funciones integrables en $[-L, L]$, el **producto interno** (o producto escalar) se define por:
$$\langle f, g \rangle = \int_{-L}^{L} f(x)\,g(x)\,dx$$
Dos funciones $f$ y $g$ son **ortogonales** en $[-L, L]$ si $\langle f, g \rangle = 0$. Un conjunto $\{\phi_0, \phi_1, \phi_2, \dots\}$ es **ortogonal** en $[-L, L]$ si $\langle \phi_m, \phi_n \rangle = 0$ para todo $m \neq n$, y su norma cuadrada es $\|\phi_n\|^2 = \langle \phi_n, \phi_n \rangle = \int_{-L}^{L} \phi_n^2(x)\,dx > 0$.

::: formula {#form-u4-serie-fourier}
**Serie trigonométrica de Fourier y fórmulas de Euler-Fourier (período $T = 2L$)**

$$f(x) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty} \left[ a_n \cos\!\left(\frac{n\pi x}{L}\right) + b_n \operatorname{sen}\!\left(\frac{n\pi x}{L}\right) \right]$$

con coeficientes ($n \ge 1$):
$$a_0 = \frac{1}{L}\int_{-L}^{L} f(x)\,dx$$
$$a_n = \frac{1}{L}\int_{-L}^{L} f(x)\cos\!\left(\frac{n\pi x}{L}\right)dx, \qquad b_n = \frac{1}{L}\int_{-L}^{L} f(x)\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)dx$$

Caso particular $T = 2\pi$ ($L = \pi$): $\dfrac{n\pi x}{L} = nx$ y el factor frontal es $\dfrac{1}{\pi}$.

| Símbolo | Significado matemático / físico | Unidades típicas | Dominio / restricciones |
| --- | --- | --- | --- |
| $L = T/2$ | Semiperíodo de la señal periódica | rad (si $x$ es ángulo) o s (si $x=t$) | $L > 0$, $T = 2L > 0$ |
| $n$ | Índice del armónico ($n=1$: fundamental) | adimensional | $n \in \mathbb{N} = \{1, 2, 3, \dots\}$ |
| $\omega_n = n\pi/L$ | Frecuencia angular del $n$-ésimo armónico | rad/s (o adim.) | Múltiplo entero de $\omega_1 = \pi/L$ |
| $a_0/2$ | Valor medio (componente continua / DC) | mismas que $f(x)$ | $\frac{1}{2L}\int_{-L}^{L} f(x)\,dx$ |
| $a_n, b_n$ | Coeficientes de los armónicos par e impar | mismas que $f(x)$ | Requieren integrabilidad de $f$ en $[-L, L]$ |
| $\sim$ | Asociación formal (no implica igualdad puntual aún) | — | Igualdad regida por [Dirichlet](#form-u4-dirichlet) |
:::

> **¿Por qué se escribe $\dfrac{a_0}{2}$?** Para unificar la fórmula de $a_0$ con la de $a_n$: al evaluar $a_n = \frac{1}{L}\int_{-L}^{L} f(x)\cos(n\pi x/L)\,dx$ en $n = 0$ (donde $\cos 0 = 1$) se obtiene exactamente $a_0 = \frac{1}{L}\int_{-L}^{L} f(x)\,dx$, mientras que el valor medio de la señal sigue siendo $\frac{1}{2L}\int_{-L}^{L} f(x)\,dx = \frac{a_0}{2}$.

---

### Demostración obligatoria #12 — Fórmulas de los coeficientes $a_0, a_n, b_n$ por ortogonalidad ("Hoja en Blanco")

**Hipótesis:**
1. $f(x)$ es periódica de período $T = 2L$ e integrable en $[-L, L]$.
2. Se supone que la serie $f(x) = \dfrac{a_0}{2} + \displaystyle\sum_{n=1}^{\infty}\left[a_n\cos\!\left(\frac{n\pi x}{L}\right) + b_n\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)\right]$ converge de manera que admite **integración término a término** sobre $[-L, L]$.

**Paso 1 — Relaciones de ortogonalidad del sistema $\left\{1,\ \cos\!\left(\frac{n\pi x}{L}\right),\ \operatorname{sen}\!\left(\frac{n\pi x}{L}\right)\right\}_{n\ge 1}$ en $[-L, L]$:**

Sea $m, n \in \mathbb{N}$. Se verifican las cinco familias de integrales (recordando $\operatorname{sen}(k\pi) = 0$ para todo $k \in \mathbb{Z}$):

1. **Contra la constante $1$:**
   $$\int_{-L}^{L} 1\cdot 1\,dx = \Big[x\Big]_{-L}^{L} = 2L$$
   $$\int_{-L}^{L} \cos\!\left(\frac{n\pi x}{L}\right)dx = \left[\frac{L}{n\pi}\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)\right]_{-L}^{L} = \frac{L}{n\pi}\bigl[\operatorname{sen}(n\pi) - \operatorname{sen}(-n\pi)\bigr] = 0$$
   $$\int_{-L}^{L} \operatorname{sen}\!\left(\frac{n\pi x}{L}\right)dx = \left[-\frac{L}{n\pi}\cos\!\left(\frac{n\pi x}{L}\right)\right]_{-L}^{L} = -\frac{L}{n\pi}\bigl[\cos(n\pi) - \cos(-n\pi)\bigr] = 0$$
   *(pues $\cos(-n\pi) = \cos(n\pi)$).*

2. **Producto seno–coseno (para todo $m, n \ge 1$, incluso $m = n$):**
   Usando $\operatorname{sen} A\cos B = \dfrac{1}{2}\bigl[\operatorname{sen}(A+B) + \operatorname{sen}(A-B)\bigr]$:
   $$\int_{-L}^{L} \operatorname{sen}\!\left(\frac{m\pi x}{L}\right)\cos\!\left(\frac{n\pi x}{L}\right)dx = \frac{1}{2}\int_{-L}^{L}\left[\operatorname{sen}\!\left(\frac{(m+n)\pi x}{L}\right) + \operatorname{sen}\!\left(\frac{(m-n)\pi x}{L}\right)\right]dx$$
   Si $m \neq n$, ambos términos son senos con múltiplo entero no nulo de $\pi x/L$, cuyas integrales se anulan por (1). Si $m = n$, el segundo integrando es $\operatorname{sen}(0) = 0$ y el primero es $\operatorname{sen}(2n\pi x/L)$, que también integra $0$. Por lo tanto, **siempre** vale $0$.

3. **Producto coseno–coseno:**
   Usando $\cos A\cos B = \dfrac{1}{2}\bigl[\cos(A-B) + \cos(A+B)\bigr]$:
   $$\int_{-L}^{L} \cos\!\left(\frac{m\pi x}{L}\right)\cos\!\left(\frac{n\pi x}{L}\right)dx = \frac{1}{2}\int_{-L}^{L}\left[\cos\!\left(\frac{(m-n)\pi x}{L}\right) + \cos\!\left(\frac{(m+n)\pi x}{L}\right)\right]dx$$
   - Si $m \neq n$: ambos cosenos tienen índice entero no nulo ($m - n \neq 0$, $m + n \neq 0$) y sus integrales sobre $[-L, L]$ valen $0$ por (1).
   - Si $m = n$: $\cos(0) = 1$, mientras $\cos(2n\pi x/L)$ integra $0$, quedando:
     $$\int_{-L}^{L} \cos^2\!\left(\frac{n\pi x}{L}\right)dx = \frac{1}{2}\int_{-L}^{L} 1\,dx = \frac{1}{2}(2L) = L$$

4. **Producto seno–seno:**
   Usando $\operatorname{sen} A\operatorname{sen} B = \dfrac{1}{2}\bigl[\cos(A-B) - \cos(A+B)\bigr]$:
   $$\int_{-L}^{L} \operatorname{sen}\!\left(\frac{m\pi x}{L}\right)\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)dx = \frac{1}{2}\int_{-L}^{L}\left[\cos\!\left(\frac{(m-n)\pi x}{L}\right) - \cos\!\left(\frac{(m+n)\pi x}{L}\right)\right]dx = \begin{cases} 0 & \text{si } m \neq n,\\ L & \text{si } m = n. \end{cases}$$

**Paso 2 — Deducción de $a_0$:**
Se integra la serie directamente de $-L$ a $L$ término a término:
$$\int_{-L}^{L} f(x)\,dx = \frac{a_0}{2}\int_{-L}^{L} 1\,dx + \sum_{n=1}^{\infty}\left[a_n\underbrace{\int_{-L}^{L}\cos\!\left(\frac{n\pi x}{L}\right)dx}_{0} + b_n\underbrace{\int_{-L}^{L}\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)dx}_{0}\right] = \frac{a_0}{2}(2L) = a_0 L$$
Despejando:
$$a_0 = \frac{1}{L}\int_{-L}^{L} f(x)\,dx$$

**Paso 3 — Deducción de $a_m$ ($m \ge 1$):**
Se multiplica ambos miembros de la serie por $\cos\!\left(\dfrac{m\pi x}{L}\right)$ y se integra en $[-L, L]$ término a término:
$$\int_{-L}^{L} f(x)\cos\!\left(\frac{m\pi x}{L}\right)dx = \frac{a_0}{2}\underbrace{\int_{-L}^{L}\cos\!\left(\frac{m\pi x}{L}\right)dx}_{0} + \sum_{n=1}^{\infty}\left[a_n\underbrace{\int_{-L}^{L}\cos\!\left(\frac{n\pi x}{L}\right)\cos\!\left(\frac{m\pi x}{L}\right)dx}_{0\text{ si }n\neq m;\ L\text{ si }n=m} + b_n\underbrace{\int_{-L}^{L}\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)\cos\!\left(\frac{m\pi x}{L}\right)dx}_{0\text{ siempre}}\right]$$
De toda la suma infinita sobrevive únicamente el término $n = m$:
$$\int_{-L}^{L} f(x)\cos\!\left(\frac{m\pi x}{L}\right)dx = a_m L \implies a_m = \frac{1}{L}\int_{-L}^{L} f(x)\cos\!\left(\frac{m\pi x}{L}\right)dx$$
Renombrando el índice mudo $m \to n$, se obtiene $a_n$.

**Paso 4 — Deducción de $b_m$ ($m \ge 1$):**
Se multiplica ambos miembros por $\operatorname{sen}\!\left(\dfrac{m\pi x}{L}\right)$ y se integra en $[-L, L]$ término a término:
$$\int_{-L}^{L} f(x)\operatorname{sen}\!\left(\frac{m\pi x}{L}\right)dx = \frac{a_0}{2}\underbrace{\int_{-L}^{L}\operatorname{sen}\!\left(\frac{m\pi x}{L}\right)dx}_{0} + \sum_{n=1}^{\infty}\left[a_n\underbrace{\int_{-L}^{L}\cos\!\left(\frac{n\pi x}{L}\right)\operatorname{sen}\!\left(\frac{m\pi x}{L}\right)dx}_{0\text{ siempre}} + b_n\underbrace{\int_{-L}^{L}\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)\operatorname{sen}\!\left(\frac{m\pi x}{L}\right)dx}_{0\text{ si }n\neq m;\ L\text{ si }n=m}\right]$$
Sobrevive únicamente el término $n = m$:
$$\int_{-L}^{L} f(x)\operatorname{sen}\!\left(\frac{m\pi x}{L}\right)dx = b_m L \implies b_m = \frac{1}{L}\int_{-L}^{L} f(x)\operatorname{sen}\!\left(\frac{m\pi x}{L}\right)dx$$
Renombrando $m \to n$ queda demostrada la fórmula de $b_n$. $\blacksquare$

> **Guion mental (4 pasos para el final):**
> 1. *Declarar hipótesis:* $f$ periódica de período $2L$ e integración término a término en $[-L, L]$.
> 2. *Probar ortogonalidad con producto-a-suma:* $\langle 1,1\rangle = 2L$, $\langle \cos_n, \cos_n\rangle = \langle \operatorname{sen}_n, \operatorname{sen}_n\rangle = L$, todos los demás productos $= 0$.
> 3. *Aislar $a_0$:* integrar directo sobre $[-L, L]$ $\to$ queda $a_0 L$.
> 4. *Aislar $a_m$ y $b_m$:* multiplicar por $\cos(m\pi x/L)$ o $\operatorname{sen}(m\pi x/L)$ e integrar $\to$ solo sobrevive $n = m$ dando $a_m L$ o $b_m L$.

![Base trigonométrica ortogonal e interpretación geométrica de la cancelación de integrales en menos pi a pi](../assets/u04_fig01_ortogonalidad_armonicos.svg){#fig-u4-01}
*Figura 4.1 — (A) Primeras funciones del sistema trigonométrico en $[-\pi, \pi]$. (B) El producto de dos armónicos distintos ($\cos x \cos 2x$) genera áreas positivas y negativas iguales cuya suma es $0$ (ortogonalidad), mientras que $\cos^2 x \ge 0$ acumula norma cuadrada $\pi$.*

---

### Ejercicio 4.1 — Serie de Fourier de una función definida por tramos (Final Dic 2025, Ej. 5.a) {#ej-u4-01}

**Enunciado:** Dada la función periódica de período $T = 2\pi$ definida en $(-\pi, \pi)$ por:
$$f(x) = \begin{cases} 1 & \text{si } -\pi < x < 0,\\ 2 - x & \text{si } 0 < x < \pi, \end{cases}$$
calcule explícitamente los coeficientes $a_0, a_n, b_n$ y escriba su serie trigonométrica de Fourier.

**Datos:** $T = 2\pi \implies L = \pi$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**1. Cálculo de $a_0$:**
$$a_0 = \frac{1}{\pi}\left[\int_{-\pi}^{0} 1\,dx + \int_{0}^{\pi} (2 - x)\,dx\right] = \frac{1}{\pi}\left[\Big[x\Big]_{-\pi}^{0} + \left[2x - \frac{x^2}{2}\right]_{0}^{\pi}\right]$$
$$a_0 = \frac{1}{\pi}\left[(0 - (-\pi)) + \left(2\pi - \frac{\pi^2}{2}\right)\right] = \frac{1}{\pi}\left(3\pi - \frac{\pi^2}{2}\right) = 3 - \frac{\pi}{2}$$
Por lo tanto, el término constante de la serie es:
$$\frac{a_0}{2} = \frac{3}{2} - \frac{\pi}{4}$$

**2. Cálculo de $a_n$ ($n \ge 1$):**
$$a_n = \frac{1}{\pi}\left[\int_{-\pi}^{0} \cos(nx)\,dx + \int_{0}^{\pi} (2 - x)\cos(nx)\,dx\right]$$
Primera integral:
$$\int_{-\pi}^{0} \cos(nx)\,dx = \left[\frac{\operatorname{sen}(nx)}{n}\right]_{-\pi}^{0} = \frac{0 - \operatorname{sen}(-n\pi)}{n} = 0$$
Segunda integral por partes: elegimos $u = 2 - x \implies du = -dx$, y $dv = \cos(nx)\,dx \implies v = \dfrac{\operatorname{sen}(nx)}{n}$:
$$\int_{0}^{\pi} (2 - x)\cos(nx)\,dx = \left[(2 - x)\frac{\operatorname{sen}(nx)}{n}\right]_{0}^{\pi} + \frac{1}{n}\int_{0}^{\pi} \operatorname{sen}(nx)\,dx$$
El término de borde se anula porque $\operatorname{sen}(n\pi) = \operatorname{sen}(0) = 0$. Queda:
$$\frac{1}{n}\left[-\frac{\cos(nx)}{n}\right]_{0}^{\pi} = -\frac{\cos(n\pi) - \cos(0)}{n^2} = \frac{1 - (-1)^n}{n^2}$$
Recordando la identidad $\cos(n\pi) = (-1)^n$:
$$a_n = \frac{1 - (-1)^n}{\pi n^2} = \begin{cases} 0 & \text{si } n \text{ es par } (n = 2k),\\ \dfrac{2}{\pi n^2} & \text{si } n \text{ es impar } (n = 2k - 1). \end{cases}$$

**3. Cálculo de $b_n$ ($n \ge 1$):**
$$b_n = \frac{1}{\pi}\left[\int_{-\pi}^{0} \operatorname{sen}(nx)\,dx + \int_{0}^{\pi} (2 - x)\operatorname{sen}(nx)\,dx\right]$$
Primera integral:
$$\int_{-\pi}^{0} \operatorname{sen}(nx)\,dx = \left[-\frac{\cos(nx)}{n}\right]_{-\pi}^{0} = -\frac{1 - \cos(-n\pi)}{n} = \frac{(-1)^n - 1}{n}$$
Segunda integral por partes: elegimos $u = 2 - x \implies du = -dx$, y $dv = \operatorname{sen}(nx)\,dx \implies v = -\dfrac{\cos(nx)}{n}$:
$$\int_{0}^{\pi} (2 - x)\operatorname{sen}(nx)\,dx = \left[-(2 - x)\frac{\cos(nx)}{n}\right]_{0}^{\pi} - \frac{1}{n}\int_{0}^{\pi} \cos(nx)\,dx$$
La integral restante vale $\left[\dfrac{\operatorname{sen}(nx)}{n}\right]_0^\pi = 0$. Evaluamos el término de borde:
$$-\frac{(2 - \pi)\cos(n\pi)}{n} - \left(-\frac{2\cos(0)}{n}\right) = \frac{(\pi - 2)(-1)^n + 2}{n}$$
Sumando ambas integrales:
$$b_n = \frac{1}{\pi}\left[\frac{(-1)^n - 1}{n} + \frac{(\pi - 2)(-1)^n + 2}{n}\right] = \frac{1}{\pi n}\bigl[1 + (\pi - 1)(-1)^n\bigr]$$

**4. Serie trigonométrica de Fourier:**
$$f(x) \sim \left(\frac{3}{2} - \frac{\pi}{4}\right) + \sum_{n=1}^{\infty}\left[\frac{1 - (-1)^n}{\pi n^2}\cos(nx) + \frac{1 + (\pi - 1)(-1)^n}{\pi n}\operatorname{sen}(nx)\right]$$
Escribiendo explícitamente los primeros armónicos ($n = 1, 2, 3$):
- $n = 1$: $a_1 = \dfrac{2}{\pi}$, $b_1 = \dfrac{1 - (\pi - 1)}{\pi} = \dfrac{2 - \pi}{\pi}$.
- $n = 2$: $a_2 = 0$, $b_2 = \dfrac{1 + (\pi - 1)}{2\pi} = \dfrac{1}{2}$.
- $n = 3$: $a_3 = \dfrac{2}{9\pi}$, $b_3 = \dfrac{2 - \pi}{3\pi}$.

**Verificación (Python / SymPy):**
Verificado simbólicamente con `sympy.integrate`: `a0 = 3 - pi/2`, `an = (1 - (-1)**n)/(pi*n**2)` y `bn = (-(-1)**n + (-1)**n*pi + 1)/(pi*n)`, coincidentes término a término. Además, la tasa de decaimiento $a_n \sim O(1/n^2)$ refleja la continuidad de la parte par, mientras que $b_n \sim O(1/n)$ refleja los saltos de discontinuidad.

**Errores típicos:**
- Olvidar dividir $a_0$ por $2$ al escribir el término independiente (poner $3 - \pi/2$ en lugar de $3/2 - \pi/4$).
- Evaluar erróneamente $\cos(-n\pi)$ como $-(-1)^n$; el coseno es par, por lo que $\cos(-n\pi) = \cos(n\pi) = (-1)^n$.
- No revisar signos al aplicar el límite inferior en la integración por partes de $-(2-x)\frac{\cos(nx)}{n}$.

</details>

> 📚 **Fuente:** `FourierSeries - 1.pdf` (pp. 1–39); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 10.1–10.2 (PDF pp. 525–532 / libro pp. 491–498); `TP5 AM IV 2022.pdf` (p. 1); Banco de finales (Dic 2025, Ej. 5.a).
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 5](#final-2026-12-ej5), [Final Feb 2026 — Ej. 5](#final-2026-02-ej5), [Final Dic 2025 — Ej. 5](#final-2025-12-ej5), [Final Feb 2025 (1.°) — Ej. 5](#final-2025-02a-ej5), [Final Dic 2024 — Ej. 5](#final-2024-12-ej5), [Final Nov 2024 — Ej. 5](#final-2024-11-ej5), [Final 27/02/2024 — Ej. 5](#final-2024-02b-ej5), [Final 25/07/2023 — Ej. 5](#final-2023-07b-ej5), [Final 01/07/2023 — Ej. 5](#final-2023-07a-ej5), [Final 29/06/2021 — Ej. 4](#final-2021-06-ej4), [Anexo B — Ej. 5](#final-anexo-b-ej5)

---

## 4.2 Convergencia (Dirichlet), extensión periódica, fenómeno de Gibbs y suma de series numéricas {#tema-u4-convergencia-gibbs-sumas}

**Palabras clave:** condiciones de Dirichlet, continuidad por tramos, convergencia puntual, puntos remotos, fenómeno de Gibbs, suma de series numéricas | **Requisitos previos:** [Coeficientes de Fourier](#tema-u4-ortogonalidad-coeficientes)

### Intuición ingenieril
Calcular los coeficientes $a_n, b_n$ garantiza una **asociación formal** $f(x) \sim S(x)$, pero un ingeniero necesita saber **a qué valor exacto converge la serie** en cada punto (especialmente cuando la señal tiene saltos bruscos) y qué ocurre al truncarla en un procesador o filtro con un número finito $N$ de armónicos. El Teorema de Dirichlet responde la primera pregunta y el fenómeno de Gibbs explica la sobreoscilación inevitable cerca de cada discontinuidad.

### Condiciones de Dirichlet y Teorema de Convergencia
Una función $f(x)$ definida en $[-L, L]$ se dice **continua por tramos** (o seccionalmente continua) si puede dividirse en un número finito de subintervalos en los que es continua y posee límites laterales finitos en todos sus extremos.

::: formula {#form-u4-dirichlet}
**Teorema de Convergencia de Fourier (Condiciones de Dirichlet)**

Si $f$ y $f'$ son **continuas por tramos** en el intervalo $(-L, L)$ (condiciones *suficientes*, no necesarias), entonces la serie de Fourier de la extensión periódica $\tilde{f}$ de período $T = 2L$ converge en **todo** $x \in \mathbb{R}$ al valor:
$$S(x) = \frac{\tilde{f}(x^+) + \tilde{f}(x^-)}{2}$$

En particular:
1. En todo punto $x_0$ donde $\tilde{f}$ es **continua**: $S(x_0) = \tilde{f}(x_0)$.
2. En todo punto $x_0$ de **discontinuidad de salto finito** (incluidos los extremos $x_0 = (2k+1)L$):
   $$S(x_0) = \frac{\tilde{f}(x_0^+) + \tilde{f}(x_0^-)}{2}$$

| Símbolo | Significado matemático / físico | Unidades típicas | Dominio / restricciones |
| --- | --- | --- | --- |
| $\tilde{f}(x)$ | Extensión periódica de $f$ con período $T = 2L$ | mismas que $f$ | $\tilde{f}(x + 2kL) = f(x)$, $k \in \mathbb{Z}$ |
| $\tilde{f}(x_0^+), \tilde{f}(x_0^-)$ | Límites laterales por derecha e izquierda en $x_0$ | mismas que $f$ | Deben existir y ser finitos |
| $S(x)$ | Límite puntual de la serie de Fourier en $x$ | mismas que $f$ | Promedio de los límites laterales |
| $f'$ | Derivada primera de $f$ | $f$ / unidad de $x$ | Continua por tramos en $(-L, L)$ |
:::

> **⚠️ Trampa de examen — Evaluación en puntos remotos y el clásico $x = 3{,}14$:**
> Cuando un final pide el valor de la serie en puntos como $x = 150\pi$, $x = -5\pi/4$, $x = -15\pi$ o $x = 3{,}14$, **NO** se debe reemplazar directamente en la serie infinita ni asumir que $3{,}14 = \pi$. El procedimiento seguro es:
> 1. **Reducir por periodicidad:** hallar $x_0 = x - kT$ ($k \in \mathbb{Z}$) tal que $x_0 \in [-L, L]$.
> 2. **Verificar con precisión si $x_0$ es punto interior continuo o frontera/salto:** como $\pi \approx 3{,}14159$, el punto $x = 3{,}14$ es **estrictamente menor que $\pi$**, por lo que cae dentro del tramo continuo $(0, \pi)$ y **NO** en el salto $x = \pi$.
> 3. Si cae en un salto, graficar los períodos vecinos con **círculos abiertos** en ambos límites laterales y promediar; el resultado se indica con un **círculo lleno**.

> **⚠️ Trampa de examen — Condiciones suficientes vs. necesarias:**
> Al igual que en [Existencia y Unicidad](#tema-u1-pvi-existencia-unicidad) y en la [existencia de Laplace](#form-u3-existencia), las condiciones de Dirichlet son **suficientes**, no necesarias: una función puede no tener derivada continua por tramos en algún punto aislado y aun así admitir una serie de Fourier convergente.

![Extensión periódica de la función del Final Dic 2025 Ej. 5 con círculos abiertos en límites laterales y círculos llenos en los puntos medios de Dirichlet](../assets/u04_fig02_extension_periodica_dirichlet.svg){#fig-u4-02}
*Figura 4.2 — Extensión periódica ($T = 2\pi$) del [Ejercicio 4.1](#ej-u4-01) en $[-3\pi, 3\pi]$. Los círculos abiertos marcan los límites laterales $\tilde{f}(x_0^-)$ y $\tilde{f}(x_0^+)$; los círculos llenos rojos marcan el valor exacto $S(x_0)$ fijado por Dirichlet en los saltos ($3/2$ en $2k\pi$ y $(3-\pi)/2 \approx -0{,}071$ en $(2k+1)\pi$). El punto verde muestra que $x = 3{,}14 < \pi$ permanece en el tramo continuo.*

### Fenómeno de Gibbs
Cuando se aproxima una función con **discontinuidad de salto** mediante sumas parciales $S_N(t)$ de su serie de Fourier (por ejemplo, la onda cuadrada impar $f(t) = -1$ en $(-\pi, 0)$ y $+1$ en $(0, \pi)$, cuya serie es $S(t) = \dfrac{4}{\pi}\displaystyle\sum_{k=0}^{\infty}\dfrac{\operatorname{sen}((2k+1)t)}{2k+1}$):
- Lejos de los saltos, las oscilaciones disminuyen y $S_N(t)$ se pega a $f(t)$ conforme crece el armónico máximo $N$.
- Inmediatamente al lado de cada discontinuidad aparece un **sobrepico (*overshoot*) y subpico (*undershoot*)** que se estrecha y se aproxima hacia el salto, pero **su altura NO tiende a cero cuando $N \to \infty$**.
- Para un salto total de magnitud $\Delta = \lvert \tilde{f}(t_0^+) - \tilde{f}(t_0^-) \rvert$, el sobrepico asintótico tiende a aproximadamente un **$\mathbf{8{,}95\%}$ (≈ 9%) del salto total** por encima del valor superior (y lo mismo por debajo del inferior).
- En la onda cuadrada unitaria $\pm 1$ ($\Delta = 2$), el primer máximo converge a:
  $$\frac{2}{\pi}\operatorname{Si}(\pi) = \frac{2}{\pi}\int_{0}^{\pi} \frac{\operatorname{sen} u}{u}\,du \approx 1{,}17898 \approx 1{,}179$$
  que excede al nivel $+1$ en $0{,}179 = \mathbf{8{,}95\%}$ del salto total $\Delta = 2$ (o $17{,}9\%$ respecto de la semiamplitud $1$).

![Fenómeno de Gibbs en la onda cuadrada impar con sumas parciales N=3, N=11 y N=51 y zoom en el sobrepico cerca de t=0](../assets/u04_fig03_fenomeno_gibbs.svg){#fig-u4-03}
*Figura 4.3 — Fenómeno de Gibbs en la onda cuadrada impar $f(t) = \pm 1$ para sumas parciales hasta los armónicos $N = 3, 11$ y $51$. El zoom en (B) demuestra que al aumentar $N$ el primer pico se desplaza hacia $t = 0^+$, pero su amplitud permanece clavada cerca de $1{,}179$ ($\approx 9\%$ del salto total $\Delta = 2$).*

### Evaluación puntual para sumar series numéricas (formato múltiple choice reciente)
Una vez obtenida la serie de Fourier $S(x)$ de una función $f(x)$ que satisface Dirichlet, evaluar la igualdad $S(x_0) = \dfrac{\tilde{f}(x_0^+) + \tilde{f}(x_0^-)}{2}$ en un punto estratégico ($x_0 = 0$, $\pi/2$ o $\pi$) donde los senos o cosenos valgan $0, 1$ o $(-1)^n$ transforma una serie numérica desconocida en una ecuación algebraica elemental.

---

### Ejercicio 4.2 — Convergencia en puntos remotos (Final Dic 2025, Ej. 5.b) y suma de serie numérica (Final 01/12/2026, Ej. 5.4) {#ej-u4-02}

**Enunciado:**
- **(a)** Para la serie de Fourier del [Ejercicio 4.1](#ej-u4-01), determine a qué valor exacto converge en: $x = 150\pi$, $x = -\dfrac{5\pi}{4}$, $x = -15\pi$ y $x = 3{,}14$.
- **(b)** Sabiendo que la serie de Fourier de $f(x) = \lvert x \rvert$ en $(-\pi, \pi)$ (período $2\pi$) es:
  $$\lvert x \rvert = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{\cos\bigl((2k+1)x\bigr)}{(2k+1)^2},$$
  evalúe la igualdad en un punto adecuado para hallar la suma exacta de $\displaystyle\sum_{k=0}^{\infty} \frac{1}{(2k+1)^2} = 1 + \frac{1}{9} + \frac{1}{25} + \frac{1}{49} + \cdots$

**Datos:** Período $T = 2\pi$ en ambos incisos; en (a) remitirse a la [Figura 4.2](#fig-u4-02).

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Inciso (a) — Reducción por periodicidad $T = 2\pi$ y Teorema de Dirichlet:**

Como $f$ y $f'$ son continuas por tramos en $(-\pi, \pi)$, rige la [Fórmula](#form-u4-dirichlet):

1. **$x = 150\pi$:**
   $$150\pi = 75 \cdot (2\pi) + 0 \implies x_0 = 0$$
   En $x_0 = 0$ hay discontinuidad de salto:
   $$\tilde{f}(0^-) = 1, \qquad \tilde{f}(0^+) = \lim_{x \to 0^+}(2 - x) = 2$$
   $$S(150\pi) = \frac{1 + 2}{2} = \frac{3}{2} = 1{,}5$$

2. **$x = -\dfrac{5\pi}{4}$:**
   Sumamos un período $2\pi = \dfrac{8\pi}{4}$:
   $$-\frac{5\pi}{4} + 2\pi = \frac{3\pi}{4} \in (0, \pi)$$
   En $x_0 = \dfrac{3\pi}{4}$ la función es continua sobre el tramo $2 - x$:
   $$S\!\left(-\frac{5\pi}{4}\right) = 2 - \frac{3\pi}{4} \approx -0{,}3562$$

3. **$x = -15\pi$:**
   Sumamos $8$ períodos ($16\pi$):
   $$-15\pi + 16\pi = \pi$$
   En $x_0 = \pi$ hay discontinuidad de salto entre el final de $(0, \pi)$ y el inicio del siguiente período (equivalente a $-\pi^+$):
   $$\tilde{f}(\pi^-) = \lim_{x \to \pi^-}(2 - x) = 2 - \pi, \qquad \tilde{f}(\pi^+) = \tilde{f}(-\pi^+) = 1$$
   $$S(-15\pi) = \frac{(2 - \pi) + 1}{2} = \frac{3 - \pi}{2} \approx -0{,}0708$$

4. **$x = 3{,}14$:**
   Dado que $0 < 3{,}14 < \pi \approx 3{,}14159$, el punto $x = 3{,}14$ es **interior al tramo continuo $(0, \pi)$** y no coincide con el salto en $\pi$:
   $$S(3{,}14) = f(3{,}14) = 2 - 3{,}14 = -1{,}14$$

**Inciso (b) — Deducción previa rápida y evaluación en $x = 0$:**

Primero verificamos la serie de $f(x) = \lvert x \rvert$ en $(-\pi, \pi)$ (función par $\implies b_n = 0$):
- $a_0 = \dfrac{2}{\pi}\displaystyle\int_0^\pi x\,dx = \dfrac{2}{\pi}\cdot\dfrac{\pi^2}{2} = \pi \implies \dfrac{a_0}{2} = \dfrac{\pi}{2}$.
- $a_n = \dfrac{2}{\pi}\displaystyle\int_0^\pi x\cos(nx)\,dx = \dfrac{2}{\pi}\left[\left[\dfrac{x\operatorname{sen}(nx)}{n}\right]_0^\pi - \dfrac{1}{n}\int_0^\pi \operatorname{sen}(nx)\,dx\right] = \dfrac{2}{\pi n^2}\bigl[\cos(n\pi) - 1\bigr] = \dfrac{2\bigl((-1)^n - 1\bigr)}{\pi n^2}$.
- Para $n$ par, $a_n = 0$; para $n = 2k + 1$ impar, $a_{2k+1} = -\dfrac{4}{\pi(2k+1)^2}$.

Como $f(x) = \lvert x \rvert$ es continua en $x = 0$ (y su extensión periódica es continua en todo $\mathbb{R}$), por Dirichlet la serie converge puntualmente a $\lvert 0 \rvert = 0$ en $x_0 = 0$. Sustituyendo $x = 0$ (donde $\cos(0) = 1$):
$$0 = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{1}{(2k+1)^2}$$
Despejando la suma:
$$\frac{4}{\pi}\sum_{k=0}^{\infty} \frac{1}{(2k+1)^2} = \frac{\pi}{2} \implies \sum_{k=0}^{\infty} \frac{1}{(2k+1)^2} = \frac{\pi}{2}\cdot\frac{\pi}{4} = \frac{\pi^2}{8}$$

*(Observación extra: evaluar en $x = \pi$ también funciona porque $\cos((2k+1)\pi) = -1$ y $\lvert\pi\rvert = \pi$, dando $\pi = \frac{\pi}{2} + \frac{4}{\pi}\sum \frac{1}{(2k+1)^2} \implies \frac{\pi^2}{8}$.)*

**Verificación (Python / NumPy):**
- Valores del inciso (a): `2 - 3*pi/4 = -0.3562`, `(3 - pi)/2 = -0.0708`, `2 - 3.14 = -1.14`.
- Serie del inciso (b): $\pi^2 / 8 \approx 1{,}23370055$, y sumando los primeros $1000$ términos $\sum_{k=0}^{999} 1/(2k+1)^2 \approx 1{,}23345055$ (error $< 3 \times 10^{-4}$).

**Errores típicos:**
- Redondear $\pi \approx 3{,}14$ y responder el promedio lateral $(3-\pi)/2$ para $x = 3{,}14$ (error clásico de examen UCASAL).
- Olvidar sumar/restar múltiplos **enteros** de $T = 2\pi$ (no de $\pi$) al reducir $x$ al intervalo base.
- En el inciso (b), confundir la serie de impares $\pi^2/8$ con la serie de todos los enteros $\sum_{n=1}^{\infty} 1/n^2 = \pi^2/6$ (relacionadas por $\frac{3}{4}\cdot\frac{\pi^2}{6} = \frac{\pi^2}{8}$).

</details>

> 📚 **Fuente:** `FourierSeries-2.pdf` (pp. 18–30); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 10.2 (PDF pp. 532–534 / libro pp. 498–500); Banco de finales (Dic 2025 Ej. 5.b; 01/12/2026 Ej. 5.4).
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 5](#final-2026-12-ej5), [Final Dic 2025 — Ej. 5](#final-2025-12-ej5), [Final Feb 2025 (1.°) — Ej. 5](#final-2025-02a-ej5), [Final Nov 2024 — Ej. 5](#final-2024-11-ej5), [Final 27/02/2024 — Ej. 5](#final-2024-02b-ej5), [Final 25/07/2023 — Ej. 5](#final-2023-07b-ej5), [Final 01/07/2023 — Ej. 5](#final-2023-07a-ej5), [Final 13/12/2022 — Ej. 4](#final-2022-12-ej4), [Final 22/02/2022 — Ej. 4](#final-2022-02-ej4)

---

## 4.3 Simetrías, transformación de señales y desarrollos de medio intervalo {#tema-u4-simetrias-medio-intervalo}

**Palabras clave:** función par, función impar, simetría oculta, corrimiento vertical, serie de cosenos, serie de senos, medio intervalo | **Requisitos previos:** [Coeficientes de Fourier](#tema-u4-ortogonalidad-coeficientes), [Convergencia de Dirichlet](#tema-u4-convergencia-gibbs-sumas)

### Intuición ingenieril
Calcular tres integrales ($a_0, a_n, b_n$) por partes sobre $[-L, L]$ duplica el trabajo algebraico y multiplica las chances de cometer un error de signo en un examen de 2 horas. Explotar la **paridad** de la señal —o **desplazarla verticalmente** para revelar una simetría oculta— anula automáticamente la mitad de los coeficientes y reduce el intervalo de integración a $(0, L)$. Cuando una función solo está definida en $(0, L)$, nosotros *elegimos* cómo reflejarla hacia $(-L, 0)$ para obtener una serie pura de cosenos o de senos.

### Propiedades de paridad y tabla de integración simétrica
- **$f$ es par** si $f(-x) = f(x)$ $\forall x$: su gráfica es simétrica respecto al eje $y$, y $\int_{-L}^{L} f(x)\,dx = 2\int_{0}^{L} f(x)\,dx$.
- **$f$ es impar** si $f(-x) = -f(x)$ $\forall x$: su gráfica es simétrica respecto al origen, y $\int_{-L}^{L} f(x)\,dx = 0$.
- **Álgebra de paridades:** $(\text{par})(\text{par}) = \text{par}$, $(\text{impar})(\text{impar}) = \text{par}$, $(\text{par})(\text{impar}) = \text{impar}$.
- Como $\cos(n\pi x/L)$ es **par** y $\operatorname{sen}(n\pi x/L)$ es **impar**, en un intervalo simétrico $(-L, L)$ ocurre la simplificación exacta resumida abajo.

::: formula {#form-u4-simetrias-medio-intervalo}
**Simplificación por simetría y desarrollos de medio intervalo en $(0, L)$**

| Tipo de función / extensión | Coeficientes nulos | Coeficientes a calcular | Serie resultante (período $T = 2L$) |
| --- | --- | --- | --- |
| **$f$ par** en $(-L, L)$ (o ext. par) | $b_n = 0$ | $a_0 = \dfrac{2}{L}\displaystyle\int_0^L f(x)\,dx$, $\quad a_n = \dfrac{2}{L}\displaystyle\int_0^L f(x)\cos\!\left(\frac{n\pi x}{L}\right)dx$ | $\dfrac{a_0}{2} + \displaystyle\sum_{n=1}^\infty a_n \cos\!\left(\frac{n\pi x}{L}\right)$ *(cosenos)* |
| **$f$ impar** en $(-L, L)$ (o ext. impar) | $a_0 = 0,\ a_n = 0$ | $b_n = \dfrac{2}{L}\displaystyle\int_0^L f(x)\operatorname{sen}\!\left(\frac{n\pi x}{L}\right)dx$ | $\displaystyle\sum_{n=1}^\infty b_n \operatorname{sen}\!\left(\frac{n\pi x}{L}\right)$ *(senos)* |
| **Onda con simetría oculta** ($f(t) = c + g(t)$) | Según paridad de $g$ | $c = \text{valor medio}$; calcular solo la serie de $g(t)$ | $f(t) \sim c + S_g(t)$ |

| Símbolo | Significado matemático / físico | Unidades típicas | Dominio / restricciones |
| --- | --- | --- | --- |
| $L$ | Longitud del medio intervalo $(0, L)$ | rad, m o s | $L > 0$; extensión tiene período $T = 2L$ |
| $c$ | Desplazamiento vertical (componente DC) | mismas que $f(t)$ | Se resta para centrar $g(t) = f(t) - c$ |
| $g(t)$ | Señal centrada con simetría par o impar | mismas que $f(t)$ | $g(-t) = \pm g(t)$ en $(-L, L)$ |
:::

### Estrategia para transformar señales desplazadas (simetría oculta)
Ante una onda cuadrada que oscila entre $0$ y $A$ (por ejemplo $[0, 2]$ o $[0, 10\text{ V}]$):
1. Restar el valor medio $c = \dfrac{A}{2}$ definiendo $g(t) = f(t) - c$, que ahora oscila simétricamente entre $-\dfrac{A}{2}$ y $+\dfrac{A}{2}$.
2. Si $g(t)$ es **impar** (lo habitual cuando el salto está en $t = 0$), calcular únicamente $b_n = \dfrac{2}{L}\displaystyle\int_0^L g(t)\operatorname{sen}\!\left(\frac{n\pi t}{L}\right)dt$.
3. Reconstruir sumando $c$ al final: $f(t) = c + g(t) \sim c + \displaystyle\sum_{n=1}^{\infty} b_n \operatorname{sen}\!\left(\frac{n\pi t}{L}\right)$. *(Nótese que $c = a_0/2$ exacto).*

> **⚠️ Trampa de examen — Extensión par vs. impar en los extremos $t = 0$ y $t = L$:**
> En un desarrollo de **medio intervalo** sobre $(0, L)$, el período de la extensión es **$T = 2L$** (¡no $L$!).
> - En la **extensión impar (senos)**, la serie vale obligatoriamente **$0$** en $t = 0, \pm L, \pm 2L, \dots$, incluso si $f(0^+) \neq 0$ (como ocurre en $f(t) = 3 - t$ en $(0, 3)$, donde $f(0^+) = 3$ genera un salto de $-3$ a $+3$).
> - En la **extensión par (cosenos)**, la serie une los tramos reflejados en espejo, preservando continuidad cuando $f$ es continua en $[0, L]$, por lo que converge más rápido ($O(1/n^2)$ frente a $O(1/n)$).

![Corrimiento vertical de onda cuadrada para forzar simetría impar y comparación de extensiones par e impar en medio intervalo](../assets/u04_fig04_simetria_y_medio_intervalo.svg){#fig-u4-04}
*Figura 4.4 — (A) Transformación vertical de la onda cuadrada $f(t) \in \{0, 2\}$ restando su valor medio $c = 1$ para obtener $g(t) = f(t) - 1$ impar (solo $b_n$). (B) Para $f(t) = 3 - t$ en $(0, 3)$, la extensión par (cosenos, azul) resulta continua en todo $\mathbb{R}$, mientras que la extensión impar (senos, roja) presenta saltos en $t = 6k$ donde la serie converge a $0$.*

---

### Ejercicio 4.3 — Onda cuadrada desplazada (Final 13/12/2022, Ej. 4.b–c) y medio intervalo (Final Nov 2024, Ej. 5) {#ej-u4-03}

**Enunciado:**
- **(a)** Dada la onda cuadrada periódica de período $T = 2\pi$ definida en $(-\pi, \pi)$ por $f(t) = 0$ si $-\pi < t < 0$ y $f(t) = 2$ si $0 < t < \pi$, obtenga su serie de Fourier aprovechando su simetría oculta.
- **(b)** Para $f(t) = 3 - t$ definida en $(0, 3)$, halle tanto el **desarrollo en serie de senos** (extensión impar) como el **desarrollo en serie de cosenos** (extensión par) e indique a qué valor converge cada serie en $t = 0$.

**Datos:** En (a), $L = \pi$ y valor medio $c = 1$. En (b), $L = 3$ y período extendido $T = 2L = 6$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Inciso (a) — Onda cuadrada desplazada ($f(t) \in \{0, 2\}$):**

1. **Corrimiento vertical:** definimos $g(t) = f(t) - 1$:
   $$g(t) = \begin{cases} -1 & \text{si } -\pi < t < 0,\\ +1 & \text{si } 0 < t < \pi. \end{cases}$$
   Se comprueba que $g(-t) = -g(t)$ para todo $t \in (-\pi, \pi)$ no nulo; por lo tanto **$g$ es impar**, lo que implica $a_{0,g} = 0$ y $a_{n,g} = 0$ para todo $n \ge 1$.

2. **Cálculo de $b_n$ (con $L = \pi$):**
   $$b_n = \frac{2}{\pi}\int_{0}^{\pi} 1\cdot\operatorname{sen}(nt)\,dt = \frac{2}{\pi}\left[-\frac{\cos(nt)}{n}\right]_{0}^{\pi} = \frac{2}{\pi n}\bigl[\cos(0) - \cos(n\pi)\bigr] = \frac{2\bigl(1 - (-1)^n\bigr)}{\pi n}$$
   Evaluando paridad:
   - Si $n = 2k$ (par): $1 - (-1)^{2k} = 0 \implies b_{2k} = 0$.
   - Si $n = 2k - 1$ (impar, $k \ge 1$): $1 - (-1)^{2k-1} = 2 \implies b_{2k-1} = \dfrac{4}{\pi(2k-1)}$.

3. **Reconstrucción de $f(t) = 1 + g(t)$:**
   $$f(t) \sim 1 + \frac{4}{\pi}\sum_{k=1}^{\infty} \frac{\operatorname{sen}\bigl((2k-1)t\bigr)}{2k - 1} = 1 + \frac{4}{\pi}\left(\operatorname{sen} t + \frac{\operatorname{sen} 3t}{3} + \frac{\operatorname{sen} 5t}{5} + \cdots\right)$$

**Inciso (b) — Medio intervalo para $f(t) = 3 - t$ en $(0, 3)$ ($L = 3$, $T = 6$):**

**1. Serie de senos (extensión impar):** $a_0 = 0$, $a_n = 0$, y:
$$b_n = \frac{2}{3}\int_{0}^{3} (3 - t)\operatorname{sen}\!\left(\frac{n\pi t}{3}\right)dt$$
Integración por partes: $u = 3 - t \implies du = -dt$; $dv = \operatorname{sen}\!\left(\dfrac{n\pi t}{3}\right)dt \implies v = -\dfrac{3}{n\pi}\cos\!\left(\dfrac{n\pi t}{3}\right)$:
$$b_n = \frac{2}{3}\left\{\left[-(3 - t)\frac{3}{n\pi}\cos\!\left(\frac{n\pi t}{3}\right)\right]_{0}^{3} - \frac{3}{n\pi}\int_{0}^{3}\cos\!\left(\frac{n\pi t}{3}\right)dt\right\}$$
La integral restante vale $\left[\dfrac{3}{n\pi}\operatorname{sen}\!\left(\dfrac{n\pi t}{3}\right)\right]_0^3 = 0$. Evaluando el borde en $t = 3$ (se anula $3-3=0$) y en $t = 0$ ($\cos 0 = 1$):
$$b_n = \frac{2}{3}\left[0 - \left(-3\cdot\frac{3}{n\pi}\cdot 1\right)\right] = \frac{2}{3}\cdot\frac{9}{n\pi} = \frac{6}{n\pi}$$
Serie de senos resultante:
$$f_S(t) \sim \frac{6}{\pi}\sum_{n=1}^{\infty} \frac{1}{n}\operatorname{sen}\!\left(\frac{n\pi t}{3}\right)$$
**Convergencia en $t = 0$:** todos los términos $\operatorname{sen}(0) = 0$, por lo que $f_S(0) = 0$ (coincide con el promedio de salto $\frac{-3 + 3}{2} = 0$ visto en la [Figura 4.4](#fig-u4-04)).

**2. Serie de cosenos (extensión par):** $b_n = 0$, y:
$$a_0 = \frac{2}{3}\int_{0}^{3}(3 - t)\,dt = \frac{2}{3}\left[3t - \frac{t^2}{2}\right]_{0}^{3} = \frac{2}{3}\left(9 - \frac{9}{2}\right) = \frac{2}{3}\cdot\frac{9}{2} = 3 \implies \frac{a_0}{2} = \frac{3}{2}$$
Para $n \ge 1$:
$$a_n = \frac{2}{3}\int_{0}^{3}(3 - t)\cos\!\left(\frac{n\pi t}{3}\right)dt$$
Integración por partes: $u = 3 - t \implies du = -dt$; $dv = \cos\!\left(\dfrac{n\pi t}{3}\right)dt \implies v = \dfrac{3}{n\pi}\operatorname{sen}\!\left(\dfrac{n\pi t}{3}\right)$:
$$a_n = \frac{2}{3}\left\{\underbrace{\left[(3 - t)\frac{3}{n\pi}\operatorname{sen}\!\left(\frac{n\pi t}{3}\right)\right]_{0}^{3}}_{0} + \frac{3}{n\pi}\int_{0}^{3}\operatorname{sen}\!\left(\frac{n\pi t}{3}\right)dt\right\}$$
$$a_n = \frac{2}{n\pi}\left[-\frac{3}{n\pi}\cos\!\left(\frac{n\pi t}{3}\right)\right]_{0}^{3} = \frac{6}{n^2\pi^2}\bigl[\cos(0) - \cos(n\pi)\bigr] = \frac{6\bigl(1 - (-1)^n\bigr)}{\pi^2 n^2}$$
Para $n = 2k$ (par), $a_{2k} = 0$; para $n = 2k - 1$ (impar, $k \ge 1$), $a_{2k-1} = \dfrac{12}{\pi^2(2k-1)^2}$.
Serie de cosenos resultante:
$$f_C(t) \sim \frac{3}{2} + \frac{12}{\pi^2}\sum_{k=1}^{\infty} \frac{1}{(2k-1)^2}\cos\!\left(\frac{(2k-1)\pi t}{3}\right)$$
**Convergencia en $t = 0$:** la extensión par es continua en $t = 0$, así que $f_C(0) = f(0) = 3$. *(Bonus: igualando $3 = \frac{3}{2} + \frac{12}{\pi^2}\sum_{k=1}^{\infty}\frac{1}{(2k-1)^2}$ se reconfirma $\sum \frac{1}{(2k-1)^2} = \frac{\pi^2}{8}$.)*

**Verificación (Python / SymPy):**
Verificado simbólicamente con `sympy.integrate`: `b_n = 6/(pi*n)`, `a_0 = 3`, `a_n = 6*(1 - (-1)**n)/(pi**2*n**2)`. Chequeo rápido de convergencia en $t = 0$ para $f_C$: $\frac{3}{2} + \frac{12}{\pi^2}\cdot\frac{\pi^2}{8} = \frac{3}{2} + \frac{3}{2} = 3$.

**Errores típicos:**
- En ondas desplazadas $[0, 2]$, olvidar re-sumar la constante $c = 1$ al final o calcular $a_0/2$ en el intervalo $[0, \pi]$ sin dividir por $L = \pi$.
- Usar $\dfrac{n\pi t}{6}$ en lugar de $\dfrac{n\pi t}{3}$ en medio intervalo $(0, 3)$ (confundir $L = 3$ con $T = 6$).
- Afirmar que la serie de senos converge a $f(0) = 3$ en $t = 0$ sin advertir el salto impuesto por la reflexión impar.

</details>

> 📚 **Fuente:** `FourierSeries-2.pdf` (pp. 5–17, 31–36); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 10.3 (PDF pp. 535–539 / libro pp. 501–505); `TP5 AM IV 2022.pdf` (p. 1); Banco de finales (Dic 2022 Ej. 4; Nov 2024 Ej. 5).
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 4](#final-2026-12-ej4), [Final 01/12/2026 — Ej. 5](#final-2026-12-ej5), [Final Feb 2026 — Ej. 5](#final-2026-02-ej5), [Final Nov 2024 — Ej. 5](#final-2024-11-ej5), [Final 06/02/2024 — Ej. 5](#final-2024-02a-ej5), [Final Nov 2023 — Ej. 5](#final-2023-11-ej5), [Final 13/12/2022 — Ej. 4](#final-2022-12-ej4), [Final 22/02/2022 — Ej. 4](#final-2022-02-ej4), [Final 29/06/2021 — Ej. 4](#final-2021-06-ej4)

---

## 4.4 Aplicación a EDO con fuerza impulsora periódica {#tema-u4-fuerza-impulsora-periodica}

**Palabras clave:** fuerza impulsora periódica, igualación armónica, respuesta estacionaria, filtrado armónico, chequeo de no resonancia | **Requisitos previos:** [Movimiento forzado y resonancia pura](#tema-u2-masa-resorte-forzado-lrc), [Coeficientes de Fourier](#tema-u4-ortogonalidad-coeficientes), [Medio intervalo](#tema-u4-simetrias-medio-intervalo)

### Intuición ingenieril
En la Unidad 2 resolvimos el oscilador masa-resorte $mx'' + kx = F(t)$ únicamente cuando $F(t)$ era una senoide pura ([Fórmula](#form-u2-forzado-resonancia)). En la práctica, las cargas mecánicas o señales digitales que excitan un sistema suelen ser periódicas no sinusoidales (triangulares, cuadradas, pulsos). Gracias al **principio de superposición** lineal, al expandir $F(t)$ en serie de Fourier se convierte una sola fuerza compleja en una suma infinita de senoides simples; la respuesta estacionaria $x_p(t)$ se obtiene resolviendo armónico por armónico e identificando inmediatamente si alguno coincide con la frecuencia natural $\omega_0 = \sqrt{k/m}$ (**resonancia en un armónico superior**).

::: formula {#form-u4-fuerza-impulsora}
**Solución estacionaria de $mx'' + kx = F(t)$ ante fuerza periódica (sin amortiguamiento)**

Si $F(t) \sim \dfrac{a_0}{2} + \displaystyle\sum_{n=1}^{\infty}\bigl[a_n\cos(\omega_n t) + b_n\operatorname{sen}(\omega_n t)\bigr]$ con $\omega_n = \dfrac{n\pi}{L}$ y **no hay resonancia** ($\omega_n \neq \omega_0 = \sqrt{k/m}$ para todo $n \ge 1$):

$$x_p(t) = \frac{a_0}{2k} + \sum_{n=1}^{\infty} \frac{a_n\cos(\omega_n t) + b_n\operatorname{sen}(\omega_n t)}{k - m\omega_n^2}$$

La solución general es $x(t) = x_c(t) + x_p(t) = c_1\cos(\omega_0 t) + c_2\operatorname{sen}(\omega_0 t) + x_p(t)$.

| Símbolo | Significado matemático / físico | Unidades típicas | Dominio / restricciones |
| --- | --- | --- | --- |
| $m$ | Masa del oscilador | kg (o slug) | $m > 0$ |
| $k$ | Constante elástica del resorte | N/m (o lb/pie) | $k > 0$ |
| $\omega_0 = \sqrt{k/m}$ | Frecuencia natural del sistema libre | rad/s | Si $\exists n_0 : \omega_{n_0} = \omega_0 \implies$ **resonancia** |
| $\omega_n = n\pi/L$ | Frecuencia angular del $n$-ésimo armónico de $F$ | rad/s | $n \in \mathbb{N}$, $T = 2L > 0$ |
| $k - m\omega_n^2$ | Denominador de impedancia mecánica del armónico $n$ | N/m | Debe ser $\neq 0$; decae como $O(n^2)$ |
| $x_p(t)$ | Respuesta particular periódica (estacionaria) | m (o pies) | Más suave que $F$ (amplitud extra $\sim 1/n^2$) |
:::

---

### Demostración obligatoria #13 — Método de fuerza impulsora periódica en $mx'' + kx = F(t)$ ("Hoja en Blanco")

**Hipótesis:**
1. $m > 0$, $k > 0$ ($\omega_0 = \sqrt{k/m}$).
2. $F(t)$ es una fuerza externa periódica de período $T = 2L$ que satisface las [condiciones de Dirichlet](#form-u4-dirichlet).
3. Se busca una solución particular periódica $x_p(t)$ de período $2L$ cuya serie admita derivación término a término dos veces.
4. No existe resonancia pura: $\omega_n = \dfrac{n\pi}{L} \neq \omega_0$ para todo $n \in \mathbb{N}$ (equivalente a $k - m\omega_n^2 \neq 0$).

**Paso 1 — Expansión en serie de Fourier de la fuerza externa $F(t)$:**
$$F(t) = \frac{a_0}{2} + \sum_{n=1}^{\infty}\bigl[a_n\cos(\omega_n t) + b_n\operatorname{sen}(\omega_n t)\bigr], \qquad \omega_n = \frac{n\pi}{L}$$
donde $a_0, a_n, b_n$ se obtienen mediante las fórmulas de Euler-Fourier ([Fórmula](#form-u4-serie-fourier)).

**Paso 2 — Propuesta (ansatz) de la solución particular $x_p(t)$:**
Por el método de coeficientes indeterminados extendido a una suma infinita (dado que la EDO carece de término en $x'$, no aparecen términos cruzados de fase entre seno y coseno para un mismo $\omega_n$):
$$x_p(t) = \frac{A_0}{2} + \sum_{n=1}^{\infty}\bigl[A_n\cos(\omega_n t) + B_n\operatorname{sen}(\omega_n t)\bigr]$$

**Paso 3 — Derivación término a término (primera y segunda derivada):**
$$x_p'(t) = \sum_{n=1}^{\infty}\bigl[-A_n\omega_n\operatorname{sen}(\omega_n t) + B_n\omega_n\cos(\omega_n t)\bigr]$$
$$x_p''(t) = \sum_{n=1}^{\infty}\bigl[-A_n\omega_n^2\cos(\omega_n t) - B_n\omega_n^2\operatorname{sen}(\omega_n t)\bigr]$$

**Paso 4 — Sustitución en la EDO e igualación armónico por armónico:**
Reemplazando $x_p''$ y $x_p$ en $mx_p''(t) + kx_p(t) = F(t)$:
$$\frac{kA_0}{2} + \sum_{n=1}^{\infty}\Bigl[(k - m\omega_n^2)A_n\cos(\omega_n t) + (k - m\omega_n^2)B_n\operatorname{sen}(\omega_n t)\Bigr] = \frac{a_0}{2} + \sum_{n=1}^{\infty}\bigl[a_n\cos(\omega_n t) + b_n\operatorname{sen}(\omega_n t)\bigr]$$
Por unicidad de la representación en serie de Fourier (consecuencia de la ortogonalidad demostrada en [§4.1](#tema-u4-ortogonalidad-coeficientes)), se igualan los coeficientes de cada armónico:
- Armónico $n = 0$: $\dfrac{kA_0}{2} = \dfrac{a_0}{2} \implies \dfrac{A_0}{2} = \dfrac{a_0}{2k}$.
- Armónico $n \ge 1$ (coseno): $(k - m\omega_n^2)A_n = a_n \implies A_n = \dfrac{a_n}{k - m\omega_n^2}$.
- Armónico $n \ge 1$ (seno): $(k - m\omega_n^2)B_n = b_n \implies B_n = \dfrac{b_n}{k - m\omega_n^2}$.

*(Observación — caso de resonancia: si para algún índice $n_0$ se cumple $k - m\omega_{n_0}^2 = 0$, es decir $\omega_{n_0} = \omega_0$, el término correspondiente de $x_p$ duplica una solución de la homogénea $x_c$ y se reemplaza por un término secular $\dfrac{t}{2m\omega_0}\bigl[a_{n_0}\operatorname{sen}(\omega_0 t) - b_{n_0}\cos(\omega_0 t)\bigr]$, provocando amplitud creciente.)*

**Paso 5 — Solución particular y solución general:**
$$x_p(t) = \frac{a_0}{2k} + \sum_{n=1}^{\infty} \frac{a_n\cos(\omega_n t) + b_n\operatorname{sen}(\omega_n t)}{k - m\omega_n^2}, \qquad x(t) = c_1\cos(\omega_0 t) + c_2\operatorname{sen}(\omega_0 t) + x_p(t) \qquad \blacksquare$$

> **Guion mental (5 pasos para el final):**
> 1. *Expandir $F(t)$* en serie de Fourier con $\omega_n = n\pi/L$.
> 2. *Proponer $x_p(t)$* con la misma forma armónica (incógnitas $A_0/2, A_n, B_n$).
> 3. *Derivar dos veces* término a término (baja un $-\omega_n^2$ en cada término).
> 4. *Sustituir e igualar por ortogonalidad* término a término $\to$ factor $(k - m\omega_n^2)$.
> 5. *Chequear no resonancia* ($k - m\omega_n^2 \neq 0\ \forall n$) y sumar $x_c(t)$ para la solución general.

> **Interpretación física de filtrado paso-bajo:** En el ejemplo de abajo, $F(t)$ es triangular (sus armónicos decaen como $1/n^2$). Al dividir por $k - m\omega_n^2 \sim -mn^2$, los armónicos de $x_p(t)$ decaen como **$1/n^4$** — ¡los vértices afilados desaparecen y casi toda la energía queda en la fundamental! Además, el signo de $k - m\omega_n^2$ determina la **fase** de cada armónico: si $m\omega_n^2 < k$ responde en fase; si $m\omega_n^2 > k$ responde en contrafase (invertido $180^\circ$).

![Fuerza impulsora periódica par y respuesta particular suavizada de x'' + 2x = F(t) del Final 01/12/2026 Ej. 4](../assets/u04_fig05_fuerza_impulsora_periodica.svg){#fig-u4-05}
*Figura 4.5 — Resolución visual del [Ejercicio 4.4](#ej-u4-04) (Final 01/12/2026, Ej. 4). (A) Fuerza impulsora triangular par $F(t)$ y su truncamiento a 3 armónicos impares ($n = 1, 3, 5$). (B) Respuesta particular $x_p(t)$ frente al equilibrio cuasiestático $F(t)/2$: el armónico $n = 1$ responde **en fase** ($2 - 1^2 = +1 > 0$), mientras que los armónicos $n \ge 3$ quedan invertidos ($2 - n^2 < 0$) y fuertemente atenuados ($O(1/n^4)$), suavizando por completo las esquinas.*

---

### Ejercicio 4.4 — EDO con fuerza impulsora periódica triangular (Final 01/12/2026, Ej. 4) {#ej-u4-04}

**Enunciado:** Resuelva la ecuación diferencial lineal:
$$x'' + 2x = F(t),$$
donde $F(t)$ es la extensión **par** y periódica de período $T = 2\pi$ de la función definida por $F(t) = t$ en $(0, \pi)$. Halle la solución particular $x_p(t)$, verifique si existe resonancia pura en algún armónico y escriba la solución general $x(t)$.

**Datos:** $m = 1$, $k = 2$, $\omega_0 = \sqrt{2}\text{ rad/s}$; $L = \pi \implies \omega_n = n$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**1. Solución complementaria $x_c(t)$:**
La ecuación homogénea asociada es $x'' + 2x = 0$, cuya ecuación auxiliar $r^2 + 2 = 0$ tiene raíces complejas conjugadas $r = \pm i\sqrt{2}$:
$$x_c(t) = c_1\cos\!\bigl(\sqrt{2}\,t\bigr) + c_2\operatorname{sen}\!\bigl(\sqrt{2}\,t\bigr)$$

**2. Serie de Fourier de la fuerza externa $F(t)$ (extensión par en $(-\pi, \pi)$):**
Al ser $F$ par, $b_n = 0$ para todo $n \ge 1$ y la extensión coincide con $F(t) = \lvert t \rvert$ en $(-\pi, \pi)$:
- **Coeficiente $a_0$:**
  $$a_0 = \frac{2}{\pi}\int_{0}^{\pi} t\,dt = \frac{2}{\pi}\left[\frac{t^2}{2}\right]_{0}^{\pi} = \frac{2}{\pi}\cdot\frac{\pi^2}{2} = \pi \implies \frac{a_0}{2} = \frac{\pi}{2}$$
- **Coeficientes $a_n$ ($n \ge 1$):** integrando por partes ($u = t, du = dt; dv = \cos(nt)\,dt, v = \frac{\operatorname{sen}(nt)}{n}$):
  $$a_n = \frac{2}{\pi}\left\{\underbrace{\left[t\frac{\operatorname{sen}(nt)}{n}\right]_{0}^{\pi}}_{0} - \frac{1}{n}\int_{0}^{\pi}\operatorname{sen}(nt)\,dt\right\} = \frac{2}{\pi n}\left[\frac{\cos(nt)}{n}\right]_{0}^{\pi} = \frac{2\bigl((-1)^n - 1\bigr)}{\pi n^2}$$
  - Si $n = 2k$ (par): $a_{2k} = 0$.
  - Si $n = 2k + 1$ (impar, $k \ge 0$): $a_{2k+1} = -\dfrac{4}{\pi(2k+1)^2}$.

Por lo tanto:
$$F(t) = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{\cos\bigl((2k+1)t\bigr)}{(2k+1)^2}$$

**3. Chequeo de no resonancia:**
Los armónicos presentes en $F(t)$ tienen frecuencias $\omega_{2k+1} = 2k + 1 \in \{1, 3, 5, \dots\}$. Como $\omega_0 = \sqrt{2} \approx 1{,}4142$ es **irracional**, nunca se cumple $(2k+1)^2 = 2$ para ningún entero $k \ge 0$. **No existe resonancia pura.**

**4. Determinación de la solución particular $x_p(t)$:**
Proponemos una serie de cosenos impares con la misma estructura:
$$x_p(t) = \frac{A_0}{2} + \sum_{k=0}^{\infty} A_{2k+1}\cos\bigl((2k+1)t\bigr)$$
Derivando dos veces término a término:
$$x_p''(t) = -\sum_{k=0}^{\infty} (2k+1)^2 A_{2k+1}\cos\bigl((2k+1)t\bigr)$$
Sustituyendo en $x_p'' + 2x_p = F(t)$:
$$A_0 + \sum_{k=0}^{\infty}\bigl[2 - (2k+1)^2\bigr]A_{2k+1}\cos\bigl((2k+1)t\bigr) = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^{\infty}\frac{\cos\bigl((2k+1)t\bigr)}{(2k+1)^2}$$
Igualando coeficiente a coeficiente:
- Término constante: $A_0 = \dfrac{\pi}{2} \implies \dfrac{A_0}{2} = \dfrac{\pi}{4}$.
- Armónicos impares ($n = 2k + 1$):
  $$\bigl[2 - (2k+1)^2\bigr]A_{2k+1} = -\frac{4}{\pi(2k+1)^2} \implies A_{2k+1} = \frac{-4}{\pi(2k+1)^2\bigl[2 - (2k+1)^2\bigr]} = \frac{4}{\pi(2k+1)^2\bigl[(2k+1)^2 - 2\bigr]}$$

Escribiendo explícitamente los primeros tres armónicos de $x_p(t)$:
- $k = 0$ ($n = 1$): $A_1 = \dfrac{4}{\pi \cdot 1 \cdot (1 - 2)} = -\dfrac{4}{\pi}$ *(mismo signo que $a_1 = -\frac{4}{\pi}$: en fase).*
- $k = 1$ ($n = 3$): $A_3 = \dfrac{4}{\pi \cdot 9 \cdot (9 - 2)} = +\dfrac{4}{63\pi}$ *(signo opuesto a $a_3$: fase invertida).*
- $k = 2$ ($n = 5$): $A_5 = \dfrac{4}{\pi \cdot 25 \cdot (25 - 2)} = +\dfrac{4}{575\pi}$.

**5. Solución general completa:**
$$x(t) = c_1\cos\!\bigl(\sqrt{2}\,t\bigr) + c_2\operatorname{sen}\!\bigl(\sqrt{2}\,t\bigr) + \frac{\pi}{4} + \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{\cos\bigl((2k+1)t\bigr)}{(2k+1)^2\bigl[(2k+1)^2 - 2\bigr]}$$

**Verificación (Python / NumPy):**
Verificado que `A_1 = -4/pi`, `A_3 = 4/(63*pi)`, `A_5 = 4/(575*pi)`. Al evaluar con $3$ armónicos se obtiene $x_p(0) \approx -0{,}4654$ y $x_p(\pi) \approx 2{,}0362$, frente a los valores con $50$ armónicos $-0{,}4645$ y $2{,}0353$ (error $< 0{,}001$, confirmando la rápida convergencia $O(1/n^4)$ ilustrada en la [Figura 4.5](#fig-u4-05)).

**Errores típicos:**
- Dividir $a_0$ por $2$ en lugar de dividir $\dfrac{a_0}{2}$ por $k = 2$ (poner $\pi/2$ en lugar de $\pi/4$ como término constante de $x_p$).
- Dejar un signo menos de más al cancelar $-4$ con $[2 - (2k+1)^2] = -[(2k+1)^2 - 2]$.
- Omitir la comprobación explícita de no resonancia ($\omega_n \neq \omega_0$ para todo $n$) exigida en los finales teóricos UCASAL.

</details>

> 📚 **Fuente:** `FourierSeries-2.pdf` (pp. 37–43); `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` Sec. 10.3 (PDF pp. 539–541 / libro pp. 505–507); `TP5 AM IV 2022.pdf` (p. 1); Banco de finales (01/12/2026, Ej. 4).
> 📝 **Evaluado en finales:** [Final 01/12/2026 — Ej. 4](#final-2026-12-ej4), [Final Feb 2025 (1.°) — Ej. 5](#final-2025-02a-ej5), [Final 06/02/2024 — Ej. 5](#final-2024-02a-ej5), [Final Nov 2023 — Ej. 5](#final-2023-11-ej5), [Final 25/07/2023 — Ej. 5](#final-2023-07b-ej5)

---

## Autoevaluación rápida — Unidad 4

**1. (V/F)** Si una función periódica $f$ de período $2\pi$ presenta un salto finito en $x = \pi$, la suma parcial $S_N(x)$ de su serie de Fourier aproxima sin sobrepico la señal en un entorno de $\pi$ a medida que $N \to \infty$.

<details class="solucion">
<summary>Ver respuesta y justificación</summary>

**Falso.** En el punto exacto $x = \pi$ la serie sí converge al promedio lateral $\frac{\tilde{f}(\pi^+) + \tilde{f}(\pi^-)}{2}$, pero en la vecindad inmediata del salto aparece el **fenómeno de Gibbs**: el sobrepico se desplaza hacia $x = \pi$ sin desaparecer y su altura tiende a aproximadamente el **$8{,}95\%$ del salto total** ($\approx 1{,}179$ para una onda cuadrada $\pm 1$, ver [Figura 4.3](#fig-u4-03)).

</details>

**2. (Conceptual)** Si se requiere desarrollar $f(t) = t + 1$ definida en $(0, 2)$ en una **serie de senos**, ¿cuál es el período $T$ de la extensión, qué coeficientes se anulan y cuánto vale la serie en $t = 0$ y $t = 2$?

<details class="solucion">
<summary>Ver respuesta y justificación</summary>

El medio intervalo es $L = 2$, por lo que la extensión impar tiene período **$T = 2L = 4$** y frecuencias $\omega_n = \frac{n\pi}{2}$. Se anulan **$a_0 = 0$ y $a_n = 0$** para todo $n \ge 1$. Como toda serie de senos se anula en $t = 2k$ ($k \in \mathbb{Z}$), la serie converge a **$0$** tanto en $t = 0$ como en $t = 2$ (aunque $f(0^+) = 1$ y $f(2^-) = 3$).

</details>

**3. (Múltiple choice)** En el oscilador $x'' + 9x = F(t)$, donde $F(t)$ es una onda cuadrada impar de período $T = 2\pi$ ($F(t) \sim \frac{4}{\pi}\sum_{k=1}^{\infty}\frac{\operatorname{sen}((2k-1)t)}{2k-1}$), ¿qué fenómeno ocurre en la solución?
- A) No hay resonancia porque $F$ es impar.
- B) Hay resonancia pura excitada por el **tercer armónico ($n = 3$)** porque $\omega_3 = 3 = \omega_0$.
- C) Hay resonancia en todos los armónicos pares.

<details class="solucion">
<summary>Ver respuesta y justificación</summary>

**Respuesta correcta: B.** La frecuencia natural es $\omega_0 = \sqrt{9} = 3\text{ rad/s}$. Como $F(t)$ solo contiene armónicos impares $\omega_{2k-1} = 2k - 1 \in \{1, 3, 5, \dots\}$ con $b_3 = \frac{4}{3\pi} \neq 0$, el denominador $k - m\omega_3^2 = 9 - 9 = 0$ se anula en $n = 3$, produciendo resonancia pura secular proporcional a $t\cos(3t)$.

</details>

**4. (V/F)** Si se satisface la serie de Fourier de $f$ en $(-L, L)$ con $f$ y $f'$ continuas por tramos, entonces en un punto remoto $x = x_0$ siempre se puede sustituir $x_0$ directamente en la fórmula de $f$ definida en $(-L, L)$.

<details class="solucion">
<summary>Ver respuesta y justificación</summary>

**Falso.** Primero hay que reducir $x_0$ por periodicidad ($x_0' = x_0 - kT \in [-L, L]$) y recién después evaluar $\tilde{f}$; además, si $x_0'$ coincide con una discontinuidad de salto (incluidos los extremos $\pm L$), se debe calcular el **promedio lateral** $\frac{\tilde{f}(x_0'^+) + \tilde{f}(x_0'^-)}{2}$ ([Fórmula](#form-u4-dirichlet)).

</details>
