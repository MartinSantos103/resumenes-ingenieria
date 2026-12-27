# Exámenes Finales Resueltos

> **Alcance y organización:** Recopilación cronológica (del más reciente al más antiguo) de los **15 exámenes finales completos (2021–2026) + 2 fragmentos anexos** (**84 consignas** en total), filtrados estrictamente para **Ingeniería en Informática (UCASAL)** según `00_REGLAS_MATERIA.md`. Se omiten únicamente los incisos exclusivos de otras carreras (Ley de Torricelli / desagote de tanques y ecuación de transmisión de calor).
>
> **Regla anti-duplicación:** Las demostraciones teóricas y los ejercicios prácticos ya desarrollados íntegramente en las Unidades 1–5 **no se repiten**: cada consigna incluye su **hoja de ruta de examen** (hipótesis, guion mental, trampas frecuentes y resultado verificado) con enlaces exactos a `#tema-`, `#form-`, `#fig-` y `#ej-`. Todo ejercicio práctico nuevo se resuelve paso a paso y está verificado con Python (`sympy`).
>
> **Erratas históricas documentadas del banco impreso:**
> - **Final Feb 2026 (Ej. 1.a):** mezcla `a(x)` y `b(t)` $\to$ leer como $b(x)$ (también se comenta el caso paramétrico).
> - **Final Nov 2023 (Ej. 1.a):** imprime $b(y)$ por errata tipográfica de $b(x)$.
> - **Final Nov 2023 (Ej. 3):** imprime una ecuación de red $R_1 L_1 R_2 L_2$ junto al diagrama de un circuito $LRC$.
> - **Final 01/07/2023 (Ej. 2):** imprime $A = \frac{1}{2ak - b}$, pero algebraicamente corresponde $A = \frac{1}{2ak + b}$.
> - **Final 13/12/2022 (Ej. 1):** intercambia las etiquetas $\omega$ y $\omega_0$ respecto de la convención habitual.
> - **Fragmento B (Ej. 4.b):** el OCR omite el cuadrado en `s^4 + 2s + 1` (corresponde a $s^4 + 2s^2 + 1 = (s^2 + 1)^2$).

---

## Mesa — Final 01/12/2026

### Final 01/12/2026 — Ej. 1 {#final-2026-12-ej1}

**Temas evaluados:** [Definiciones y clasificación](#tema-u1-definiciones-y-primitiva) · [Existencia y Unicidad](#tema-u1-pvi-existencia-unicidad) · [Modelos de Informática](#tema-u1-modelos-informatica)
**Enunciado:** (a) Defina orden y grado; distinga solución general, particular y singular. (b) Enuncie el Teorema de Existencia y Unicidad y analice $y' = 3y^{2/3},\ y(0) = 0$ verificando $y = 0$ e $y = x^3$. (c) Un cuerpo a $100\,^\circ\mathrm{C}$ se coloca en un medio a $20\,^\circ\mathrm{C}$ y a los $10\text{ min}$ alcanza $60\,^\circ\mathrm{C}$. Halle $T(t)$ y el tiempo para llegar a $30\,^\circ\mathrm{C}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Hoja de ruta:** Enunciar orden (mayor derivada), grado (exponente de la derivada de mayor orden tras racionalizar/polinomizar) y contrastar las tres soluciones (familia $n$-paramétrica, elección de constantes, no obtenible de la general). Ver [Tema 1.1](#tema-u1-definiciones-y-primitiva).
- **Inciso (b) — Existencia y Unicidad:** Enunciar [Fórmula E&U](#form-u1-existencia-unicidad). Como $\frac{\partial f}{\partial y} = 2y^{-1/3}$ es discontinua en $y = 0$, **no se garantiza unicidad** (condición suficiente, no necesaria). Ambas $y = 0$ e $y = x^3$ satisfacen la EDO y $y(0) = 0$. Ver desarrollo completo y gráfico en [Ejercicio 1.2](#ej-u1-02) y [Figura 1.2](#fig-u1-02).
- **Inciso (c) — Enfriamiento de Newton:** Aplicando [Fórmula de Newton](#form-u1-enfriamiento-newton) con $T_0 = 100,\ T_m = 20,\ T(10) = 60$:
  $$k = -\frac{\ln 2}{10}\text{ min}^{-1}, \qquad T(t) = 20 + 80\left(\frac{1}{2}\right)^{t/10}, \qquad T(t) = 30 \implies t = 30\text{ min}.$$
  Ver paso a paso en [Ejercicio 1.4](#ej-u1-04) y curva anotada en [Figura 1.4](#fig-u1-04).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/12/2026, Ej. 1)

### Final 01/12/2026 — Ej. 2 {#final-2026-12-ej2}

**Temas evaluados:** [Wronskiano y Superposición](#tema-u2-teoria-preliminar-wronskiano) · [Homogéneas con coef. constantes](#tema-u2-homogeneas-coef-constantes) · [Coeficientes indeterminados](#tema-u2-no-homogeneas-coef-indeterminados)
**Enunciado:** (a) Defina Wronskiano y su relación con la independencia lineal y el conjunto fundamental. (b) Liste las soluciones de una EDO lineal homogénea con coeficientes constantes según las raíces características. (c) Resuelva por coeficientes indeterminados: $y'' - 3y' + 2y = e^x + 2x$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Definir $W(y_1, \dots, y_n)$ según [Fórmula del Wronskiano](#form-u2-wronskiano) y remarcar la equivalencia en soluciones de una EDO lineal homogénea ($W \neq 0 \iff$ conjunto fundamental linealmente independiente).
- **Inciso (b):** Listar los tres casos (reales distintas, reales repetidas con factor $x^k$, complejas conjugadas $\alpha \pm i\beta$ con $e^{\alpha x}\cos\beta x,\ e^{\alpha x}\operatorname{sen}\beta x$) de [Fórmula](#form-u2-homogenea-constantes) (ver [Figura 2.2](#fig-u2-02)).
- **Inciso (c):** Ecuación auxiliar $r^2 - 3r + 2 = (r-1)(r-2) = 0 \implies y_c = c_1 e^x + c_2 e^{2x}$. Por duplicidad con $r = 1$, $y_{p1} = -xe^x$; para $2x$, $y_{p2} = x + \frac{3}{2}$. Solución general:
  $$y(x) = c_1 e^x + c_2 e^{2x} - xe^x + x + \frac{3}{2}.$$
  Ver desarrollo algebraico completo en [Ejercicio 2.3](#ej-u2-03) y [Figura 2.3](#fig-u2-03).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/12/2026, Ej. 2)

### Final 01/12/2026 — Ej. 3 {#final-2026-12-ej3}

**Temas evaluados:** [Definición y existencia Laplace](#tema-u3-definicion-existencia-basicas) · [Traslación en $s$](#form-u3-primer-traslacion) · [PVI por Laplace](#tema-u3-inversa-derivadas-edo)
**Enunciado:** (a) Defina Transformada de Laplace, condiciones suficientes de existencia y Primer Teorema de Traslación. (b) Resuelva por Laplace: $y'' + 2y' + y = e^{-t}$, $y(0) = 0,\ y'(0) = 1$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Enunciar [Definición de Laplace](#form-u3-definicion-laplace), [Condiciones suficientes](#form-u3-existencia) (remarcar que **no** son necesarias) y [Primer Teorema de Traslación](#form-u3-primer-traslacion).
- **Inciso (b):** Aplicando [Transformada de derivadas](#form-u3-derivadas): $(s+1)^2 Y(s) - 1 = \frac{1}{s+1} \implies Y(s) = \frac{1}{(s+1)^2} + \frac{1}{(s+1)^3}$. Antitransformando por 1.° traslación:
  $$y(t) = \left(t + \frac{t^2}{2}\right)e^{-t}.$$
  Ver paso a paso en [Ejercicio 3.2](#ej-u3-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/12/2026, Ej. 3)

### Final 01/12/2026 — Ej. 4 {#final-2026-12-ej4}

**Temas evaluados:** [Fuerza impulsora periódica](#tema-u4-fuerza-impulsora-periodica) · [Simetrías y medio intervalo](#tema-u4-simetrias-medio-intervalo)
**Enunciado:** Para $x'' + 2x = F(t)$ con $F(t) = t$ en $(0, \pi)$ y período $2\pi$: (a) realice la extensión par, grafíquela en $[-3\pi, 3\pi]$ y justifique por qué solo tiene cosenos; (b) calcule la serie de Fourier de $F$; (c) halle $x_p(t)$ y la solución general.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Extensión par ($b_n = 0$):** coincide con $\lvert t \rvert$ en $(-\pi, \pi)$ (ver [Fórmula de simetrías](#form-u4-simetrias-medio-intervalo)).
- **Serie de Fourier:** $F(t) = \dfrac{\pi}{2} - \dfrac{4}{\pi}\displaystyle\sum_{k=0}^{\infty} \frac{\cos((2k+1)t)}{(2k+1)^2}$.
- **No resonancia y solución general:** como $\omega_0 = \sqrt{2} \notin \{1, 3, 5, \dots\}$, no hay resonancia pura; por [Fórmula de fuerza impulsora](#form-u4-fuerza-impulsora):
  $$x(t) = c_1\cos\!\bigl(\sqrt{2}\,t\bigr) + c_2\operatorname{sen}\!\bigl(\sqrt{2}\,t\bigr) + \frac{\pi}{4} + \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{\cos\bigl((2k+1)t\bigr)}{(2k+1)^2\bigl[(2k+1)^2 - 2\bigr]}.$$
  Ver deducción íntegra paso a paso en [Ejercicio 4.4](#ej-u4-04) y gráfico de filtrado en [Figura 4.5](#fig-u4-05).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/12/2026, Ej. 4)

### Final 01/12/2026 — Ej. 5 {#final-2026-12-ej5}

**Temas evaluados:** [Coeficientes de Fourier](#tema-u4-ortogonalidad-coeficientes) · [Convergencia de Dirichlet](#tema-u4-convergencia-gibbs-sumas) · [Medio intervalo](#tema-u4-simetrias-medio-intervalo)
**Enunciado:** Múltiple choice (convención $\frac{a_0}{2}$): **5.1)** serie de $f(x) = x$ en $(-\pi, \pi)$, $T = 2\pi$; **5.2)** convergencia en $x = 0$ y $x = \pi$ de $f(x) = 0$ en $(-\pi, 0)$, $1$ en $(0, \pi)$; **5.3)** desarrollo en cosenos de $f$ en $(0, L)$; **5.4)** valor de $\sum_{k=0}^{\infty} \frac{1}{(2k+1)^2}$ evaluando la serie de $\lvert x \rvert$ en $x = 0$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **5.1) Respuesta correcta: b)** $2\displaystyle\sum_{n=1}^{\infty} (-1)^{n+1}\frac{\operatorname{sen}(nx)}{n}$.
  Como $f(x) = x$ es **impar**, $a_0 = 0$ y $a_n = 0$. Calculando $b_n$ por partes ($u = x,\ du = dx;\ dv = \operatorname{sen}(nx)\,dx,\ v = -\frac{\cos(nx)}{n}$):
  $$b_n = \frac{2}{\pi}\int_0^\pi x\operatorname{sen}(nx)\,dx = \frac{2}{\pi}\left\{\left[-x\frac{\cos(nx)}{n}\right]_0^\pi + \frac{1}{n}\underbrace{\int_0^\pi \cos(nx)\,dx}_{0}\right\} = -\frac{2\cos(n\pi)}{n} = -\frac{2(-1)^n}{n} = \frac{2(-1)^{n+1}}{n}.$$
  *(Verificado con SymPy: `bn = -2*(-1)^n/n`.)*

- **5.2) Respuesta correcta: c)** $\dfrac{1}{2}$ y $\dfrac{1}{2}$.
  Por [Teorema de Dirichlet](#form-u4-dirichlet): en $x = 0$, $\frac{\tilde{f}(0^-) + \tilde{f}(0^+)}{2} = \frac{0 + 1}{2} = \frac{1}{2}$; en $x = \pi$, $\frac{\tilde{f}(\pi^-) + \tilde{f}(-\pi^+)}{2} = \frac{1 + 0}{2} = \frac{1}{2}$.

- **5.3) Respuesta correcta: a)** extensión **par**, $b_n = 0$, $a_n = \dfrac{2}{L}\displaystyle\int_0^L f(x)\cos\!\left(\frac{n\pi x}{L}\right)dx$ (ver [Fórmula](#form-u4-simetrias-medio-intervalo); la opción c olvida duplicar la integral $\frac{1}{L} \to \frac{2}{L}$).

- **5.4) Respuesta correcta: b)** $\dfrac{\pi^2}{8}$.
  Evaluando $0 = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^\infty \frac{1}{(2k+1)^2} \implies \sum_{k=0}^\infty \frac{1}{(2k+1)^2} = \frac{\pi^2}{8}$. Ver desarrollo en [Ejercicio 4.2](#ej-u4-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/12/2026, Ej. 5)

---

## Mesa — Final Febrero 2026 (2.° llamado)

### Final Feb 2026 — Ej. 1 {#final-2026-02-ej1}

**Temas evaluados:** [Métodos de resolución U1](#tema-u1-metodos-resolucion) · [Factor integrante](#form-u1-factor-integrante) · [Ecuación de Bernoulli](#form-u1-bernoulli)
**Enunciado:** (a) Encuentre la solución de $y' + a(x)y = b(t)$ *(transcrito con mezcla de $x$ y $t$)* por factor integrante. (b) Defina ecuación de Bernoulli y explique su procedimiento para todos los valores de $n$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Aclaración de errata y hoja de ruta:** El enunciado impreso mezcla las variables independientes (`a(x)` y `b(t)`). La forma estándar es $y' + a(x)y = b(x)$ (si $b(t)$ fuese un parámetro independiente de $x$, simplemente sale de la integral respecto de $x$). Multiplicando por $\mu(x) = e^{\int a(x)\,dx}$ y siguiendo la demostración íntegra de [Fórmula](#form-u1-factor-integrante) se obtiene:
  $$y(x) = e^{-\int a(x)\,dx}\left[\int b(x)\,e^{\int a(x)\,dx}\,dx + C\right].$$
- **Inciso (b) — Hoja de ruta:** Definir $y' + a(x)y = b(x)y^n$ y cubrir obligatoriamente los **tres casos**: $n = 0$ (lineal directa), $n = 1$ (separable) y $n \neq 0, 1$ (sustitución $v = y^{1-n}$ que reduce a lineal). Ver demostración completa y guion mental en [Fórmula de Bernoulli](#form-u1-bernoulli).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2026, Ej. 1)

### Final Feb 2026 — Ej. 2 {#final-2026-02-ej2}

**Temas evaluados:** [Circuito RC](#form-u1-circuito-rc) · [Homogéneas con coef. constantes](#tema-u2-homogeneas-coef-constantes)
**Enunciado:** (a) Plantea y resuelve la EDO de un circuito $RC$ en serie. (b) Demuestre cómo se obtiene la solución general real de una EDO lineal homogénea de 2.° orden ante raíces complejas conjugadas.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Plantear por 2.ª Ley de Kirchhoff $R\frac{dq}{dt} + \frac{1}{C}q = E(t)$, normalizar a $\frac{dq}{dt} + \frac{1}{RC}q = \frac{E(t)}{R}$ y resolver por factor integrante $\mu(t) = e^{t/(RC)}$. Ver [Fórmula RC](#form-u1-circuito-rc), [Figura 1.6](#fig-u1-06) y caso práctico en [Ejercicio 1.6](#ej-u1-06).
- **Inciso (b) — Demostración obligatoria #3:** Partir de $r_{1,2} = \alpha \pm i\beta$, aplicar fórmula de Euler $e^{i\beta x} = \cos\beta x + i\operatorname{sen}\beta x$ y tomar las combinaciones lineales reales $\frac{y_1 + y_2}{2}$ y $\frac{y_1 - y_2}{2i}$ (superposición). Ver desarrollo sin saltos y guion mental en [Tema 2.2](#tema-u2-homogeneas-coef-constantes).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2026, Ej. 2)

### Final Feb 2026 — Ej. 3 {#final-2026-02-ej3}

**Temas evaluados:** [Definición y existencia Laplace](#tema-u3-definicion-existencia-basicas) · [Función escalón](#form-u3-escalon)
**Enunciado:** (a) Defina Transformada de Laplace y condición suficiente de existencia. (b) Enuncie y demuestre $\mathcal{L}\{\mathcal{U}(t - a)\}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Ver [Definición de Laplace](#form-u3-definicion-laplace) y [Condiciones suficientes](#form-u3-existencia) (continuidad por tramos en $[0, \infty)$ + orden exponencial $c$, con convergencia garantizada para $s > c$).
- **Inciso (b) — Demostración obligatoria #8:** Partir la integral impropia en $[0, a)$ (vale $0$) y $[a, \infty)$ (vale $1$): $\int_a^\infty e^{-st}\,dt = \left[-\frac{e^{-st}}{s}\right]_a^\infty = \frac{e^{-as}}{s}$ para $s > 0,\ a \ge 0$. Ver desarrollo y guion mental en [Fórmula del escalón](#form-u3-escalon).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2026, Ej. 3)

### Final Feb 2026 — Ej. 4 {#final-2026-02-ej4}

**Temas evaluados:** [Primer Teorema de Traslación](#form-u3-primer-traslacion) · [Transformada de una integral](#form-u3-integral)
**Enunciado:** (a) Enuncie y demuestre el Primer Teorema de Traslación. (b) Enuncie y demuestre la Transformada de Laplace de una integral $\mathcal{L}\left\{\int_0^t f(\tau)\,d\tau\right\}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Demostración obligatoria #10 (1.° teorema):** Agrupar exponenciales $\int_0^\infty e^{-st}e^{at}f(t)\,dt = \int_0^\infty e^{-(s-a)t}f(t)\,dt = F(s - a)$ ($s > c + a$). Ver [Fórmula](#form-u3-primer-traslacion).
- **Inciso (b) — Demostración obligatoria #9:** Definir $g(t) = \int_0^t f(\tau)\,d\tau$ con $g(0) = 0$ y $g'(t) = f(t)$, y aplicar [Transformada de derivadas](#form-u3-derivadas): $F(s) = sG(s) - g(0) \implies G(s) = \frac{F(s)}{s}$ (o por convolución $1 * f$). Ver guion mental completo en [Fórmula de la integral](#form-u3-integral).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2026, Ej. 4)

### Final Feb 2026 — Ej. 5 {#final-2026-02-ej5}

**Temas evaluados:** [Ortogonalidad y coeficientes](#tema-u4-ortogonalidad-coeficientes) · [Desarrollos de medio intervalo](#tema-u4-simetrias-medio-intervalo)
**Enunciado:** (a) Defina serie de Fourier y demuestre la fórmula para hallar $a_n$. (b) Refiérase al desarrollo en mitad de intervalo.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Demostración obligatoria #12:** Enunciar hipótesis (período $2L$, integración término a término), probar ortogonalidad con identidades producto-a-suma, multiplicar la serie por $\cos(m\pi x/L)$ e integrar en $[-L, L]$ para aislar $a_m L$. Ver demostración completa y guion mental en [Tema 4.1](#tema-u4-ortogonalidad-coeficientes) y [Figura 4.1](#fig-u4-01).
- **Inciso (b):** Explicar la extensión par (cosenos, continua si $f$ lo es, $b_n = 0$) e impar (senos, saltos en $2kL$ con valor $0$, $a_0 = a_n = 0$) sobre $(0, L)$ con período extendido **$T = 2L$**. Ver [Fórmula](#form-u4-simetrias-medio-intervalo) y [Figura 4.4](#fig-u4-04).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2026, Ej. 5)

---

## Mesa — Final Diciembre 2025

### Final Dic 2025 — Ej. 1 {#final-2025-12-ej1}

**Temas evaluados:** [Definiciones y soluciones](#tema-u1-definiciones-y-primitiva) · [PVI y Existencia y Unicidad](#tema-u1-pvi-existencia-unicidad)
**Enunciado:** (a) Concepto de ecuación diferencial y de solución general. (b) Defina PVI y enuncie el Teorema de Existencia y Unicidad.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Definir ecuación diferencial (relación entre variable independiente, dependiente y sus derivadas) y solución general (familia $n$-paramétrica que contiene las soluciones). Ver [Tema 1.1](#tema-u1-definiciones-y-primitiva).
- **Inciso (b):** Definir PVI (EDO de orden $n$ + $n$ condiciones en un mismo punto $x_0$) y enunciar las hipótesis de continuidad de $f(x, y)$ y $\frac{\partial f}{\partial y}$ en un rectángulo abierto $R \ni (x_0, y_0)$. Ver [Fórmula E&U](#form-u1-existencia-unicidad) y [Figura 1.2](#fig-u1-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2025, Ej. 1)

### Final Dic 2025 — Ej. 2 {#final-2025-12-ej2}

**Temas evaluados:** [Wronskiano](#form-u2-wronskiano) · [Raíces complejas conjugadas](#tema-u2-homogeneas-coef-constantes)
**Enunciado:** (a) Demuestra la propiedad fundamental del Wronskiano para $n = 2$. (b) ¿Cómo se obtiene la solución general real de $y'' + ay' + by = 0$ cuando las raíces características son complejas conjugadas?

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Demostración obligatoria #2:** Plantear $c_1 y_1 + c_2 y_2 = 0$, derivar ($c_1 y_1' + c_2 y_2' = 0$), formar el sistema lineal homogéneo $2 \times 2$ en $(c_1, c_2)$ y aplicar Cramer/determinante: $W(y_1, y_2) \neq 0 \implies$ solución trivial $c_1 = c_2 = 0 \implies$ independencia lineal. Ver demostración íntegra en [Fórmula del Wronskiano](#form-u2-wronskiano).
- **Inciso (b) — Demostración obligatoria #3:** Ver desarrollo vía Euler y superposición en [Tema 2.2](#tema-u2-homogeneas-coef-constantes).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2025, Ej. 2)

### Final Dic 2025 — Ej. 3 {#final-2025-12-ej3}

**Temas evaluados:** [No homogéneas y coef. indeterminados](#tema-u2-no-homogeneas-coef-indeterminados) · [Movimiento forzado](#tema-u2-masa-resorte-forzado-lrc)
**Enunciado:** (a) Refiérase a la solución de EDO lineales no homogéneas y al método de coeficientes indeterminados. (b) En el movimiento forzado masa-resorte, escriba la EDO, describa cada término e indique cuándo aparece la suma de una parte no periódica y una periódica.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Enunciar y demostrar $y = y_c + y_p$ ([Fórmula](#form-u2-no-homogenea-estructura)) y explicar la regla de superposición + regla de modificación ante duplicidad ([Tema 2.3](#tema-u2-no-homogeneas-coef-indeterminados)).
- **Inciso (b):** EDO: $m x'' + \beta x' + k x = f(t)$ ($m$: inercia, $\beta$: amortiguamiento viscoso, $k$: restitución elástica, $f(t)$: excitación externa). Con $\beta > 0$ y excitación sinusoidal $f(t) = F_0\operatorname{sen}(\omega t)$ (o $\cos\omega t$), la solución general es la suma de la **parte transitoria no periódica** $x_c(t)$ (que decae como $e^{-\lambda t} \to 0$) y la **parte estacionaria periódica** $x_p(t)$. Ver [Tema 2.5](#tema-u2-masa-resorte-forzado-lrc) y [Figura 2.6](#fig-u2-06).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2025, Ej. 3)

### Final Dic 2025 — Ej. 4 {#final-2025-12-ej4}

**Temas evaluados:** [Derivadas en $s$ y traslación](#tema-u3-definicion-existencia-basicas) · [Fracciones impropias](#tema-u3-inversa-derivadas-edo) · [Funciones periódicas](#form-u3-periodica)
**Enunciado:** (a) Explique qué teoremas se aplican y resuelva: (1) $\mathcal{L}\{t e^{-2t}\cos 2t\}$ y (2) $\mathcal{L}^{-1}\left\{\frac{s^2 - 1}{s^2 + 1} e^{-s}\right\}$. (b) Enuncie y demuestre la Transformada de Laplace de una función periódica de período $T$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a.1):** Aplicando [derivada de una transformada](#form-u3-derivada-s) y [1.° Teorema de traslación](#form-u3-primer-traslacion) (ver [Ejercicio 3.1](#ej-u3-01)):
  $$\mathcal{L}\{t e^{-2t}\cos 2t\} = -\left.\frac{d}{ds}\!\left(\frac{s}{s^2+4}\right)\right\rvert_{s \to s+2} = \frac{(s+2)^2 - 4}{\bigl((s+2)^2 + 4\bigr)^2}.$$

- **Inciso (a.2) — División polinómica previa + 2.° Teorema de traslación + Dirac:**
  La fracción $\dfrac{s^2 - 1}{s^2 + 1}$ es **impropia** (grado $2 = 2$). Dividiendo polinomios antes de antitransformar:
  $$\frac{s^2 - 1}{s^2 + 1} = \frac{(s^2 + 1) - 2}{s^2 + 1} = 1 - \frac{2}{s^2 + 1}.$$
  *(Verificado en SymPy: `apart((s^2-1)/(s^2+1)) = 1 - 2/(s^2+1)`.)*
  Antitransformando la parte sin exponencial usando [Delta de Dirac](#form-u3-dirac) ($\mathcal{L}^{-1}\{1\} = \delta(t)$) y [Tabla de memoria](#form-u3-tabla-memoria):
  $$f(t) = \mathcal{L}^{-1}\left\{1 - \frac{2}{s^2 + 1}\right\} = \delta(t) - 2\operatorname{sen} t.$$
  Finalmente, el factor $e^{-s}$ aplica el [2.° Teorema de traslación](#form-u3-segundo-traslacion) con $a = 1$:
  $$\mathcal{L}^{-1}\left\{\frac{s^2 - 1}{s^2 + 1} e^{-s}\right\} = \delta(t - 1) - 2\operatorname{sen}(t - 1)\,\mathcal{U}(t - 1).$$

- **Inciso (b) — Demostración obligatoria #6:** Descomponer $\int_0^\infty = \int_0^T + \int_T^\infty$, sustituir $u = t - T$ en la segunda para obtener $\mathcal{L}\{f\} = \int_0^T e^{-st}f(t)\,dt + e^{-sT}\mathcal{L}\{f\}$ (o serie geométrica $\sum_{n=0}^\infty e^{-nsT}$). Ver demostración completa en [Fórmula periódica](#form-u3-periodica).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2025, Ej. 4)

### Final Dic 2025 — Ej. 5 {#final-2025-12-ej5}

**Temas evaluados:** [Coeficientes de Fourier](#tema-u4-ortogonalidad-coeficientes) · [Convergencia de Dirichlet](#tema-u4-convergencia-gibbs-sumas)
**Enunciado:** Para $f(x) = 1$ en $(-\pi, 0)$ y $2 - x$ en $(0, \pi)$ ($T = 2\pi$): (a) determine su serie de Fourier, grafique la extensión periódica y los valores en discontinuidades; (b) halle la convergencia en $x = 150\pi$, $x = -5\pi/4$, $x = -15\pi$ y $x = 3{,}14$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** $\dfrac{a_0}{2} = \dfrac{3}{2} - \dfrac{\pi}{4}$, $a_n = \dfrac{1 - (-1)^n}{\pi n^2}$ y $b_n = \dfrac{1 + (\pi - 1)(-1)^n}{\pi n}$. Ver integración completa por partes en [Ejercicio 4.1](#ej-u4-01) y gráfica con círculos abiertos/llenos en [Figura 4.2](#fig-u4-02).
- **Inciso (b):** $S(150\pi) = \dfrac{3}{2}$, $S(-5\pi/4) = 2 - \dfrac{3\pi}{4} \approx -0{,}3562$, $S(-15\pi) = \dfrac{3 - \pi}{2} \approx -0{,}0708$ y **$S(3{,}14) = -1{,}14$** (trampa: $3{,}14 < \pi$, punto continuo). Ver paso a paso en [Ejercicio 4.2](#ej-u4-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2025, Ej. 5)

---

## Mesa — Final Febrero 2025 (2.° llamado)

### Final Feb 2025 (2.°) — Ej. 1 {#final-2025-02b-ej1}

**Temas evaluados:** [Primitiva a EDO](#tema-u1-definiciones-y-primitiva) · [Existencia y Unicidad](#form-u1-existencia-unicidad)
**Enunciado:** (a) Ecuación diferencial de una familia de curvas; dar un ejemplo. (b) Determine si el Teorema de Existencia y Unicidad garantiza la unicidad del PVI $y' = y$, $y(0) = 0$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Derivar la primitiva tantas veces como constantes esenciales posea y eliminarlas algebraicamente. Ver ejemplo clásico en [Ejercicio 1.1](#ej-u1-01).
- **Inciso (b) — Aplicación de [Fórmula E&U](#form-u1-existencia-unicidad):**
  Reescribimos $y' = f(x, y)$ con $f(x, y) = y$ y punto inicial $(x_0, y_0) = (0, 0)$.
  1. $f(x, y) = y$ es polinomial, por lo tanto **continua en todo $\mathbb{R}^2$**.
  2. $\dfrac{\partial f}{\partial y} = 1$ es constante, por lo tanto **continua en todo $\mathbb{R}^2$**.
  3. Dado que existe un rectángulo abierto $R$ centrado en $(0, 0)$ contenido en $\mathbb{R}^2$, el teorema **sí garantiza existencia y unicidad** local (de hecho, la solución única en todo $\mathbb{R}$ es la solución trivial $y(x) \equiv 0$, pues $y = Ce^x$ con $y(0) = 0 \implies C = 0$).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 2.° llam., Ej. 1)

### Final Feb 2025 (2.°) — Ej. 2 {#final-2025-02b-ej2}

**Temas evaluados:** [EDO lineal de orden $n$](#form-u1-edo-lineal-n) · [Homogéneas con coef. constantes](#tema-u2-homogeneas-coef-constantes)
**Enunciado:** (a) Defina ED de orden $n$ y dé dos ejemplos (lineal y no lineal). (b) Explique los pasos para hallar la solución general de una ED homogénea de orden 3 y cómo se clasifica según sus raíces.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Ver [Fórmula canónica lineal de orden $n$](#form-u1-edo-lineal-n) (ej. lineal: $y''' - 2y' + y = \operatorname{sen} x$; no lineal: $y''' + y\,y' = 0$).
- **Inciso (b):** Escribir el polinomio característico cúbico $P_3(r) = 0$, hallar sus 3 raíces (posibles casos: 3 reales distintas; 1 real simple + 1 real doble; 1 real triple; 1 real + 1 par complejo conjugado $\alpha \pm i\beta$) y armar el conjunto fundamental de 3 soluciones L.I. según [Fórmula](#form-u2-homogenea-constantes) (ejemplo de multiplicidades en [Ejercicio 2.2](#ej-u2-02)).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 2.° llam., Ej. 2)

### Final Feb 2025 (2.°) — Ej. 3 {#final-2025-02b-ej3}

**Temas evaluados:** [Definición de Laplace](#form-u3-definicion-laplace) · [PVI por Laplace](#tema-u3-inversa-derivadas-edo) · [Masa-resorte](#tema-u2-masa-resorte-libre)
**Enunciado:** (a) Definir Transformada de Laplace. (b) Ejercicio de sistema masa-resorte resuelto mediante Transformada de Laplace.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Ver [Definición formal](#form-u3-definicion-laplace).
- **Inciso (b):** Plantear $mx'' + \beta x' + kx = f(t)$ con CI $(x_0, v_0)$, aplicar [Transformada de derivadas](#form-u3-derivadas) siguiendo el diagrama de [Figura 3.2](#fig-u3-02), despejar $X(s)$ y antitransformar (por completamiento de cuadrados y 1.° traslación). Un caso completo idéntico de final está resuelto paso a paso en [Final 25/07/2023 — Ej. 3](#final-2023-07b-ej3).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 2.° llam., Ej. 3)

### Final Feb 2025 (2.°) — Ej. 4 {#final-2025-02b-ej4}

**Temas evaluados:** [Convolución](#form-u3-convolucion) · [Ecuación de Volterra](#tema-u3-derivadas-convolucion-integral)
**Enunciado:** (a) Enuncie el Teorema de Convolución. (b) Resuelva por Transformada de Laplace: $f(t) + \displaystyle\int_0^t (t - \tau)f(\tau)\,d\tau = t$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Ver [Teorema de Convolución](#form-u3-convolucion) y [Figura 3.4](#fig-u3-04). Recordar que $\mathcal{L}^{-1}\{FG\} \neq f \cdot g$.
- **Inciso (b):** Identificar $\int_0^t (t - \tau)f(\tau)\,d\tau = (t * f)(t)$. Transformando:
  $$F(s) + \frac{1}{s^2}F(s) = \frac{1}{s^2} \implies F(s)\frac{s^2 + 1}{s^2} = \frac{1}{s^2} \implies F(s) = \frac{1}{s^2 + 1} \implies f(t) = \operatorname{sen} t.$$
  *(Verificado en SymPy; ver desarrollo completo en [Ejercicio 3.4](#ej-u3-04).)*

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 2.° llam., Ej. 4)

---

## Mesa — Final Febrero 2025 (1.° llamado)

### Final Feb 2025 (1.°) — Ej. 1 {#final-2025-02a-ej1}

**Temas evaluados:** [Teoría preliminar orden superior](#tema-u2-teoria-preliminar-wronskiano) · [Principio de superposición](#form-u2-superposicion)
**Enunciado:** Defina EDO lineales de orden superior, enuncie el principio de superposición para homogéneas y demuéstrelo hasta $n = 4$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Demostración obligatoria #1:** Escribir el operador lineal diferencial $L[y]$, demostrar por linealidad de la derivada que $L\left[\sum_{i=1}^4 c_i y_i\right] = \sum_{i=1}^4 c_i L[y_i] = 0$ agrupando término a término cada orden de derivada ($y^{(n)}, \dots, y', y$). Ver desarrollo íntegro y guion mental en [Tema 2.1](#tema-u2-teoria-preliminar-wronskiano) y [Fórmula](#form-u2-superposicion).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 1.° llam., Ej. 1)

### Final Feb 2025 (1.°) — Ej. 2 {#final-2025-02a-ej2}

**Temas evaluados:** [Circuito LRC en serie](#form-u2-circuito-lrc) · [Analogía electromecánica](#tema-u2-masa-resorte-forzado-lrc)
**Enunciado:** Escriba la ecuación de 2.° orden de un circuito $LRC$ en serie, indique qué tipo de movimiento describe y cuándo se sobreamortigua.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ecuación: $L q'' + R q' + \frac{1}{C} q = E(t)$. Es análoga al movimiento forzado amortiguado masa-resorte ($L \leftrightarrow m,\ R \leftrightarrow \beta,\ 1/C \leftrightarrow k,\ q \leftrightarrow x$; ver [Figura 2.7](#fig-u2-07)). Se **sobreamortigua** cuando el discriminante característico es positivo: $R^2 - \frac{4L}{C} > 0$ (dos raíces reales negativas distintas, sin oscilaciones). Ver [Fórmula LRC](#form-u2-circuito-lrc) y [Ejercicio 2.5](#ej-u2-05).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 1.° llam., Ej. 2)

### Final Feb 2025 (1.°) — Ej. 3 {#final-2025-02a-ej3}

**Temas evaluados:** [Escalón unitario](#tema-u3-traslacion-escalon-escala) · [Segundo Teorema de Traslación](#form-u3-segundo-traslacion)
**Enunciado:** Grafique las 4 transformaciones clásicas de $f(t)$ mediante el escalón $\mathcal{U}(t - a)$ y calcule la Transformada de Laplace de cada inciso.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Los 4 gráficos comparativos exactos y sus transformadas están resueltos en [Figura 3.3](#fig-u3-03) y [Segundo Teorema de Traslación](#form-u3-segundo-traslacion):
1. Recorte inicial $f(t) - f(t)\mathcal{U}(t - a) \to F(s) - e^{-as}\mathcal{L}\{f(t + a)\}$.
2. Desplazamiento + recorte $f(t - b)\mathcal{U}(t - b) \to e^{-bs}F(s)$.
3. Recorte sin desplazamiento $f(t)\mathcal{U}(t - a) \to e^{-as}\mathcal{L}\{f(t + a)\}$.
4. Ventana $f(t)[\mathcal{U}(t - a) - \mathcal{U}(t - b)] \to e^{-as}\mathcal{L}\{f(t + a)\} - e^{-bs}\mathcal{L}\{f(t + b)\}$.

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 1.° llam., Ej. 3)

### Final Feb 2025 (1.°) — Ej. 4 {#final-2025-02a-ej4}

**Temas evaluados:** [Transformada de una integral](#form-u3-integral) · [Delta de Dirac](#form-u3-dirac)
**Enunciado:** Defina y demuestre la Transformada de Laplace de una integral y de la función impulso unitario (Delta de Dirac).

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Transformada de una integral (Demostración #9):** Ver [Fórmula de la integral](#form-u3-integral) ($\mathcal{L}\{\int_0^t f(\tau)\,d\tau\} = \frac{F(s)}{s}$).
- **Delta de Dirac (Demostración #7):** Construir el pulso rectangular $\delta_a(t - t_0)$ de altura $1/(2a)$ y base $2a$ (área $1$), hallar $\mathcal{L}\{\delta_a\} = e^{-st_0}\frac{\operatorname{senh}(as)}{as}$ y tomar $\lim_{a\to 0^+}$ por L'Hôpital $\to e^{-st_0}$. Ver [Fórmula de Dirac](#form-u3-dirac) y [Figura 3.5](#fig-u3-05).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 1.° llam., Ej. 4)

### Final Feb 2025 (1.°) — Ej. 5 {#final-2025-02a-ej5}

**Temas evaluados:** [Convergencia de Dirichlet](#form-u4-dirichlet) · [Fuerza impulsora periódica](#tema-u4-fuerza-impulsora-periodica)
**Enunciado:** Conceptos de series de Fourier y condiciones de convergencia. Defina y demuestre el método de fuerza impulsora periódica para $mx'' + kx = F(t)$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Series y convergencia:** Enunciar [Fórmula de Fourier](#form-u4-serie-fourier) (convención $\frac{a_0}{2}$) y [Teorema de Dirichlet](#form-u4-dirichlet) (promedio lateral en saltos).
- **Demostración obligatoria #13:** Expandir $F(t)$, proponer $x_p(t)$, derivar dos veces término a término, igualar por ortogonalidad y chequear no resonancia ($k - m\omega_n^2 \neq 0$). Ver desarrollo íntegro y guion mental en [Tema 4.4](#tema-u4-fuerza-impulsora-periodica) y [Fórmula](#form-u4-fuerza-impulsora).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Febrero 2025 — 1.° llam., Ej. 5)

---

## Mesa — Final Diciembre 2024

### Final Dic 2024 — Ej. 1 {#final-2024-12-ej1}

**Temas evaluados:** [Existencia y Unicidad](#tema-u1-pvi-existencia-unicidad) · [Fórmula E&U](#form-u1-existencia-unicidad)
**Enunciado:** (a) Condiciones de existencia y unicidad para $y' = f(x, y)$. (b) Determine la región del plano donde $y' = \sqrt{y - x},\ y(0) = 1$ tiene solución única.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

$f(x, y) = \sqrt{y - x}$ requiere $y \ge x$, mientras que $\frac{\partial f}{\partial y} = \frac{1}{2\sqrt{y - x}}$ exige estrictamente $y > x$. Como $(0, 1)$ satisface $1 > 0$, existe solución única en el semiplano abierto **$y > x$**. Ver paso a paso en [Ejercicio 1.2](#ej-u1-02) y región sombreada en [Figura 1.2](#fig-u1-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2024, Ej. 1)

### Final Dic 2024 — Ej. 2 {#final-2024-12-ej2}

**Temas evaluados:** [Enfriamiento de Newton](#form-u1-enfriamiento-newton) · [Modelos de Informática](#tema-u1-modelos-informatica)
**Enunciado:** Una taza de café se enfría según $\frac{dT}{dt} = k(T - T_m),\ T(0) = T_0$. A partir de la gráfica ($T$ en $[0, 200]$, $t$ en $[0, 100]\text{ min}$; parte en $t = 0$ cerca de $195\text{–}200$, pasa por $T(25) \approx 80$ y tiende asintóticamente a $68\text{–}70$), estime $T_m$, $T_0$ y $k$ justificando cada lectura.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Aplicando el método de lectura gráfica de [Fórmula de Newton](#form-u1-enfriamiento-newton) y [Figura 1.4](#fig-u1-04), la solución analítica del PVI es:
$$T(t) = T_m + (T_0 - T_m)e^{kt}.$$
1. **Temperatura ambiente $T_m$ (asíntota horizontal):** cuando $t \to \infty$ (suponiendo $k < 0$), $e^{kt} \to 0 \implies T(t) \to T_m$. Desde la gráfica: **$T_m \approx 68\text{–}70\,^\circ\mathrm{F}$**.
2. **Temperatura inicial $T_0$ (ordenada al origen):** en $t = 0$, $T(0) = T_0$. Desde la gráfica: **$T_0 \approx 195\text{–}200\,^\circ\mathrm{F}$**.
3. **Constante de enfriamiento $k$ (punto de calibración en $t = 25\text{ min}$, $T(25) \approx 80$):**
   $$k = \frac{1}{25}\ln\!\left(\frac{T(25) - T_m}{T_0 - T_m}\right).$$
   - Con $(T_0, T_m) = (195, 68)$: $k = \frac{1}{25}\ln\!\left(\frac{12}{127}\right) \approx \mathbf{-0{,}0944\text{ min}^{-1}}$.
   - Con $(T_0, T_m) = (200, 70)$: $k = \frac{1}{25}\ln\!\left(\frac{10}{130}\right) \approx \mathbf{-0{,}1026\text{ min}^{-1}}$.
   *(Valores verificados con SymPy; el signo negativo confirma enfriamiento).*

**Error típico:** no restar $T_m$ antes de tomar logaritmo natural.

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2024, Ej. 2)

### Final Dic 2024 — Ej. 3 {#final-2024-12-ej3}

**Temas evaluados:** [Movimiento forzado y resonancia](#tema-u2-masa-resorte-forzado-lrc) · [Fórmula resonancia](#form-u2-forzado-resonancia)
**Enunciado:** Refiérase a la EDO del movimiento forzado con amortiguamiento, las partes de la solución y cuándo se produce movimiento forzado no amortiguado.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Plantear $x'' + 2\lambda x' + \omega_0^2 x = \frac{F(t)}{m}$, distinguir $x_c(t)$ (**transitorio**, se anula como $e^{-\lambda t}$) y $x_p(t)$ (**estacionario**), e indicar que al anularse la fricción viscosa ($\beta = 0 \implies \lambda = 0$) se obtiene movimiento forzado no amortiguado, sujeto a resonancia pura si $\omega = \omega_0$. Ver [Tema 2.5](#tema-u2-masa-resorte-forzado-lrc) y [Figura 2.6](#fig-u2-06).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2024, Ej. 3)

### Final Dic 2024 — Ej. 4 {#final-2024-12-ej4}

**Temas evaluados:** [Tabla de memoria Laplace](#form-u3-tabla-memoria) · [Transformada de una integral](#form-u3-integral) · [2.° Traslación](#form-u3-segundo-traslacion)
**Enunciado:** (a) Halle $\mathcal{L}\{-e^{at}\cosh(bt)\}$ usando $\cosh(bt) = \frac{e^{bt} + e^{-bt}}{2}$. (b) Determine $\mathcal{L}^{-1}\left\{\frac{1}{s(s^2 + a^2)} + \frac{e^{-5s}}{s^2}\right\}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Por linealidad y 1.° traslación (ver [Ejercicio 3.1](#ej-u3-01)):
  $$\mathcal{L}\{-e^{at}\cosh(bt)\} = -\frac{1}{2}\left(\frac{1}{s - (a + b)} + \frac{1}{s - (a - b)}\right) = -\frac{s - a}{(s - a)^2 - b^2} \qquad (s > a + \lvert b \rvert).$$

- **Inciso (b) — Transformada de una integral + 2.° Teorema de Traslación:**
  1. **Primer término:** reconocemos $\dfrac{1}{s}\cdot\dfrac{1}{s^2 + a^2} = \dfrac{1}{s}\cdot\dfrac{1}{a}\mathcal{L}\{\operatorname{sen}(at)\}$. Aplicando [Transformada de una integral](#form-u3-integral):
     $$\mathcal{L}^{-1}\left\{\frac{1}{s(s^2 + a^2)}\right\} = \frac{1}{a}\int_0^t \operatorname{sen}(a\tau)\,d\tau = \frac{1}{a}\left[-\frac{\cos(a\tau)}{a}\right]_0^t = \frac{1 - \cos(at)}{a^2}.$$
     *(Chequeo por fracciones parciales: $\frac{1}{s(s^2+a^2)} = \frac{1}{a^2}\left(\frac{1}{s} - \frac{s}{s^2+a^2}\right) \to \frac{1 - \cos(at)}{a^2}$; verificado en SymPy.)*
  2. **Segundo término:** como $\mathcal{L}^{-1}\left\{\frac{1}{s^2}\right\} = t$, el factor $e^{-5s}$ aplica el [2.° Teorema de Traslación](#form-u3-segundo-traslacion) con $a = 5$:
     $$\mathcal{L}^{-1}\left\{\frac{e^{-5s}}{s^2}\right\} = (t - 5)\,\mathcal{U}(t - 5).$$
  3. **Resultado total:**
     $$\mathcal{L}^{-1}\left\{\frac{1}{s(s^2 + a^2)} + \frac{e^{-5s}}{s^2}\right\} = \frac{1 - \cos(at)}{a^2} + (t - 5)\,\mathcal{U}(t - 5).$$

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2024, Ej. 4)

### Final Dic 2024 — Ej. 5 {#final-2024-12-ej5}

**Temas evaluados:** [Coeficientes de Fourier](#tema-u4-ortogonalidad-coeficientes) · [Clasificación EDP](#tema-u5-clasificacion-separacion-variables)
**Enunciado:** (a) Defina y demuestre la fórmula de $b_n$ en series de Fourier. (b) Concepto y ejemplo de ecuación en derivadas parciales (EDP).

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Demostración obligatoria #12:** Multiplicar la serie por $\operatorname{sen}(m\pi x/L)$ e integrar en $[-L, L]$ usando ortogonalidad. Ver desarrollo completo en [Tema 4.1](#tema-u4-ortogonalidad-coeficientes).
- **Inciso (b):** Definir EDP (función incógnita de 2 o más variables con sus derivadas parciales) y ejemplificar con la **ecuación de onda** $a^2 u_{xx} = u_{tt}$ (hiperbólica, ver [Fórmula EDP](#form-u5-clasificacion-edp) y [Figura 5.1](#fig-u5-01)).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Diciembre 2024, Ej. 5)

---

## Mesa — Final Noviembre 2024

### Final Nov 2024 — Ej. 1 {#final-2024-11-ej1}

**Temas evaluados:** [Definiciones y soluciones](#tema-u1-definiciones-y-primitiva) · [PVI y Existencia y Unicidad](#tema-u1-pvi-existencia-unicidad)
**Enunciado:** (a) Concepto de ecuación diferencial y de solución general. (b) Defina PVI y enuncie el Teorema de Existencia y Unicidad.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Idéntico en estructura teórica a [Final Dic 2025 — Ej. 1](#final-2025-12-ej1). Enunciar definiciones de [Tema 1.1](#tema-u1-definiciones-y-primitiva) y las hipótesis de continuidad de $f$ y $\partial f/\partial y$ de [Fórmula E&U](#form-u1-existencia-unicidad).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2024, Ej. 1)

### Final Nov 2024 — Ej. 2 {#final-2024-11-ej2}

**Temas evaluados:** [Masa-resorte libre](#tema-u2-masa-resorte-libre) · [MAS](#form-u2-masa-resorte-libre)
**Enunciado (Informática):** Plantee cómo se obtiene la EDO correspondiente al sistema masa-resorte en movimiento libre no amortiguado y clasifíquela. *(Inciso de desagote de tanques omitido por ser exclusivo de Civil/Industrial/Telecom.)*

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Partiendo del equilibrio estático ($mg = ks$), aplicar la 2.ª Ley de Newton en la posición dinámica $x(t)$ (eje $+x$ hacia abajo): $m x'' = -k(s + x) + mg = -kx \implies mx'' + kx = 0$ (EDO lineal, homogénea, de 2.° orden, con coeficientes constantes). Ver [Fórmula MAS](#form-u2-masa-resorte-libre) y diagrama de cuerpo libre en [Figura 2.4](#fig-u2-04).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2024, Ej. 2 — inciso Informática)

### Final Nov 2024 — Ej. 3 {#final-2024-11-ej3}

**Temas evaluados:** [Teoremas de traslación](#tema-u3-traslacion-escalon-escala) · [Derivadas en $s$](#form-u3-derivada-s)
**Enunciado:** (a) Determine $\mathcal{L}\{e^{at} f(t - k)\,\mathcal{U}(t - k)\}$ si $\mathcal{L}\{f(t)\} = F(s)$. (b) Determine $\mathcal{L}^{-1}\left\{\dfrac{2k^3}{(s^2 + k^2)^2}\right\}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Aplicar primero el [2.° Teorema de traslación](#form-u3-segundo-traslacion) ($\mathcal{L}\{f(t - k)\mathcal{U}(t - k)\} = e^{-ks}F(s)$) y luego el [1.° Teorema de traslación](#form-u3-primer-traslacion) ($s \to s - a$):
  $$\mathcal{L}\{e^{at} f(t - k)\,\mathcal{U}(t - k)\} = e^{-k(s - a)}\,F(s - a).$$
  *(Ver [Ejercicio 3.3](#ej-u3-03).)*
- **Inciso (b):** Por convolución $\operatorname{sen}(kt) * \operatorname{sen}(kt)$ o derivada en $s$ (ver desarrollo completo en [Ejercicio 3.4](#ej-u3-04)):
  $$\mathcal{L}^{-1}\left\{\frac{2k^3}{(s^2 + k^2)^2}\right\} = \operatorname{sen}(kt) - kt\cos(kt).$$

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2024, Ej. 3)

### Final Nov 2024 — Ej. 4 {#final-2024-11-ej4}

**Temas evaluados:** [Segundo Teorema de Traslación](#form-u3-segundo-traslacion) · [Transformada de periódicas](#form-u3-periodica)
**Enunciado:** (a) Enuncie y demuestre el Segundo Teorema de Traslación. (b) Enuncie y demuestre la Transformada de Laplace de una función periódica.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Demostración obligatoria #10 (2.° teorema):** Incluir ambas formas ($f(t-a)\mathcal{U}(t-a) \to e^{-as}F(s)$ mediante cambio $u = t - a$, y $g(t)\mathcal{U}(t-a) \to e^{-as}\mathcal{L}\{g(t+a)\}$). Ver [Fórmula](#form-u3-segundo-traslacion).
- **Inciso (b) — Demostración obligatoria #6:** Ver desarrollo y guion mental en [Fórmula periódica](#form-u3-periodica).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2024, Ej. 4)

### Final Nov 2024 — Ej. 5 {#final-2024-11-ej5}

**Temas evaluados:** [Coeficientes de Fourier](#form-u4-serie-fourier) · [Medio intervalo](#form-u4-simetrias-medio-intervalo) · [Dirichlet](#form-u4-dirichlet)
**Enunciado:** Desarrolle en serie de Fourier directa (período $T = 3$) y en serie de senos (medio intervalo) la función $f(t) = 3 - t$, $0 < t < 3$. En cada caso, grafique la extensión periódica e indique los valores de convergencia en las discontinuidades.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**1. Serie de Fourier directa en $(0, 3)$ ($T = 3,\ L = \frac{3}{2},\ \omega_n = \frac{2n\pi}{3}$):**
- **Coeficiente $a_0$:**
  $$a_0 = \frac{2}{3}\int_0^3 (3 - t)\,dt = \frac{2}{3}\left[3t - \frac{t^2}{2}\right]_0^3 = \frac{2}{3}\cdot\frac{9}{2} = 3 \implies \frac{a_0}{2} = \frac{3}{2}.$$
- **Coeficientes $a_n$ ($n \ge 1$):** integrando por partes ($u = 3-t,\ du = -dt;\ dv = \cos\!\left(\frac{2n\pi t}{3}\right)dt,\ v = \frac{3}{2n\pi}\operatorname{sen}\!\left(\frac{2n\pi t}{3}\right)$):
  $$a_n = \frac{2}{3}\left\{\underbrace{\left[(3 - t)\frac{3}{2n\pi}\operatorname{sen}\!\left(\frac{2n\pi t}{3}\right)\right]_0^3}_{0} + \frac{3}{2n\pi}\int_0^3 \operatorname{sen}\!\left(\frac{2n\pi t}{3}\right)dt\right\} = \frac{1}{n\pi}\left[-\frac{3}{2n\pi}\cos\!\left(\frac{2n\pi t}{3}\right)\right]_0^3 = \frac{3}{2n^2\pi^2}\bigl[1 - \cos(2n\pi)\bigr] = 0.$$
- **Coeficientes $b_n$ ($n \ge 1$):** por partes ($u = 3-t,\ du = -dt;\ dv = \operatorname{sen}\!\left(\frac{2n\pi t}{3}\right)dt,\ v = -\frac{3}{2n\pi}\cos\!\left(\frac{2n\pi t}{3}\right)$):
  $$b_n = \frac{2}{3}\left\{\left[-(3 - t)\frac{3}{2n\pi}\cos\!\left(\frac{2n\pi t}{3}\right)\right]_0^3 - \frac{3}{2n\pi}\underbrace{\int_0^3 \cos\!\left(\frac{2n\pi t}{3}\right)dt}_{0}\right\} = \frac{2}{3}\left[0 - \left(-3\cdot\frac{3}{2n\pi}\right)\right] = \frac{3}{n\pi}.$$
- **Serie resultante:**
  $$f(t) \sim \frac{3}{2} + \frac{3}{\pi}\sum_{n=1}^{\infty}\frac{1}{n}\operatorname{sen}\!\left(\frac{2n\pi t}{3}\right).$$
  *(Verificado con SymPy: `a0 = 3, an = 0, bn = 3/(pi*n)`.)*
- **Discontinuidades:** en $t = 3k$ ($k \in \mathbb{Z}$), $\tilde{f}(3k^-) = 0$ y $\tilde{f}(3k^+) = 3$, por lo que la serie converge al promedio lateral **$\frac{0 + 3}{2} = \frac{3}{2}$** (verificable directo: todos los senos se anulan en $t = 3k$).

**2. Serie de senos de medio intervalo ($L = 3,\ T = 6,\ \omega_n = \frac{n\pi}{3}$):**
$$f_S(t) \sim \frac{6}{\pi}\sum_{n=1}^{\infty}\frac{1}{n}\operatorname{sen}\!\left(\frac{n\pi t}{3}\right).$$
Sus discontinuidades ocurren en $t = 6k$ ($k \in \mathbb{Z}$), donde la serie converge a **$\frac{-3 + 3}{2} = 0$**. Ver cálculo íntegro y gráfica de extensión impar en [Ejercicio 4.3](#ej-u4-03) y [Figura 4.4](#fig-u4-04).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2024, Ej. 5)

---

## Mesa — Final 27/02/2024

### Final 27/02/2024 — Ej. 1 {#final-2024-02b-ej1}

**Temas evaluados:** [Definiciones y primitiva a EDO](#tema-u1-definiciones-y-primitiva) · [Variables separables](#form-u1-separables)
**Enunciado:** (a) Encuentre $y = f(x)$ cuya pendiente en todo $(x, y)$ sea $8e^{2x} + 6x$ y corte al eje $y$ en $9$. (b) Obtenga y clasifique la EDO asociada con $y = C_1 e^x\cos x + C_2 e^x\operatorname{sen} x$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Integración directa + condición inicial:**
  Tenemos el PVI $y' = 8e^{2x} + 6x$ con $y(0) = 9$. Integrando respecto de $x$:
  $$y(x) = \int \bigl(8e^{2x} + 6x\bigr)\,dx = 4e^{2x} + 3x^2 + C.$$
  Imponiendo $y(0) = 9$: $4e^0 + 0 + C = 9 \implies C = 5$. Por lo tanto:
  $$y(x) = 4e^{2x} + 3x^2 + 5.$$
  *(Verificado en SymPy: derivada `8*e^(2x) + 6x`, `y(0) = 9`.)*

- **Inciso (b):** Eliminando $C_1, C_2$ tras derivar dos veces se obtiene $y'' - 2y' + 2y = 0$ (EDO lineal, homogénea, de 2.° orden, coeficientes constantes). Ver paso a paso en [Ejercicio 1.1](#ej-u1-01).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 27/02/2024, Ej. 1)

### Final 27/02/2024 — Ej. 2 {#final-2024-02b-ej2}

**Temas evaluados:** [Raíces complejas](#tema-u2-homogeneas-coef-constantes) · [Movimiento forzado](#tema-u2-masa-resorte-forzado-lrc)
**Enunciado:** (a) Solución general real de $y'' + ay' + by = 0$ ante raíces complejas conjugadas. (b) Deducción de la ecuación del movimiento forzado masa-resorte.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Demostración obligatoria #3:** Vía fórmula de Euler y superposición; ver [Tema 2.2](#tema-u2-homogeneas-coef-constantes).
- **Inciso (b):** Sumar la fuerza externa $f(t)$ al balance dinámico $mx'' = -kx - \beta x' + f(t)$ ([Figura 2.4](#fig-u2-04)) $\implies mx'' + \beta x' + kx = f(t)$, normalizada a $x'' + 2\lambda x' + \omega_0^2 x = F(t)$ ([Tema 2.5](#tema-u2-masa-resorte-forzado-lrc)).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 27/02/2024, Ej. 2)

### Final 27/02/2024 — Ej. 3 {#final-2024-02b-ej3}

**Temas evaluados:** [Definición de Laplace](#form-u3-definicion-laplace) · [Doble camino en Laplace](#tema-u3-derivadas-convolucion-integral)
**Enunciado:** (a) Defina Transformada de Laplace. (b) Indique qué propiedades se usan para hallar de **dos maneras diferentes** $\mathcal{L}^{-1}\left\{\dfrac{1}{s(s^2 + 1)}\right\}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Ver [Definición formal](#form-u3-definicion-laplace).
- **Inciso (b):** Camino 1 por **fracciones parciales** ($\frac{1}{s} - \frac{s}{s^2+1}$); Camino 2 por **transformada de una integral** ([Fórmula](#form-u3-integral): $\int_0^t \operatorname{sen}\tau\,d\tau$). Ambos producen **$1 - \cos t$**. Ver desarrollo en [Ejercicio 3.4](#ej-u3-04).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 27/02/2024, Ej. 3)

### Final 27/02/2024 — Ej. 4 {#final-2024-02b-ej4}

**Temas evaluados:** [Funciones periódicas Laplace](#form-u3-periodica) · [PVI por Laplace](#tema-u3-inversa-derivadas-edo)
**Enunciado:** (a) Enuncie y demuestre la Transformada de Laplace de una función periódica. (b) Explique en general cómo se emplea Laplace para resolver EDO lineales.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Demostración obligatoria #6:** Ver [Fórmula periódica](#form-u3-periodica).
- **Inciso (b):** Explicar el algoritmo de 4 pasos (transformar con [Fórmula de derivadas](#form-u3-derivadas) absorbiendo CI $\to$ despejar $Y(s)$ $\to$ descomponer en tabla mínima $\to$ antitransformar) ilustrado en [Figura 3.2](#fig-u3-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 27/02/2024, Ej. 4)

### Final 27/02/2024 — Ej. 5 {#final-2024-02b-ej5}

**Temas evaluados:** [Serie de Fourier](#form-u4-serie-fourier) · [Convergencia de Dirichlet](#form-u4-dirichlet)
**Enunciado:** Para $f(x) = 2 + x$ en $(-2, 0)$ y $f(x) = 3$ en $(0, 2)$ ($T = 4$): (a) determine su serie de Fourier y los valores de convergencia en discontinuidades; (b) halle a qué valor converge en $x = -200$, $x = 122$, $x = 5$ y $x = -3{,}4$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Inciso (a) — Coeficientes de Fourier ($T = 4 \implies L = 2,\ \omega_n = \frac{n\pi}{2}$):**
- **Término constante $a_0$:**
  $$a_0 = \frac{1}{2}\left[\int_{-2}^{0}(2 + x)\,dx + \int_0^2 3\,dx\right] = \frac{1}{2}\left\{\left[2x + \frac{x^2}{2}\right]_{-2}^0 + 6\right\} = \frac{1}{2}\bigl[(0 - (-4 + 2)) + 6\bigr] = \frac{1}{2}(2 + 6) = 4 \implies \frac{a_0}{2} = 2.$$
- **Coeficientes $a_n$ ($n \ge 1$):**
  $$\int_0^2 3\cos\!\left(\frac{n\pi x}{2}\right)dx = \left[\frac{6}{n\pi}\operatorname{sen}\!\left(\frac{n\pi x}{2}\right)\right]_0^2 = 0.$$
  Para $\int_{-2}^0 (2+x)\cos\!\left(\frac{n\pi x}{2}\right)dx$, por partes ($u = 2+x,\ du = dx;\ v = \frac{2}{n\pi}\operatorname{sen}\!\left(\frac{n\pi x}{2}\right)$):
  $$= \underbrace{\left[(2+x)\frac{2}{n\pi}\operatorname{sen}\!\left(\frac{n\pi x}{2}\right)\right]_{-2}^0}_{0} - \frac{2}{n\pi}\int_{-2}^0 \operatorname{sen}\!\left(\frac{n\pi x}{2}\right)dx = \frac{4}{n^2\pi^2}\Bigl[\cos\!\left(\frac{n\pi x}{2}\right)\Bigr]_{-2}^0 = \frac{4\bigl(1 - (-1)^n\bigr)}{n^2\pi^2}.$$
  Dividiendo por $L = 2$:
  $$a_n = \frac{2\bigl(1 - (-1)^n\bigr)}{\pi^2 n^2}.$$
- **Coeficientes $b_n$ ($n \ge 1$):**
  $$\int_0^2 3\operatorname{sen}\!\left(\frac{n\pi x}{2}\right)dx = \left[-\frac{6}{n\pi}\cos\!\left(\frac{n\pi x}{2}\right)\right]_0^2 = \frac{6\bigl(1 - (-1)^n\bigr)}{n\pi}.$$
  Para $\int_{-2}^0 (2+x)\operatorname{sen}\!\left(\frac{n\pi x}{2}\right)dx$, por partes ($u = 2+x,\ du = dx;\ v = -\frac{2}{n\pi}\cos\!\left(\frac{n\pi x}{2}\right)$):
  $$= \left[-(2+x)\frac{2}{n\pi}\cos\!\left(\frac{n\pi x}{2}\right)\right]_{-2}^0 + \frac{2}{n\pi}\underbrace{\int_{-2}^0 \cos\!\left(\frac{n\pi x}{2}\right)dx}_{0} = -\frac{4}{n\pi}.$$
  Sumando y dividiendo por $L = 2$:
  $$b_n = \frac{1}{2}\left[\frac{6 - 6(-1)^n - 4}{n\pi}\right] = \frac{1 - 3(-1)^n}{\pi n}.$$
- **Serie resultante:**
  $$f(x) \sim 2 + \sum_{n=1}^{\infty}\left[\frac{2\bigl(1 - (-1)^n\bigr)}{\pi^2 n^2}\cos\!\left(\frac{n\pi x}{2}\right) + \frac{1 - 3(-1)^n}{\pi n}\operatorname{sen}\!\left(\frac{n\pi x}{2}\right)\right].$$
  *(Verificado en SymPy: `a0 = 4, an = 2*(1 - (-1)^n)/(pi^2*n^2), bn = (1 - 3*(-1)^n)/(pi*n)`.)*
- **Discontinuidades (Dirichlet):**
  - En $x = 4k$: $\tilde{f}(0^-) = 2,\ \tilde{f}(0^+) = 3 \implies S(4k) = \dfrac{2 + 3}{2} = \dfrac{5}{2} = 2{,}5$.
  - En $x = 4k + 2$: $\tilde{f}(2^-) = 3,\ \tilde{f}(-2^+) = 2 + (-2) = 0 \implies S(4k+2) = \dfrac{3 + 0}{2} = \dfrac{3}{2} = 1{,}5$.

**Inciso (b) — Reducción por período $T = 4$ al intervalo $[-2, 2)$:**
1. $x = -200 = (-50)(4) + 0 \equiv 0 \implies$ salto $\implies S(-200) = \dfrac{5}{2} = 2{,}5$.
2. $x = 122 = 31(4) - 2 \equiv -2 \equiv 2 \implies$ salto $\implies S(122) = \dfrac{3}{2} = 1{,}5$.
3. $x = 5 = 1(4) + 1 \equiv 1 \in (0, 2) \implies$ continuo $\implies S(5) = f(1) = 3$.
4. $x = -3{,}4 + 4 = 0{,}6 \in (0, 2) \implies$ continuo $\implies S(-3{,}4) = f(0{,}6) = 3$.

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 27/02/2024, Ej. 5)

---

## Mesa — Final 06/02/2024

### Final 06/02/2024 — Ej. 1 {#final-2024-02a-ej1}

**Temas evaluados:** [Ecuación de Bernoulli](#form-u1-bernoulli) · [Mezclas](#form-u1-mezclas)
**Enunciado:** (a) Explique cómo resolver $y' + a(x)y = b(x)y^n$ considerando todos los valores de $n$. (b) *(Informática)* Refiérase a la EDO de mezclas y clasifíquela. *(Torricelli omitido.)*

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Identificarla como **ecuación de Bernoulli** y cubrir los tres casos ($n = 0$ lineal, $n = 1$ separable, $n \neq 0, 1$ sustitución $v = y^{1-n}$) según [Fórmula de Bernoulli](#form-u1-bernoulli).
- **Inciso (b):** Balance $\frac{dA}{dt} = r_e c_e - r_s\frac{A}{V(t)}$ con $V(t) = V_0 + (r_e - r_s)t$: EDO **lineal de 1.° orden**, no homogénea si $c_e > 0$ (ver [Fórmula de mezclas](#form-u1-mezclas), [Figura 1.5](#fig-u1-05) y [Ejercicio 1.5](#ej-u1-05)).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 06/02/2024, Ej. 1)

### Final 06/02/2024 — Ej. 2 {#final-2024-02a-ej2}

**Temas evaluados:** [Escalón unitario](#tema-u3-traslacion-escalon-escala) · [Transformada de una integral](#form-u3-integral)
**Enunciado:** (i) A partir de la gráfica de $f(t)$, grafique: (c) $f(t)\mathcal{U}(t-a)$; (d) $f(t)-f(t)\mathcal{U}(t-b)$; (e) $f(t)[\mathcal{U}(t-a)-\mathcal{U}(t-b)]$; (f) $f(t-a)[\mathcal{U}(t-a)-\mathcal{U}(t-b)]$. (ii) Enuncie y demuestre la Transformada de Laplace de una integral.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (i):** Remitirse a [Figura 3.3](#fig-u3-03) para (c), (d) y (e). **Atención especial en (f):** $f(t - a)[\mathcal{U}(t - a) - \mathcal{U}(t - b)]$ primero **desplaza** la curva $f(t)$ hacia la derecha $a$ unidades (de modo que el arranque en $t = 0$ pasa a $t = a$) y luego **la recorta** en la ventana $[a, b)$, valiendo $0$ fuera de $[a, b)$.
- **Inciso (ii) — Demostración obligatoria #9:** Ver [Fórmula de la integral](#form-u3-integral).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 06/02/2024, Ej. 2)

### Final 06/02/2024 — Ej. 3 {#final-2024-02a-ej3}

**Temas evaluados:** [Sistemas de EDO y redes eléctricas](#tema-u3-sistemas-edo-redes) · [Leyes de Kirchhoff](#form-u3-redes-dos-mallas)
**Enunciado:** En la red $R_1, L_1, R_2, L_2$ (fuente $E$ e $i_1$ por $R_1$ hacia nodo central; rama $i_2$ con $L_1, R_2$; rama $i_3$ con $L_2$), dada $L_1\frac{di_2}{dt} + (R_1 + R_2)i_2 + R_1 i_3 = E(t)$: (a) escriba la otra EDO; (b) explique cómo se resuelve el sistema por Laplace para hallar $i_2$ e $i_1$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — 2.ª Ley de Kirchhoff:**
  Por ley de nodos se cumple $i_1(t) = i_2(t) + i_3(t)$. Recorriendo el **lazo exterior** ($E \to R_1 \to L_2$):
  $$E(t) - R_1 i_1 - L_2\frac{di_3}{dt} = 0 \implies L_2\frac{di_3}{dt} + R_1(i_2 + i_3) = E(t) \implies L_2\frac{di_3}{dt} + R_1 i_2 + R_1 i_3 = E(t).$$
  *(Forma equivalente restando las dos mallas — lazo derecho cerrado: $L_2\frac{di_3}{dt} - L_1\frac{di_2}{dt} - R_2 i_2 = 0$.)*

- **Inciso (b) — Procedimiento por Transformada de Laplace:**
  1. Transformar ambas EDO con [Transformada de derivadas](#form-u3-derivadas) incorporando $i_2(0)$ e $i_3(0)$:
     $$\begin{cases} \bigl(L_1 s + R_1 + R_2\bigr)I_2(s) + R_1 I_3(s) = \mathcal{E}(s) + L_1 i_2(0),\\ R_1 I_2(s) + \bigl(L_2 s + R_1\bigr)I_3(s) = \mathcal{E}(s) + L_2 i_3(0). \end{cases}$$
  2. Resolver el sistema algebraico $2 \times 2$ (por Cramer o eliminación) para obtener $I_2(s)$ e $I_3(s)$ en forma de funciones racionales de $s$.
  3. Antitransformar mediante fracciones parciales y tabla mínima para recuperar $i_2(t)$ e $i_3(t)$.
  4. Reconstruir la corriente principal usando la ley de nodos: **$i_1(t) = i_2(t) + i_3(t)$**. *(Ejemplo numérico completo en [Ejercicio 3.6](#ej-u3-06)).*

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 06/02/2024, Ej. 3)

### Final 06/02/2024 — Ej. 4 {#final-2024-02a-ej4}

**Temas evaluados:** [Ecuaciones integro-diferenciales](#tema-u3-derivadas-convolucion-integral) · [Transformada $z$](#tema-u3-transformada-z)
**Enunciado:** (a) Explique cómo usar Laplace para resolver ecuaciones difero-integrales. (b) Defina Transformada $z$ y dé un ejemplo.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Aplicar simultáneamente [Transformada de derivadas](#form-u3-derivadas) y [Teorema de Convolución](#form-u3-convolucion) / [integral](#form-u3-integral), despejar $Y(s)$ algebraicamente y antitransformar (ver caso Volterra en [Ejercicio 3.4](#ej-u3-04)).
- **Inciso (b):** Definir $\mathcal{Z}\{x[n]\} = \sum_{n=-\infty}^{\infty} x[n]z^{-n}$ junto con su Región de Convergencia (ROC) ([Fórmula](#form-u3-transformada-z)) y ejemplificar con el escalón discreto $u[n] \longleftrightarrow \frac{z}{z - 1}$ ($\lvert z \rvert > 1$) o $a^n u[n]$. Ver [Ejercicio 3.7](#ej-u3-07) y [Figura 3.7](#fig-u3-07).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 06/02/2024, Ej. 4)

### Final 06/02/2024 — Ej. 5 {#final-2024-02a-ej5}

**Temas evaluados:** [Simetría impar](#form-u4-simetrias-medio-intervalo) · [Fuerza impulsora periódica](#form-u4-fuerza-impulsora)
**Enunciado:** (a) Refiérase al desarrollo en serie de Fourier de una función periódica impar. (b) Halle una solución particular $x_p(t)$ de $m\frac{d^2x}{dt^2} + kx = f(t)$ donde $f(t) = t$ en $0 < t < 1$ (extendida de forma impar, período $T = 2$).

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Si $f(-t) = -f(t)$, se anulan $a_0 = a_n = 0$ y solo se calculan $b_n = \frac{2}{L}\int_0^L f(t)\operatorname{sen}\!\left(\frac{n\pi t}{L}\right)dt$ ([Fórmula](#form-u4-simetrias-medio-intervalo)).
- **Inciso (b) — Resolución paso a paso ($L = 1,\ T = 2,\ \omega_n = n\pi$):**
  1. **Serie de senos de $f(t) = t$ en $(0, 1)$:** integrando por partes ($u = t,\ du = dt;\ dv = \operatorname{sen}(n\pi t)\,dt,\ v = -\frac{\cos(n\pi t)}{n\pi}$):
     $$b_n = 2\int_0^1 t\operatorname{sen}(n\pi t)\,dt = 2\left\{\left[-t\frac{\cos(n\pi t)}{n\pi}\right]_0^1 + \frac{1}{n\pi}\underbrace{\int_0^1 \cos(n\pi t)\,dt}_{0}\right\} = -\frac{2\cos(n\pi)}{n\pi} = \frac{2(-1)^{n+1}}{n\pi}.$$
     *(Verificado con SymPy: `bn = -2*(-1)^n/(pi*n)`.)*
  2. **Solución particular $x_p(t)$:** suponiendo no resonancia ($k \neq m n^2 \pi^2$ para todo $n \in \mathbb{N}$), por [Fórmula de fuerza impulsora](#form-u4-fuerza-impulsora):
     $$x_p(t) = \frac{2}{\pi}\sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{n\bigl(k - m n^2 \pi^2\bigr)}\operatorname{sen}(n\pi t).$$
     *(Si existiera algún $n_0$ tal que $\omega_0 = \sqrt{k/m} = n_0\pi$, ese armónico entraría en resonancia pura y requeriría un término secular proporcional a $t\cos(n_0\pi t)$.)*

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 06/02/2024, Ej. 5)

---

## Mesa — Final Noviembre 2023

### Final Nov 2023 — Ej. 1 {#final-2023-11-ej1}

**Temas evaluados:** [Factor integrante](#form-u1-factor-integrante) · [Mezclas](#form-u1-mezclas)
**Enunciado:** (a) Explique cómo resolver $y' + a(x)y = b(y)$ *(errata impresa por $b(x)$)* e indique su tipo. (b) *(Informática)* EDO de mezclas y clasificación.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Aclaración de errata:** El impreso dice $b(y)$ por error tipográfico en lugar de **$b(x)$**. Se trata de una **EDO lineal de 1.° orden**, que se resuelve multiplicando por $\mu(x) = e^{\int a(x)\,dx}$ según [Fórmula](#form-u1-factor-integrante). *(Si fuese literalmente $b(y)$ no lineal, dejaría de ser lineal).*
- **Inciso (b):** Ver [Fórmula de mezclas](#form-u1-mezclas) y [Final 06/02/2024 — Ej. 1](#final-2024-02a-ej1).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2023, Ej. 1)

### Final Nov 2023 — Ej. 2 {#final-2023-11-ej2}

**Temas evaluados:** [Escalón unitario](#tema-u3-traslacion-escalon-escala) · [Delta de Dirac](#form-u3-dirac)
**Enunciado:** (i) Grafique $f(t)-f(t)\mathcal{U}(t-a)$, $f(t-b)\mathcal{U}(t-b)$, $f(t)\mathcal{U}(t-a)$ y $f(t)-f(t)\mathcal{U}(t-b)$. (ii) Enuncie y demuestre la Transformada de Laplace del impulso unitario en $t = t_0$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (i):** Ver los 4 gráficos exactos y sus expresiones analíticas en [Figura 3.3](#fig-u3-03).
- **Inciso (ii) — Demostración obligatoria #7:** Ver deducción por límite del pulso rectangular y L'Hôpital en [Fórmula de Dirac](#form-u3-dirac) y [Figura 3.5](#fig-u3-05).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2023, Ej. 2)

### Final Nov 2023 — Ej. 3 {#final-2023-11-ej3}

**Temas evaluados:** [Sistemas de EDO y redes eléctricas](#tema-u3-sistemas-edo-redes)
**Enunciado:** Red eléctrica (figura impresa: fuente $E$, inductor $L$, resistor $R$ y capacitor $C$ con $i_1 = i_2 + i_3$; ecuación impresa: $L_2\frac{di_3}{dt} + R_1 i_2 + R_1 i_3 = E(t)$). (a) Escriba la otra EDO. (b) Explique la resolución por Laplace para hallar $i_2$ e $i_1$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**⚠️ Aclaración de errata impresa en el banco:** La ecuación impresa $L_2\frac{di_3}{dt} + R_1 i_2 + R_1 i_3 = E(t)$ **no corresponde** a los componentes del diagrama ($L, R, C$), sino al enunciado de una red $R_1 L_1 R_2 L_2$ (exactamente la misma red del [Final 06/02/2024 — Ej. 3](#final-2024-02a-ej3)).
- **Para la ecuación impresa ($R_1 L_1 R_2 L_2$):** la EDO compañera es $L_1\frac{di_2}{dt} + (R_1 + R_2)i_2 + R_1 i_3 = E(t)$, y se resuelve por Laplace exactamente como en [Final 06/02/2024 — Ej. 3](#final-2024-02a-ej3).
- **Para el diagrama impreso ($E, L, R, C$ con $i_1 = i_2 + i_3$):** aplicando Kirchhoff en la malla izquierda y derivando la malla derecha:
  $$\begin{cases} L\left(\dfrac{di_2}{dt} + \dfrac{di_3}{dt}\right) + R i_2 = E(t),\\[6pt] R\dfrac{di_2}{dt} - \dfrac{1}{C}i_3 = 0. \end{cases}$$
  Luego se transforma ambas ecuaciones con Laplace, se resuelve el sistema $2 \times 2$ para $I_2(s)$ e $I_3(s)$, se antitransforma y se calcula $i_1(t) = i_2(t) + i_3(t)$.

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2023, Ej. 3)

### Final Nov 2023 — Ej. 4 {#final-2023-11-ej4}

**Temas evaluados:** [Transformada de derivadas](#form-u3-derivadas) · [PVI por Laplace](#tema-u3-inversa-derivadas-edo)
**Enunciado:** (a) Enuncie el teorema de la Transformada de Laplace de una derivada. (b) Explique en general cómo se usa Laplace para resolver EDO lineales.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Enunciar $\mathcal{L}\{f^{(n)}(t)\} = s^n F(s) - \sum_{k=0}^{n-1} s^{n-1-k} f^{(k)}(0)$ con sus hipótesis ([Fórmula de derivadas](#form-u3-derivadas)) y el flujo operativo de 4 pasos de la [Figura 3.2](#fig-u3-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2023, Ej. 4)

### Final Nov 2023 — Ej. 5 {#final-2023-11-ej5}

**Temas evaluados:** [Simetría impar](#form-u4-simetrias-medio-intervalo) · [Fuerza impulsora periódica](#form-u4-fuerza-impulsora)
**Enunciado:** Serie de Fourier de una función impar y aplicación a $mx'' + kx = f(t)$ con $f(t) = t$ en $0 < t < 1$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Consigna idéntica a [Final 06/02/2024 — Ej. 5](#final-2024-02a-ej5): $b_n = \frac{2(-1)^{n+1}}{n\pi}$ y $x_p(t) = \frac{2}{\pi}\sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{n(k - mn^2\pi^2)}\operatorname{sen}(n\pi t)$ (si $k \neq mn^2\pi^2$).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final Noviembre 2023, Ej. 5)

---

## Mesa — Final 25/07/2023

### Final 25/07/2023 — Ej. 1 {#final-2023-07b-ej1}

**Temas evaluados:** [Definiciones y primitiva a EDO](#tema-u1-definiciones-y-primitiva)
**Enunciado:** (a) Defina ED, solución general y particular con ejemplo. (b) Explique cómo hallar la ED de una familia de curvas y resuelva un ejemplo.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver definiciones y ejemplos en [Tema 1.1](#tema-u1-definiciones-y-primitiva) y resolución paso a paso de obtención de EDO desde una familia biparamétrica en [Ejercicio 1.1](#ej-u1-01).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 25/07/2023, Ej. 1)

### Final 25/07/2023 — Ej. 2 {#final-2023-07b-ej2}

**Temas evaluados:** [Superposición orden superior](#tema-u2-teoria-preliminar-wronskiano) · [Homogéneas con coef. constantes](#tema-u2-homogeneas-coef-constantes)
**Enunciado:** (a) Concepto y solución de una EDO lineal homogénea de orden $n$ con ejemplo. (b) Enuncie y demuestre el principio de superposición para $n = 4$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver **Demostración obligatoria #1** (explicitada hasta $n = 4$) en [Fórmula de superposición](#form-u2-superposicion) y estructura de conjunto fundamental en [Tema 2.1](#tema-u2-teoria-preliminar-wronskiano) y [Ejercicio 2.2](#ej-u2-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 25/07/2023, Ej. 2)

### Final 25/07/2023 — Ej. 3 {#final-2023-07b-ej3}

**Temas evaluados:** [Masa-resorte amortiguado](#tema-u2-masa-resorte-libre) · [PVI por Laplace](#tema-u3-inversa-derivadas-edo) · [1.° Traslación](#form-u3-primer-traslacion)
**Enunciado:** (a) Defina Transformada de Laplace. (b) Una pesa de $4\text{ lb}$ estira $2\text{ pies}$ un resorte. Se suelta desde el reposo a $18\text{ pulgadas}$ **arriba** de la posición de equilibrio en un medio con amortiguamiento $\frac{7}{8}$ de la velocidad instantánea. Use **Transformada de Laplace** para hallar $x(t)$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Ver [Definición formal](#form-u3-definicion-laplace).
- **Inciso (b) — Conversión obligatoria de unidades (sistema inglés, ver trampa en [Tema 2.4](#tema-u2-masa-resorte-libre)):**
  - $m = \dfrac{W}{g} = \dfrac{4}{32} = \dfrac{1}{8}\text{ slug}$.
  - $k = \dfrac{W}{s} = \dfrac{4}{2} = 2\text{ lb/pie}$.
  - $\beta = \dfrac{7}{8}\text{ lb}\cdot\text{s/pie}$.
  - Condiciones iniciales ($+x$ hacia abajo): $x(0) = -18\text{ pulg} = -\dfrac{18}{12} = -\dfrac{3}{2}\text{ pies}$, $x'(0) = 0$.

  **1. Planteo de la EDO:**
  $$\frac{1}{8}x'' + \frac{7}{8}x' + 2x = 0 \xrightarrow{\times 8} x'' + 7x' + 16x = 0.$$

  **2. Transformada de Laplace:** aplicando [Transformada de derivadas](#form-u3-derivadas):
  $$\left(s^2 X(s) - s\left(-\frac{3}{2}\right) - 0\right) + 7\left(s X(s) - \left(-\frac{3}{2}\right)\right) + 16 X(s) = 0$$
  $$(s^2 + 7s + 16)X(s) = -\frac{3}{2}(s + 7) \implies X(s) = -\frac{3(s + 7)}{2(s^2 + 7s + 16)}.$$

  **3. Completamiento de cuadrados y 1.° Teorema de Traslación:**
  $$s^2 + 7s + 16 = \left(s + \frac{7}{2}\right)^2 + 16 - \frac{49}{4} = \left(s + \frac{7}{2}\right)^2 + \frac{15}{4}.$$
  Separando el numerador como $s + 7 = \left(s + \frac{7}{2}\right) + \frac{7}{2}$:
  $$X(s) = -\frac{3}{2}\left[\frac{s + \frac{7}{2}}{\left(s + \frac{7}{2}\right)^2 + \left(\frac{\sqrt{15}}{2}\right)^2} + \frac{7}{\sqrt{15}}\cdot\frac{\frac{\sqrt{15}}{2}}{\left(s + \frac{7}{2}\right)^2 + \left(\frac{\sqrt{15}}{2}\right)^2}\right].$$
  Antitransformando con [Primer Teorema de Traslación](#form-u3-primer-traslacion) y [Tabla mínima](#form-u3-tabla-memoria):
  $$x(t) = -\frac{3}{2}e^{-7t/2}\left[\cos\!\left(\frac{\sqrt{15}}{2}\,t\right) + \frac{7}{\sqrt{15}}\operatorname{sen}\!\left(\frac{\sqrt{15}}{2}\,t\right)\right]\text{ pies.}$$
  *(Verificado en SymPy: `x''+7x'+16x = 0`, `x(0) = -3/2`, `x'(0) = 0`. Comparar con resolución clásica en [Ejercicio 2.4](#ej-u2-04).)*

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 25/07/2023, Ej. 3)

### Final 25/07/2023 — Ej. 4 {#final-2023-07b-ej4}

**Temas evaluados:** [Existencia Laplace](#form-u3-existencia) · [Convolución](#form-u3-convolucion) · [2.° Traslación](#form-u3-segundo-traslacion)
**Enunciado:** Conteste V/F o complete justificando: (i) Si $f$ no es continua por tramos en $[0, \infty)$, entonces $\mathcal{L}\{f(t)\}$ no existe. (ii) $\mathcal{L}^{-1}\{F(s)G(s)\} = \mathcal{L}^{-1}\{F(s)\}\mathcal{L}^{-1}\{G(s)\}$. (iii) $\mathcal{L}\{\operatorname{sen} t\,\mathcal{U}(t - \pi)\} = \dots$

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **(i) FALSO:** las hipótesis de [Fórmula de existencia](#form-u3-existencia) son **suficientes**, no necesarias (contraejemplo clásico: $f(t) = t^{-1/2}$ diverge en $0^+$, pero $\mathcal{L}\{t^{-1/2}\} = \sqrt{\pi/s}$ existe para $s > 0$; ver [Figura 3.1](#fig-u3-01)).
- **(ii) FALSO:** la antitransformada no es multiplicativa; corresponde al **producto de convolución** $(f * g)(t) = \int_0^t f(\tau)g(t - \tau)\,d\tau$ ([Fórmula de convolución](#form-u3-convolucion)).
- **(iii)** Aplicando [2.° Teorema de traslación](#form-u3-segundo-traslacion) ($\operatorname{sen}(t + \pi) = -\operatorname{sen} t$):
  $$\mathcal{L}\{\operatorname{sen} t\,\mathcal{U}(t - \pi)\} = e^{-\pi s}\mathcal{L}\{\operatorname{sen}(t + \pi)\} = -\frac{e^{-\pi s}}{s^2 + 1}.$$
  *(Ver [Ejercicio 3.3](#ej-u3-03).)*

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 25/07/2023, Ej. 4)

### Final 25/07/2023 — Ej. 5 {#final-2023-07b-ej5}

**Temas evaluados:** [Convergencia de Dirichlet](#form-u4-dirichlet) · [Fuerza impulsora periódica](#tema-u4-fuerza-impulsora-periodica)
**Enunciado:** (a) Concepto de serie de Fourier y condiciones de convergencia. (b) Explique cómo usar series de Fourier para hallar $x_p(t)$ ante una fuerza impulsora periódica.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver [Fórmula de Fourier](#form-u4-serie-fourier), [Teorema de Dirichlet](#form-u4-dirichlet) y la **Demostración obligatoria #13** en [Tema 4.4](#tema-u4-fuerza-impulsora-periodica).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 25/07/2023, Ej. 5)

---

## Mesa — Final 01/07/2023

### Final 01/07/2023 — Ej. 1 {#final-2023-07a-ej1}

**Temas evaluados:** [PVI y Existencia y Unicidad](#form-u1-existencia-unicidad)
**Enunciado:** Defina PVI de 1.° orden, enuncie el Teorema de Existencia y Unicidad y aplíquelo a $xy' = y$, $y(1) = 1$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Enunciar [Fórmula E&U](#form-u1-existencia-unicidad). Despejamos en forma normal:
$$y' = \frac{y}{x} = f(x, y), \qquad (x_0, y_0) = (1, 1).$$
1. $f(x, y) = \dfrac{y}{x}$ es continua en $\mathbb{R}^2 \setminus \{x = 0\}$.
2. $\dfrac{\partial f}{\partial y} = \dfrac{1}{x}$ es continua en $\mathbb{R}^2 \setminus \{x = 0\}$.
3. Como $(1, 1)$ pertenece al semiplano abierto **$x > 0$**, existe un rectángulo abierto $R$ contenido en $\{x > 0\}$ donde ambas hipótesis valen. Por lo tanto, el teorema **sí garantiza solución única** en $(0, \infty)$ (la solución única es $y(x) = x$).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/07/2023, Ej. 1)

### Final 01/07/2023 — Ej. 2 {#final-2023-07a-ej2}

**Temas evaluados:** [Duplicidad exponencial](#form-u2-duplicidad-exp) · [Coeficientes indeterminados](#tema-u2-no-homogeneas-coef-indeterminados)
**Enunciado:** Para $ay'' + by' + cy = e^{kx}$, si $k$ es raíz simple de la ecuación auxiliar, demuestre que $y_p = Axe^{kx}$ con $A = \frac{1}{2ak - b}$ *(errata impresa; corresponde $A = \frac{1}{2ak + b}$)*.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**Demostración obligatoria #4 (con aclaración de errata histórica):** Sustituir $y_p = Axe^{kx}$, $y_p' = A(1+kx)e^{kx}$, $y_p'' = A(2k+k^2 x)e^{kx}$. El término en $x e^{kx}$ se anula por ser $ak^2 + bk + c = 0$, quedando $A(2ak + b)e^{kx} = e^{kx} \implies A = \dfrac{1}{2ak + b}$ (con $2ak + b \neq 0$ por ser raíz **simple**). Ver demostración sin saltos en [Fórmula de duplicidad](#form-u2-duplicidad-exp).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/07/2023, Ej. 2)

### Final 01/07/2023 — Ej. 3 {#final-2023-07a-ej3}

**Temas evaluados:** [Movimiento forzado y resonancia pura](#tema-u2-masa-resorte-forzado-lrc) · [Fórmula resonancia](#form-u2-forzado-resonancia)
**Enunciado:** Refiérase al sistema masa-resorte en movimiento forzado, movimiento forzado no amortiguado y resonancia pura.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Contrastando $\omega \neq \omega_0$ (batimiento/acotado) frente a $\omega = \omega_0$ (crecimiento lineal envolvente $\pm Ct$ en [Figura 2.6](#fig-u2-06)). Ver [Fórmula de resonancia](#form-u2-forzado-resonancia) y [Tema 2.5](#tema-u2-masa-resorte-forzado-lrc).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/07/2023, Ej. 3)

### Final 01/07/2023 — Ej. 4 {#final-2023-07a-ej4}

**Temas evaluados:** [Delta de Dirac](#form-u3-dirac) · [Red eléctrica de 2 mallas](#form-u3-redes-dos-mallas)
**Enunciado:** (a) Enuncie y demuestre $\mathcal{L}\{\delta(t - t_0)\}$. (b) Resuelva por Laplace $i_2(t)$ en la red $L = 1\text{ H},\ R_1 = 10\,\Omega,\ R_2 = 5\,\Omega,\ C = 0{,}2\text{ F}$ con $E(t) = 120$ en $(0, 2)$ y $0$ para $t > 2$, $i_2(0) = i_3(0) = 0$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Demostración obligatoria #7:** Ver [Fórmula de Dirac](#form-u3-dirac) y [Figura 3.5](#fig-u3-05).
- **Inciso (b):** La 2.ª ecuación es $i_2' + i_3' + 10i_2 = 120[1 - \mathcal{U}(t - 2)]$. Desarrollo completo verificado en SymPy y esquema en `schemdraw` disponibles en [Ejercicio 3.6](#ej-u3-06) y [Figura 3.6](#fig-u3-06).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/07/2023, Ej. 4)

### Final 01/07/2023 — Ej. 5 {#final-2023-07a-ej5}

**Temas evaluados:** [Serie de Fourier](#form-u4-serie-fourier) · [Convergencia de Dirichlet](#form-u4-dirichlet)
**Enunciado:** (a) Defina el desarrollo en serie de Fourier de una función periódica $f$. (b) Obtenga la serie de la onda diente de sierra decreciente de período $T$ definida por $f(t) = 1 - \dfrac{t}{T}$ en $(0, T)$. (c) Indique los valores de convergencia en todas las discontinuidades.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Ver [Fórmula de Fourier](#form-u4-serie-fourier).
- **Inciso (b) — Cálculo paso a paso ($L = T/2,\ \omega_n = \frac{2n\pi}{T}$):**
  - **$a_0$:**
    $$a_0 = \frac{2}{T}\int_0^T \left(1 - \frac{t}{T}\right)dt = \frac{2}{T}\left[t - \frac{t^2}{2T}\right]_0^T = \frac{2}{T}\left(\frac{T}{2}\right) = 1 \implies \frac{a_0}{2} = \frac{1}{2}.$$
  - **$a_n$ ($n \ge 1$):** por partes ($u = 1 - t/T,\ du = -dt/T;\ v = \frac{T}{2n\pi}\operatorname{sen}\!\left(\frac{2n\pi t}{T}\right)$):
    $$a_n = \frac{2}{T}\left\{\underbrace{\left[\left(1 - \frac{t}{T}\right)\frac{T}{2n\pi}\operatorname{sen}\!\left(\frac{2n\pi t}{T}\right)\right]_0^T}_{0} + \frac{1}{2n\pi}\int_0^T \operatorname{sen}\!\left(\frac{2n\pi t}{T}\right)dt\right\} = \frac{1}{n\pi T}\left[-\frac{T}{2n\pi}\cos\!\left(\frac{2n\pi t}{T}\right)\right]_0^T = 0.$$
  - **$b_n$ ($n \ge 1$):** por partes ($u = 1 - t/T,\ du = -dt/T;\ v = -\frac{T}{2n\pi}\cos\!\left(\frac{2n\pi t}{T}\right)$):
    $$b_n = \frac{2}{T}\left\{\left[-\left(1 - \frac{t}{T}\right)\frac{T}{2n\pi}\cos\!\left(\frac{2n\pi t}{T}\right)\right]_0^T - \frac{1}{2n\pi}\underbrace{\int_0^T \cos\!\left(\frac{2n\pi t}{T}\right)dt}_{0}\right\} = \frac{2}{T}\left[0 - \left(-\frac{T}{2n\pi}\right)\right] = \frac{1}{n\pi}.$$
  - **Serie resultante:**
    $$f(t) \sim \frac{1}{2} + \frac{1}{\pi}\sum_{n=1}^{\infty} \frac{1}{n}\operatorname{sen}\!\left(\frac{2n\pi t}{T}\right).$$
    *(Verificado con SymPy: `a0 = 1, an = 0, bn = 1/(pi*n)`.)*
- **Inciso (c) — Discontinuidades:** en todo $t = kT$ ($k \in \mathbb{Z}$), $\tilde{f}(kT^-) = 0$ y $\tilde{f}(kT^+) = 1$, por lo que la serie converge a **$\frac{0 + 1}{2} = \frac{1}{2}$** (por [Dirichlet](#form-u4-dirichlet)).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/07/2023, Ej. 5)

### Final 01/07/2023 — Ej. 6 {#final-2023-07a-ej6}

**Temas evaluados:** [Ecuación de onda](#tema-u5-ecuacion-onda) · [Soluciones producto](#form-u5-ecuacion-onda)
**Enunciado (Informática):** Explique cómo se obtiene la ecuación de onda y determine una solución producto para $-\lambda^2 < 0$. *(Inciso de transmisión de calor omitido por ser exclusivo de Industrial.)*

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Deducción física completa desde las 7 hipótesis y Segunda Ley de Newton en [Tema 5.2](#tema-u5-ecuacion-onda) ([Figura 5.2](#fig-u5-02)). Con $\frac{X''}{X} = \frac{T''}{a^2 T} = -\lambda^2$:
$$u(x, t) = \bigl[c_1\cos(\lambda x) + c_2\operatorname{sen}(\lambda x)\bigr]\bigl[c_3\cos(a\lambda t) + c_4\operatorname{sen}(a\lambda t)\bigr].$$
Ver paso a paso en [Ejercicio 5.2](#ej-u5-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 01/07/2023, Ej. 6 — inciso Informática)

---

## Mesa — Final 13/12/2022

### Final 13/12/2022 — Ej. 1 {#final-2022-12-ej1}

**Temas evaluados:** [Movimiento forzado y resonancia pura](#tema-u2-masa-resorte-forzado-lrc) · [Fórmula resonancia](#form-u2-forzado-resonancia)
**Enunciado:** Sistema masa-resorte inicialmente en equilibrio estático ($x(0) = 0,\ x'(0) = 0$) bajo $F_0\cos(\omega_0 t)$ con $\omega^2 = k/m$ *(etiquetas $\omega \leftrightarrow \omega_0$ invertidas respecto de la convención habitual)*. (A) Escriba la EDO estándar. (B) Resuelva para $\omega \neq \omega_0$ y para $\omega = \omega_0$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Aclarar explícitamente la notación del impreso ($\omega = \sqrt{k/m}$ natural y $\omega_0$ externa). EDO: $x'' + \omega^2 x = \frac{F_0}{m}\cos(\omega_0 t)$.
- Caso $\omega \neq \omega_0$: $x(t) = \frac{F_0}{m(\omega^2 - \omega_0^2)}\bigl[\cos(\omega_0 t) - \cos(\omega t)\bigr]$ (acotado; batimientos si $\omega_0 \approx \omega$).
- Caso $\omega = \omega_0$ (**resonancia pura**): $x(t) = \frac{F_0}{2m\omega}\,t\operatorname{sen}(\omega t)$ (amplitud creciente entre $\pm\frac{F_0}{2m\omega}t$).
Ver desarrollo completo en [Ejercicio 2.5](#ej-u2-05) y envolvente lineal en [Figura 2.6](#fig-u2-06).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 13/12/2022, Ej. 1)

### Final 13/12/2022 — Ej. 2 {#final-2022-12-ej2}

**Temas evaluados:** [Funciones periódicas Laplace](#form-u3-periodica) · [Cambio de escala](#form-u3-cambio-escala)
**Enunciado:** (a) Refiérase a la Transformada de Laplace de una función periódica. (b) Demuestre $\mathcal{L}^{-1}\{F(ks)\} = \frac{1}{k}f\!\left(\frac{t}{k}\right)$ para $k > 0$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Enunciar y demostrar [Fórmula periódica](#form-u3-periodica).
- **Inciso (b) — Demostración obligatoria #11 (escala frecuencial):** Partir de $\mathcal{L}\{f(t/k)\} = \int_0^\infty e^{-st}f(t/k)\,dt$, sustituir $u = t/k \implies dt = k\,du$, obtener $k\int_0^\infty e^{-(ks)u}f(u)\,du = kF(ks)$, dividir por $k$ y aplicar $\mathcal{L}^{-1}$. Ver [Fórmula de cambio de escala](#form-u3-cambio-escala).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 13/12/2022, Ej. 2)

### Final 13/12/2022 — Ej. 3 {#final-2022-12-ej3}

**Temas evaluados:** [Derivadas en $s$ / Convolución](#tema-u3-derivadas-convolucion-integral) · [Delta de Dirac](#form-u3-dirac)
**Enunciado:** Detalle las propiedades y resuelva: $\mathcal{L}^{-1}\left\{\dfrac{s^2}{(s^2 + 1)^2}\right\}$ y $\mathcal{L}\bigl\{4 - 4\delta(t - 4)\bigr\}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Primera expresión:** por convolución $\cos t * \cos t$ o derivada en $s$ (ver paso a paso en [Ejercicio 3.4](#ej-u3-04)):
  $$\mathcal{L}^{-1}\left\{\frac{s^2}{(s^2 + 1)^2}\right\} = \frac{1}{2}\bigl(\operatorname{sen} t + t\cos t\bigr).$$
- **Segunda expresión:** por linealidad, [Tabla de memoria](#form-u3-tabla-memoria) y [Delta de Dirac](#form-u3-dirac) (ver [Ejercicio 3.5](#ej-u3-05)):
  $$\mathcal{L}\bigl\{4 - 4\delta(t - 4)\bigr\} = \frac{4}{s} - 4e^{-4s}.$$

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 13/12/2022, Ej. 3)

### Final 13/12/2022 — Ej. 4 {#final-2022-12-ej4}

**Temas evaluados:** [Simetría oculta](#tema-u4-simetrias-medio-intervalo) · [Fenómeno de Gibbs](#tema-u4-convergencia-gibbs-sumas)
**Enunciado:** Para $f(t) = 0$ en $(-\pi, 0)$ y $f(t) = 2$ en $(0, \pi)$ ($T = 2\pi$): (a) grafique extensión periódica y convergencia; (b) proponga una transformación para lograr simetría; (c) escriba la serie de Fourier; (d) refiérase al fenómeno de Gibbs.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Restar el valor medio $c = 1$ para obtener $g(t) = f(t) - 1$ impar ($\pm 1$), hallar $b_{2k-1} = \frac{4}{\pi(2k-1)}$ y re-sumar $1$:
$$f(t) \sim 1 + \frac{4}{\pi}\sum_{k=1}^{\infty}\frac{\operatorname{sen}((2k-1)t)}{2k - 1}.$$
En saltos $t = k\pi$ converge a $\frac{0 + 2}{2} = 1$; el sobrepico de Gibbs persiste en $\approx 8{,}95\%$ del salto total ($\approx 0{,}179$ sobre $2$ y debajo de $0$). Ver paso a paso en [Ejercicio 4.3](#ej-u4-03), [Figura 4.3](#fig-u4-03) y [Figura 4.4](#fig-u4-04).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 13/12/2022, Ej. 4)

### Final 13/12/2022 — Ej. 5 {#final-2022-12-ej5}

**Temas evaluados:** [Ecuación de onda](#tema-u5-ecuacion-onda) · [Soluciones producto](#form-u5-ecuacion-onda)
**Enunciado (Informática):** Escriba la ecuación de onda y determine una solución producto para $\lambda^2 > 0$. *(Inciso de transmisión de calor omitido por ser exclusivo de Industrial.)*

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Con $a^2 u_{xx} = u_{tt}$ y constante de separación $\kappa = +\lambda^2 > 0$ ($\lambda > 0$), ambas EDO tienen raíces reales $\pm\lambda$ y $\pm a\lambda$:
$$u(x, t) = \bigl(c_1 e^{\lambda x} + c_2 e^{-\lambda x}\bigr)\bigl(c_3 e^{a\lambda t} + c_4 e^{-a\lambda t}\bigr).$$
*(Indicar que bajo extremos fijos $u(0, t) = u(L, t) = 0$ colapsa a la solución trivial.)* Ver desarrollo completo en [Ejercicio 5.2](#ej-u5-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 13/12/2022, Ej. 5 — inciso Informática)

---

## Mesa — Final 22/02/2022

### Final 22/02/2022 — Ej. 1 {#final-2022-02-ej1}

**Temas evaluados:** [Homogéneas con multiplicidades](#tema-u2-homogeneas-coef-constantes) · [Clasificación de ecuaciones](#tema-u1-definiciones-y-primitiva) · [Redes eléctricas](#tema-u3-sistemas-edo-redes)
**Enunciado:** (a) Si $m_1 = 3$ (mult. 1), $m_2 = -5$ (mult. 2) y $m_3 = 1$ (mult. 3), escriba la solución general homogénea. (b) Escriba el sistema asociado al circuito puramente resistivo de 2 mallas ($10\text{ V}$, $3\,\Omega$, rama central $5\,\Omega$ con $i_3$ hacia abajo, $6\,\Omega$, $27\text{ V}$) y clasifique cada ecuación.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Solución general de orden $6$:
  $$y(x) = c_1 e^{3x} + (c_2 + c_3 x)e^{-5x} + (c_4 + c_5 x + c_6 x^2)e^x.$$
  Ver [Ejercicio 2.2](#ej-u2-02).

- **Inciso (b) — Leyes de Kirchhoff y clasificación:**
  **Observación clave:** el circuito impreso **no contiene inductores ($L$) ni capacitores ($C$)**, solo resistores y fuentes continuas. Por lo tanto, el sistema obtenido **NO es diferencial** sino un **sistema algebraico lineal** (puede verse como orden $0$).
  Con la ley de nodos $i_3 = i_1 + i_2$ (corrientes $i_1$ entrando por la izquierda e $i_2$ entrando por la derecha hacia el nodo superior, bajando $i_3$ por $5\,\Omega$):
  $$\begin{cases} 3i_1 + 5i_3 = 10 \implies 8i_1 + 5i_2 = 10,\\ 6i_2 + 5i_3 = 27 \implies 5i_1 + 11i_2 = 27. \end{cases}$$
  Resolviendo por eliminación / Cramer (determinante $\Delta = 8(11) - 25 = 63$):
  $$i_1 = \frac{10(11) - 5(27)}{63} = -\frac{25}{63}\text{ A} \approx -0{,}397\text{ A}, \quad i_2 = \frac{8(27) - 5(10)}{63} = \frac{166}{63}\text{ A} \approx 2{,}635\text{ A}, \quad i_3 = i_1 + i_2 = \frac{141}{63} = \frac{47}{21}\text{ A} \approx 2{,}238\text{ A}.$$
  *(Verificado con SymPy: `3*i1+5*i3 = 10`, `6*i2+5*i3 = 27`. Si el sentido de $i_2$ fuese inverso, $i_3 = i_1 - i_2$ y cambia solo el signo de $i_2$.)*

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 22/02/2022, Ej. 1)

### Final 22/02/2022 — Ej. 2 {#final-2022-02-ej2}

**Temas evaluados:** [Definición y existencia Laplace](#form-u3-existencia) · [Cambio de escala temporal](#form-u3-cambio-escala)
**Enunciado:** (a) Defina Transformada de Laplace e indique condiciones de existencia. (b) Demuestre $\mathcal{L}\{g(at)\} = \frac{1}{a}G\!\left(\frac{s}{a}\right)$ para $a > 0$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** Ver [Definición formal](#form-u3-definicion-laplace) y [Condiciones suficientes](#form-u3-existencia).
- **Inciso (b) — Demostración obligatoria #11 (escala temporal):** Sustituir $u = at \implies t = u/a,\ dt = du/a$ en $\int_0^\infty e^{-st}g(at)\,dt = \frac{1}{a}\int_0^\infty e^{-(s/a)u}g(u)\,du = \frac{1}{a}G(s/a)$. Ver [Fórmula de cambio de escala](#form-u3-cambio-escala).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 22/02/2022, Ej. 2)

### Final 22/02/2022 — Ej. 3 {#final-2022-02-ej3}

**Temas evaluados:** [Fracciones impropias](#tema-u3-inversa-derivadas-edo) · [Traslación con escalón](#tema-u3-traslacion-escalon-escala)
**Enunciado:** Detalle propiedades y resuelva: $\mathcal{L}^{-1}\left\{\dfrac{s^2 - 1}{s^2 + 1}\right\}$ y $\mathcal{L}\bigl\{3e^{-3t}\,\mathcal{U}(t - 2)\bigr\}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- $\mathcal{L}^{-1}\left\{\dfrac{s^2 - 1}{s^2 + 1}\right\} = \mathcal{L}^{-1}\left\{1 - \dfrac{2}{s^2 + 1}\right\} = \delta(t) - 2\operatorname{sen} t$ (ver [Ejercicio 3.2](#ej-u3-02)).
- $\mathcal{L}\bigl\{3e^{-3t}\,\mathcal{U}(t - 2)\bigr\} = 3e^{-2s}\mathcal{L}\{e^{-3(t+2)}\} = \dfrac{3e^{-2(s + 3)}}{s + 3}$ (ver [Ejercicio 3.3](#ej-u3-03)).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 22/02/2022, Ej. 3)

### Final 22/02/2022 — Ej. 4 {#final-2022-02-ej4}

**Temas evaluados:** [Simetría oculta](#form-u4-simetrias-medio-intervalo) · [Convergencia de Dirichlet](#form-u4-dirichlet) · [Fenómeno de Gibbs](#tema-u4-convergencia-gibbs-sumas)
**Enunciado:** Para la onda cuadrada periódica $u_g(t) = 10\text{ V}$ en $(0, T/2)$ y $0\text{ V}$ en $(T/2, T)$: (a) proponga una transformación para obtener simetría; (b) halle su serie de Fourier; (c) grafique la extensión periódica e indique convergencia; (d) explique el fenómeno de Gibbs.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Corrimiento vertical:** restar el valor medio $c = \dfrac{10 + 0}{2} = 5\text{ V}$ definiendo:
  $$g(t) = u_g(t) - 5 = \begin{cases} +5 & \text{si } 0 < t < T/2,\\ -5 & \text{si } -T/2 < t < 0. \end{cases}$$
  La señal $g(t)$ es **impar**, por lo que $a_{0,g} = a_{n,g} = 0$ (ver [Fórmula de simetrías](#form-u4-simetrias-medio-intervalo) y [Figura 4.4](#fig-u4-04)).

- **Inciso (b) — Serie de Fourier ($L = T/2,\ \omega_n = \frac{2n\pi}{T}$):**
  $$b_n = \frac{2}{T/2}\int_0^{T/2} 5\operatorname{sen}\!\left(\frac{2n\pi t}{T}\right)dt = \frac{20}{T}\left[-\frac{T}{2n\pi}\cos\!\left(\frac{2n\pi t}{T}\right)\right]_0^{T/2} = \frac{10\bigl(1 - (-1)^n\bigr)}{\pi n}.$$
  *(Verificado en SymPy: `bn = 10*(1 - (-1)^n)/(pi*n)`.)*
  Para $n = 2k$ (par), $b_{2k} = 0$; para $n = 2k - 1$ (impar), $b_{2k-1} = \dfrac{20}{\pi(2k-1)}$. Re-sumando $c = 5\text{ V}$:
  $$u_g(t) \sim 5 + \frac{20}{\pi}\sum_{k=1}^{\infty}\frac{1}{2k - 1}\operatorname{sen}\!\left(\frac{2(2k-1)\pi t}{T}\right)\text{ V}.$$

- **Inciso (c) — Convergencia (Dirichlet):** en los tramos continuos converge a $10\text{ V}$ o $0\text{ V}$; en cada discontinuidad $t = k\frac{T}{2}$ ($k \in \mathbb{Z}$) converge al promedio lateral **$\frac{0 + 10}{2} = 5\text{ V}$**.

- **Inciso (d) — Fenómeno de Gibbs:** cerca de cada salto de altura $\Delta = 10\text{ V}$, las sumas parciales presentan un sobrepico asintótico del $\approx 8{,}95\%$ del salto total ($\approx \mathbf{0{,}895\text{ V}}$, llegando a $\approx 10{,}90\text{ V}$ arriba y $-0{,}90\text{ V}$ abajo) que se acerca al salto pero no desaparece al crecer $N$ (ver [Figura 4.3](#fig-u4-03)).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 22/02/2022, Ej. 4)

### Final 22/02/2022 — Ej. 5 {#final-2022-02-ej5}

**Temas evaluados:** [Ecuación de onda](#form-u5-ecuacion-onda)
**Enunciado (Informática):** Escriba la ecuación de onda y determine una solución producto para $-\lambda^2 < 0$. *(Calor omitido.)*

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Idéntico a [Final 01/07/2023 — Ej. 6](#final-2023-07a-ej6): $u(x, t) = [c_1\cos(\lambda x) + c_2\operatorname{sen}(\lambda x)][c_3\cos(a\lambda t) + c_4\operatorname{sen}(a\lambda t)]$. Ver [Ejercicio 5.2](#ej-u5-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 22/02/2022, Ej. 5 — inciso Informática)

---

## Mesa — Final 29/06/2021

### Final 29/06/2021 — Ej. 1 {#final-2021-06-ej1}

**Temas evaluados:** [PVI de 1.° y 2.° orden](#tema-u1-pvi-existencia-unicidad) · [Teoría preliminar orden superior](#tema-u2-teoria-preliminar-wronskiano)
**Enunciado:** (a) Refiérase a PVI de primero y segundo orden. (b) Halle $y = f(x)$ cuya segunda derivada sea $y'' = 12x - 2$ y sea tangente a la recta $y = -x + 5$ en $x = 1$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a):** PVI de 1.° orden: $y' = f(x, y),\ y(x_0) = y_0$ ([Tema 1.2](#tema-u1-pvi-existencia-unicidad)). PVI de 2.° orden: $y'' = f(x, y, y'),\ y(x_0) = y_0,\ y'(x_0) = y_1$ (mismo punto $x_0$, [Tema 2.1](#tema-u2-teoria-preliminar-wronskiano)).
- **Inciso (b) — Extracción de CI de la recta tangente e integración:**
  En $x = 1$, la curva comparte ordenada y pendiente con $y = -x + 5$:
  $$y(1) = -1 + 5 = 4, \qquad y'(1) = -1.$$
  Integrando dos veces $y'' = 12x - 2$:
  $$y'(x) = 6x^2 - 2x + c_1 \implies y'(1) = 4 + c_1 = -1 \implies c_1 = -5.$$
  $$y(x) = 2x^3 - x^2 - 5x + c_2 \implies y(1) = -4 + c_2 = 4 \implies c_2 = 8.$$
  Solución única:
  $$y(x) = 2x^3 - x^2 - 5x + 8.$$
  *(Verificado en SymPy: `y'' = 12x - 2`, `y(1) = 4`, `y'(1) = -1`.)*

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 29/06/2021, Ej. 1)

### Final 29/06/2021 — Ej. 2 {#final-2021-06-ej2}

**Temas evaluados:** [Mezclas](#form-u1-mezclas) · [Circuito RC](#form-u1-circuito-rc)
**Enunciado:** (a) Tanque con $100\text{ gal}$ y $10\text{ lb}$ de sal; entran $6\text{ gal/min}$ con $\frac{1}{2}\text{ lb/gal}$ y salen $4\text{ gal/min}$. Halle la sal a los $30\text{ min}$. (b) Circuito $RC$ con $E = 100\text{ V}$, $R = 200\,\Omega$, $C = 10^{-4}\text{ F}$, $q(0) = 0$; halle $q(t)$ e $i(t)$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **Inciso (a) — Mezclas a volumen variable:** $V(t) = 100 + 2t$, EDO $A' + \frac{2}{50+t}A = 3$, resultado $A(t) = (50 + t) - \frac{100\,000}{(50 + t)^2} \implies A(30) = 80 - \frac{125}{8} = \frac{515}{8} = \mathbf{64{,}375\text{ lb}}$ (verificado en SymPy; ver desarrollo paso a paso en [Ejercicio 1.5](#ej-u1-05) y esquema en [Figura 1.5](#fig-u1-05)).
- **Inciso (b) — Circuito $RC$:** $q(t) = 0{,}01(1 - e^{-50t})\text{ C}$ e $i(t) = 0{,}5e^{-50t}\text{ A}$ (ver desarrollo paso a paso en [Ejercicio 1.6](#ej-u1-06) y [Figura 1.6](#fig-u1-06)).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 29/06/2021, Ej. 2)

### Final 29/06/2021 — Ej. 3 {#final-2021-06-ej3}

**Temas evaluados:** [Definición y linealidad Laplace](#tema-u3-definicion-existencia-basicas) · [Escalón unitario](#form-u3-escalon)
**Enunciado:** (a) Defina Transformada de Laplace y condición suficiente de existencia. (b) Demuestre linealidad. (c) Demuestre $\mathcal{L}\{\mathcal{U}(t - a)\}$.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

- **(a)** Ver [Definición](#form-u3-definicion-laplace) y [Condiciones suficientes](#form-u3-existencia).
- **(b) — Demostración obligatoria #11 (linealidad):** Aplicar linealidad de la integral impropia convergente sobre $\alpha f(t) + \beta g(t)$ ([Tema 3.1](#tema-u3-definicion-existencia-basicas)).
- **(c) — Demostración obligatoria #8:** Ver [Fórmula del escalón](#form-u3-escalon).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 29/06/2021, Ej. 3)

### Final 29/06/2021 — Ej. 4 {#final-2021-06-ej4}

**Temas evaluados:** [Coeficientes de Fourier](#tema-u4-ortogonalidad-coeficientes) · [Medio intervalo](#tema-u4-simetrias-medio-intervalo)
**Enunciado:** (a) Defina serie de Fourier y demuestre la fórmula de $b_n$. (b) Refiérase a desarrollos en mitad de intervalo.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver **Demostración obligatoria #12** en [Tema 4.1](#tema-u4-ortogonalidad-coeficientes) y extensiones par/impar con período $2L$ en [Fórmula de medio intervalo](#form-u4-simetrias-medio-intervalo) y [Figura 4.4](#fig-u4-04).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 29/06/2021, Ej. 4)

### Final 29/06/2021 — Ej. 5 {#final-2021-06-ej5}

**Temas evaluados:** [Ecuación de onda](#tema-u5-ecuacion-onda) · [Soluciones producto](#form-u5-ecuacion-onda)
**Enunciado (Informática):** Explique cómo se deduce la ecuación de onda y halle una solución producto para $-\lambda^2 < 0$. *(Calor omitido.)*

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver deducción física con las 7 hipótesis y guion mental en [Tema 5.2](#tema-u5-ecuacion-onda), y solución producto para $-\lambda^2 < 0$ en [Final 01/07/2023 — Ej. 6](#final-2023-07a-ej6) y [Ejercicio 5.2](#ej-u5-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Final 29/06/2021, Ej. 5 — inciso Informática)

---

## Mesa — Anexos: Fragmentos Adicionales

### Anexo A — Ej. 1 {#final-anexo-a-ej1}

**Temas evaluados:** [Coeficientes indeterminados](#tema-u2-no-homogeneas-coef-indeterminados) · [Movimiento forzado](#tema-u2-masa-resorte-forzado-lrc)
**Enunciado:** (a) Refiérase al método de coeficientes indeterminados. (b) Sistema masa-resorte: deduzca la ecuación del movimiento forzado y su solución.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver [Tema 2.3](#tema-u2-no-homogeneas-coef-indeterminados) (regla de superposición y duplicidad) y [Tema 2.5](#tema-u2-masa-resorte-forzado-lrc) / [Figura 2.6](#fig-u2-06) (solución $x = x_c + x_p$).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento A, Eje 1)

### Anexo A — Ej. 2 {#final-anexo-a-ej2}

**Temas evaluados:** [Homogéneas con coef. constantes](#tema-u2-homogeneas-coef-constantes) · [Raíces reales](#form-u2-homogenea-constantes)
**Enunciado:** Defina y demuestre la solución general de $y'' + ay' + by = 0$ cuando el polinomio característico tiene dos raíces reales.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Proponer $y = e^{rx} \implies (r^2 + ar + b)e^{rx} = 0$. Para raíces reales distintas $r_1 \neq r_2$, verificar $W(e^{r_1 x}, e^{r_2 x}) = (r_2 - r_1)e^{(r_1+r_2)x} \neq 0 \implies y = c_1 e^{r_1 x} + c_2 e^{r_2 x}$. Para raíz real doble $r_1 = r_2 = -a/2$, verificar que $x e^{r_1 x}$ es segunda solución L.I. $\implies y = (c_1 + c_2 x)e^{r_1 x}$. Ver [Tema 2.2](#tema-u2-homogeneas-coef-constantes) y [Figura 2.2](#fig-u2-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento A, Eje 2)

### Anexo A — Ej. 3 {#final-anexo-a-ej3}

**Temas evaluados:** [Transformada de derivadas](#form-u3-derivadas) · [PVI por Laplace](#tema-u3-inversa-derivadas-edo)
**Enunciado:** (a) Enuncie el teorema de la Transformada de Laplace de una derivada. (b) Explique cómo se emplea Laplace para resolver EDO lineales.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver [Final Nov 2023 — Ej. 4](#final-2023-11-ej4), [Fórmula de derivadas](#form-u3-derivadas) y [Figura 3.2](#fig-u3-02).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento A, Eje 3)

### Anexo A — Ej. 4 {#final-anexo-a-ej4}

**Temas evaluados:** [Segundo Teorema de Traslación](#form-u3-segundo-traslacion)
**Enunciado:** Enuncie y demuestre el Segundo Teorema de Traslación.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver **Demostración obligatoria #10 (ambas formas del 2.° teorema)** en [Fórmula de 2.° traslación](#form-u3-segundo-traslacion).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento A, Eje 4)

### Anexo B — Ej. 1 {#final-anexo-b-ej1}

**Temas evaluados:** [Mezclas y desborde](#form-u1-mezclas) · [Ejercicio de mezclas](#ej-u1-05)
**Enunciado:** *(Mezclas)* ¿Cuánta sal hay en el tanque cuando se desborda? Explique los pasos para responder esta pregunta.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Protocolo de 3 pasos: (1) plantear $V(t) = V_0 + (r_e - r_s)t$ con $r_e > r_s$; (2) igualar $V(t_{\text{desb}}) = V_{\max}$ para despejar el tiempo de desborde $t_{\text{desb}} = \frac{V_{\max} - V_0}{r_e - r_s}$; (3) evaluar la solución $A(t)$ de la EDO lineal de [Fórmula de mezclas](#form-u1-mezclas) en $t = t_{\text{desb}}$. Ver [Ejercicio 1.5](#ej-u1-05).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento B, Mezclas)

### Anexo B — Ej. 2 {#final-anexo-b-ej2}

**Temas evaluados:** [Movimiento forzado](#tema-u2-masa-resorte-forzado-lrc) · [Fórmula resonancia](#form-u2-forzado-resonancia)
**Enunciado:** Refiérase a la EDO del movimiento forzado con amortiguamiento, las partes de la solución y cuándo se produce movimiento forzado no amortiguado.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Consigna idéntica a [Final Dic 2024 — Ej. 3](#final-2024-12-ej3). Ver [Tema 2.5](#tema-u2-masa-resorte-forzado-lrc) y [Figura 2.6](#fig-u2-06).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento B, Ej. 3)

### Anexo B — Ej. 3 {#final-anexo-b-ej3}

**Temas evaluados:** [Escalón unitario](#tema-u3-traslacion-escalon-escala) · [Segundo Teorema de Traslación](#form-u3-segundo-traslacion)
**Enunciado:** Escriba la función $f$ dada por gráfica en términos de la función escalón de Heaviside y calcule su Transformada de Laplace.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Expresar cada tramo $[a, b)$ como $f_i(t)[\mathcal{U}(t - a) - \mathcal{U}(t - b)]$ y aplicar la segunda forma del [2.° Teorema de traslación](#form-u3-segundo-traslacion) ($\mathcal{L}\{g(t)\mathcal{U}(t - a)\} = e^{-as}\mathcal{L}\{g(t + a)\}$). Ver los 4 patrones gráficos en [Figura 3.3](#fig-u3-03).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento B, Ej. 4.a)

### Anexo B — Ej. 4 {#final-anexo-b-ej4}

**Temas evaluados:** [Derivadas de transformadas](#form-u3-derivada-s) · [Convolución](#form-u3-convolucion)
**Enunciado:** Determine aplicando propiedades $\mathcal{L}^{-1}\left\{\dfrac{s}{s^4 + 2s + 1}\right\}$ *(transcrito del OCR; corresponde a $s^4 + 2s^2 + 1 = (s^2 + 1)^2$)*.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

**⚠️ Aclaración de errata OCR:** `s^4 + 2s + 1` proviene de omitir el exponente `²` en el denominador de la fracción clásica **$\dfrac{s}{s^4 + 2s^2 + 1} = \dfrac{s}{(s^2 + 1)^2}$**.

- **Camino 1 — Derivada de una transformada ([Fórmula](#form-u3-derivada-s)):**
  Sabemos que $\mathcal{L}\{\operatorname{sen} t\} = \dfrac{1}{s^2 + 1}$. Derivando respecto de $s$:
  $$\mathcal{L}\{t\operatorname{sen} t\} = -\frac{d}{ds}\!\left(\frac{1}{s^2 + 1}\right) = -\frac{-2s}{(s^2 + 1)^2} = \frac{2s}{(s^2 + 1)^2}.$$
  Dividiendo por $2$:
  $$\mathcal{L}^{-1}\left\{\frac{s}{(s^2 + 1)^2}\right\} = \frac{1}{2}\,t\operatorname{sen} t.$$

- **Camino 2 — Convolución ([Fórmula](#form-u3-convolucion)):**
  $\dfrac{s}{(s^2 + 1)^2} = \dfrac{s}{s^2 + 1}\cdot\dfrac{1}{s^2 + 1} \implies (\cos * \operatorname{sen})(t) = \int_0^t \cos(t - \tau)\operatorname{sen}\tau\,d\tau = \frac{1}{2}t\operatorname{sen} t$.
  *(Verificado en SymPy: `inverse_laplace_transform(s/(s^2+1)^2, s, t) = t*sin(t)/2`.)*

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento B, Ej. 4.b)

### Anexo B — Ej. 5 {#final-anexo-b-ej5}

**Temas evaluados:** [Coeficientes de Fourier](#tema-u4-ortogonalidad-coeficientes) · [Clasificación EDP](#tema-u5-clasificacion-separacion-variables)
**Enunciado:** (a) Defina y demuestre la fórmula de $a_n$ en series de Fourier. (b) Ecuaciones diferenciales a derivadas parciales: concepto y ejemplo.

<details class="solucion">
<summary>Ver resolución paso a paso</summary>

Ver **Demostración obligatoria #12** en [Tema 4.1](#tema-u4-ortogonalidad-coeficientes) y definición + ejemplo (ecuación de onda) en [Tema 5.1](#tema-u5-clasificacion-separacion-variables) y [Fórmula EDP](#form-u5-clasificacion-edp).

</details>

> 📚 **Fuente:** `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` (Fragmento B, Ej. 5)
