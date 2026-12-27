# Temario Maestro — Cálculo Avanzado - AM4 (UCASAL — Ingeniería en Informática)

> Plan generado en **Fase 01 (`/01-ingesta`)** a partir de `00_fuentes/`, `01_plan/fuentes_manifest.json` y `00_REGLAS_MATERIA.md`.
> **Convención de Fourier verificada en fuentes:** tanto Dennis G. Zill & Michael R. Cullen (Sec. 10.2, p. libro 496 / PDF p. 530) como los apuntes de cátedra (`FourierSeries - 1.pdf`, p. 25) y el banco de finales (`01/12/2026`, Ej. 5) utilizan de forma uniforme $\frac{a_0}{2}$ con $a_0 = \frac{1}{L}\int_{-L}^{L} f(x)\,dx = \frac{2}{T}\int_{-T/2}^{T/2} f(t)\,dt$.
> **Offset de paginación en Zill Vol. 1:** $\text{página PDF} = \text{página libro} + 34$ (verificado en Cap. 1–4, 10 y 11).

---

## 1. Inventario de Fuentes Procesadas

### 1.1 Bibliografía (`00_fuentes/bibliografia/` — 22 archivos PDF, 1162 páginas totales, 331 páginas visuales)

| Archivo | Páginas | Pág. visuales (`00_fuentes_img/`) | Uso en el plan (Unidad / Rol) |
| --- | ---: | ---: | --- |
| `Cronograma Calculo.pdf` | 2 | 0 | Programa oficial y cronograma UCASAL (semanas 1–16) |
| `Ecuaciones diferenciales Vol. 1 Dennis G. Zill Michael R. Cullen.pdf` | 724 | 104 | Libro base (3.ª ed., McGraw-Hill): Cap. 1–4, Sec. 10.1–10.3, Sec. 11.1–11.2 y 11.4 *(Cap. 5–9, Sec. 10.4–10.6, Sec. 11.3 y Cap. 12–14 excluidos)* |
| `Ecuaciones diferenciales1 .pdf` | 20 | 9 | **U1:** Definiciones, clasificación, soluciones, curva integral, EDO de una familia |
| `Ecuaciones diferenciales2 .pdf` | 17 | 13 | **U1:** PVI/PVF, variables separables, lineal (factor integrante), Bernoulli, Existencia y Unicidad |
| `Ecuaciones diferenciales3 .pdf` | 17 | 5 | **U1:** Reducibles a separables $y'=f(ax+by)$ y ejercicios resueltos de lineal/Bernoulli |
| `Aplicaciones 1 (3).pdf` | 9 | 1 | **U1:** Ley de enfriamiento de Newton (pp. 1–2) y Mezclas (pp. 7–9) |
| `Aplicaciones 2.pdf` | 12 | 6 | **U1:** Mezclas ejemplo (pp. 1–3) y Circuitos en serie $RC$/$RL$ (pp. 11–12). *(pp. 4–10 Desagote/Torricelli: **EXCLUIDO** para Informática)* |
| `TP1-CA.pdf` | 5 | 3 | **U1:** Práctica de clasificación, E&U, primitiva a EDO, separables, lineales y Bernoulli |
| `TP2-CA-22.pdf` | 4 | 0 | **U1 (Informática):** Práctica de modelos (Newton, circuitos, mezclas V cte. y V variable) |
| `1 Ec.difsuperior (2).pdf` | 21 | 3 | **U2:** Teoría preliminar EDO orden $n$, operadores, superposición, Wronskiano, conjunto fundamental |
| `2 Ecuacdifsup1 (1).pdf` | 23 | 15 | **U2:** Homogéneas coeficientes constantes (raíces reales distintas, repetidas, complejas/Euler, orden $n$) |
| `3 Ecuacdifsup2 (3).pdf` | 30 | 25 | **U2:** Coeficientes indeterminados y duplicidad (pp. 1–17); masa-resorte y circuitos $LRC$ (pp. 18–30) |
| `TP3-CA-22.pdf` | 6 | 4 | **U2 (Informática):** Práctica de orden superior, Wronskiano, coef. indeterminados y masa-resorte |
| `A Transformada de Laplace-1.pdf` | 36 | 32 | **U3:** Definición, básicas, linealidad, orden exponencial/existencia, inversa, derivadas, PVI |
| `B Transformada de Laplace-2 (2) (1).pdf` | 80 | 28 | **U3:** 1.° y 2.° Teorema traslación, $\mathcal{U}(t-a)$, derivadas en $s$, convolución, integrales/Volterra, periódicas, $\delta(t-t_0)$, sistemas y redes |
| `Transformada Z-1.pdf` | 6 | 4 | **U3 (acotado):** Definición bilateral $\mathcal{Z}\{x[n]\}$, ROC y ejemplo $a^n u[n]$ |
| `cap05.pdf` | 58 | 6 | **U3 (apoyo puntual acotado):** Capítulo de Transformada $z$ (Sec. 5.1–5.2, pp. 1–16). *(Nota: NO es el Cap. 5 de Zill de series de potencias)* |
| `TP4-CA-22.pdf` | 4 | 1 | **U3 (Informática):** Práctica de Laplace, masa-resorte, $LRC$, sistemas acoplados, Dirac y Transformada $z$ |
| `TP4-AM4-22.pdf` | 4 | 1 | **U3 (referencia auxiliar):** Versión Civil/Industrial/Telecom de TP4 (prácticamente idéntica a `TP4-CA-22.pdf`; priorizar `TP4-CA-22.pdf`) |
| `FourierSeries - 1.pdf` | 39 | 33 | **U4:** Funciones periódicas, producto interno, ortogonalidad, deducción de $a_0, a_n, b_n$, onda cuadrada |
| `FourierSeries-2.pdf` | 43 | 36 | **U4:** Armónicos, simetrías y simetría oculta, Gibbs, convergencia/Dirichlet, medio intervalo, fuerza impulsora periódica |
| `TP5 AM IV 2022.pdf` | 2 | 2 | **U4 y U5:** Series de Fourier, medio intervalo, fuerza impulsora (Ej. 1–4); clasificación EDP, separación de variables y ecuación de onda (Ej. 5–7, 10–11). *(Ej. 8–9 calor y Ej. 12 integral de Fourier: **EXCLUIDOS**)* |

### 1.2 Exámenes Finales (`00_fuentes/examenes/` — 1 archivo, `has_exams: true`)

| Archivo | Contenido | Estado para Fase 03 |
| --- | --- | --- |
| `banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md` | **15 exámenes finales completos** (Junio 2021 – 01/12/2026) + **2 fragmentos adicionales** (Anexos A y B) | **Detectado (`has_exams = true`) — Ejecutar `/03-examenes`** (resolviendo todas las consignas aplicables a Informática y señalando las erratas históricas documentadas) |

> **Verificación de exámenes dentro de `bibliografia/`:** No se hallaron enunciados de finales ni parciales dentro de `00_fuentes/bibliografia/` (solo fechas de parciales en `Cronograma Calculo.pdf` y referencias a "fracciones parciales" / "sumas parciales").

---

## 2. Exclusiones Obligatorias (Filtro Ingeniería en Informática)

Conforme a `00_REGLAS_MATERIA.md`, los siguientes temas **NO se desarrollarán** en las unidades ni se mezclarán en ejercicios:
- **Desagote de tanques / Ley de Torricelli** (`Aplicaciones 2.pdf` pp. 4–10; incisos exclusivos de Civil/Industrial/Telecom en finales Nov 2024, Feb 2024, Nov 2023).
- **Ecuación de transmisión de calor** (Zill Sec. 11.3; `TP5 AM IV 2022.pdf` Ej. 8–9; incisos exclusivos de Industrial en finales).
- **Capítulos de Zill fuera de alcance UCASAL:** Cap. 5 (series de potencias, Bessel, Legendre), Cap. 6 (métodos numéricos de EDO), Cap. 7–9 (matrices, determinantes, sistemas lineales/no lineales matriciales), Sec. 10.4–10.6 (series complejas de Fourier, Sturm-Liouville, Fourier-Bessel/Legendre), Sec. 11.5–11.8 (Laplace/PVF no homogéneos/Fourier 2D salvo mención en clasificación) y Cap. 12–14 (coordenadas no rectangulares, transformada de Fourier continua / FFT, métodos numéricos de EDP).

---

## 3. Plan de Unidades y Temas (`02_fases/`)

### Unidad 1 — EDO de Primer Orden y Aplicaciones *(Prioridad Media-Alta — 80% de finales)*
- **Archivo objetivo:** `02_fases/01_unidad1_edo_primer_orden.md`

| ID de Tema | Título del Tema | Fuentes exactas (PDF / Libro) | Cobertura | Demostraciones, Trampas y Gráficos Clave |
| --- | --- | --- | :---: | --- |
| `#tema-u1-definiciones-y-primitiva` | 1.1 Definiciones, clasificación, tipos de soluciones y EDO de una familia de curvas | `Ecuaciones diferenciales1 .pdf` (pp. 1–20); `Zill` Sec. 1.1 (PDF pp. 39–47 / libro pp. 5–13); `TP1-CA.pdf` (pp. 1–2) | ✅ Completo | Orden, grado, linealidad; solución general, particular y singular; primitiva $\to$ EDO. |
| `#tema-u1-pvi-existencia-unicidad` | 1.2 Problema de Valor Inicial (PVI) y Teorema de Existencia y Unicidad | `Ecuaciones diferenciales2 .pdf` (pp. 2–3, 13–17); `Zill` Sec. 1.2 (PDF pp. 48–54 / libro pp. 14–20); `TP1-CA.pdf` (p. 2) | ✅ Completo | **Trampa:** condición suficiente vs. necesaria ($y'=3y^{2/3}, y(0)=0$). **SVG:** región $y>x$ de $\sqrt{y-x}$. |
| `#tema-u1-metodos-resolucion` | 1.3 Variables separables, EDO lineal (factor integrante) y ecuación de Bernoulli | `Ecuaciones diferenciales2 .pdf` (pp. 4–12); `Ecuaciones diferenciales3 .pdf` (pp. 1–17); `Zill` Sec. 2.2–2.3, 2.5 (PDF pp. 79–93, 101–104 / libro pp. 45–59, 67–70); `TP1-CA.pdf` (pp. 2–3) | ✅ Completo | **Demostraciones obligatorias (guion mental):** factor integrante $\mu(x)=e^{\int a(x)dx}$ y Bernoulli para **todo $n$** ($n=0, n=1, n\neq 0,1$). **Nota errata:** Nov 2023 ($b(y)\to b(x)$). |
| `#tema-u1-modelos-informatica` | 1.4 Modelos de Informática: Mezclas, Enfriamiento de Newton y Circuito $RC$ | `Aplicaciones 1 (3).pdf` (pp. 1–2, 7–9); `Aplicaciones 2.pdf` (pp. 1–3, 11–12); `Zill` Sec. 1.3 y 2.7 (PDF pp. 55–66, 109–118 / libro pp. 21–32, 75–84); `TP2-CA-22.pdf` (pp. 2–4) | ✅ Completo | Mezclas ($V$ cte. y $V(t)$ variable + desborde), Newton analítico y gráfico, Circuito $RC$. **SVGs:** curva Newton ($T_0,T_m,k$), tanque de mezclas ($r_e,c_e,r_s,V(t)$), circuito $RC$. |

---

### Unidad 2 — EDO Lineales de Orden Superior y Modelos *(Prioridad Alta — 93% de finales)*
- **Archivo objetivo:** `02_fases/02_unidad2_edo_orden_superior.md`

| ID de Tema | Título del Tema | Fuentes exactas (PDF / Libro) | Cobertura | Demostraciones, Trampas y Gráficos Clave |
| --- | --- | --- | :---: | --- |
| `#tema-u2-teoria-preliminar-wronskiano` | 2.1 Teoría preliminar, Principio de Superposición, Wronskiano y Conjunto Fundamental | `1 Ec.difsuperior (2).pdf` (pp. 1–21); `Zill` Sec. 3.1.1–3.1.2 (PDF pp. 139–145 / libro pp. 105–111); `TP3-CA-22.pdf` (pp. 1–2) | ✅ Completo | **Demostraciones obligatorias (#1 y #2):** Superposición homogénea explicitada hasta $n=4$; propiedad fundamental del Wronskiano para $n=2$. |
| `#tema-u2-homogeneas-coef-constantes` | 2.2 EDO lineales homogéneas con coeficientes constantes | `2 Ecuacdifsup1 (1).pdf` (pp. 1–23); `Zill` Sec. 3.3 (PDF pp. 153–159 / libro pp. 119–125); `TP3-CA-22.pdf` (pp. 2–3) | ✅ Completo | **Demostración obligatoria (#3):** solución general real ante raíces complejas conjugadas (vía Euler) + raíces reales distintas/repetidas y orden $n$. |
| `#tema-u2-no-homogeneas-coef-indeterminados` | 2.3 EDO no homogéneas y Método de Coeficientes Indeterminados | `3 Ecuacdifsup2 (3).pdf` (pp. 1–17); `Zill` Sec. 3.1.3 y 3.4 (PDF pp. 146–149, 160–168 / libro pp. 112–115, 126–134); `TP3-CA-22.pdf` (pp. 3–4) | ✅ Completo | **Demostraciones obligatorias (#4 y #5):** estructura $y=y_c+y_p$; duplicidad en $ay''+by'+cy=e^{kx}$ ($y_p=Axe^{kx}$, $A=\frac{1}{2ak+b}$). **Nota errata:** 01/07/2023 ($2ak-b \to 2ak+b$). |
| `#tema-u2-masa-resorte-libre` | 2.4 Sistema masa-resorte: movimiento libre no amortiguado y libre amortiguado | `3 Ecuacdifsup2 (3).pdf` (pp. 18–27); `Zill` Sec. 3.8.1–3.8.2 (PDF pp. 184–190 / libro pp. 150–156); `TP3-CA-22.pdf` (pp. 4–6) | ✅ Completo | **Trampa:** unidades sistema inglés ($m=W/g$, $g=32\text{ pies/s}^2$, pulgadas $\to$ pies, $x>0$ hacia abajo). **SVGs:** esquema masa-resorte (natural/equilibrio/dinámica) y comparación sub/crítico/sobreamortiguado con envolvente $\pm Ae^{-\lambda t}$. |
| `#tema-u2-masa-resorte-forzado-lrc` | 2.5 Movimiento forzado, resonancia pura y Circuito $LRC$ en serie | `3 Ecuacdifsup2 (3).pdf` (pp. 28–30); `Zill` Sec. 3.8.3–3.8.4 (PDF pp. 190–199 / libro pp. 156–165) | ✅ Completo | Parte transitoria vs. estacionaria; resonancia pura ($\omega \neq \omega_0$ vs. $\omega = \omega_0$); analogía electromecánica y sobreamortiguamiento $LRC$. **SVGs:** resonancia pura con envolvente lineal $\pm Ct$ y circuito $LRC$. |

---

### Unidad 3 — Transformada de Laplace e Introducción a Transformada $z$ *(MÁXIMA PRIORIDAD — 100% de finales)*
- **Archivo objetivo:** `02_fases/03_unidad3_transformada_laplace.md`
- **Restricción crítica:** sin tabla de Laplace en el examen $\implies$ incluir **"Tabla mínima de memoria"** y énfasis en deducción vía propiedades.

| ID de Tema | Título del Tema | Fuentes exactas (PDF / Libro) | Cobertura | Demostraciones, Trampas y Gráficos Clave |
| --- | --- | --- | :---: | --- |
| `#tema-u3-definicion-existencia-basicas` | 3.1 Definición, linealidad, condiciones de existencia y Tabla Mínima de Memoria | `A Transformada de Laplace-1.pdf` (pp. 1–21); `Zill` Sec. 4.1 (PDF pp. 228–232 / libro pp. 194–198); `TP4-CA-22.pdf` (pp. 1–2) | ✅ Completo | **Demostración obligatoria (#11 parte):** linealidad. **Trampa V/F:** continuidad por tramos/orden exponencial es condición *suficiente*, no *necesaria*. Tabla mínima de memoria deducida. |
| `#tema-u3-inversa-derivadas-edo` | 3.2 Transformada inversa, transformada de derivadas y resolución de EDO lineales | `A Transformada de Laplace-1.pdf` (pp. 22–36); `Zill` Sec. 4.2 (PDF pp. 233–240 / libro pp. 199–206); `TP4-CA-22.pdf` (pp. 2–3) | ✅ Completo | **Trampa:** fracciones impropias ($\frac{s^2-1}{s^2+1} \implies$ división polinómica + $\mathcal{L}^{-1}\{1\}=\delta(t)$). Algoritmo completo de PVI por Laplace. |
| `#tema-u3-traslacion-escalon-escala` | 3.3 Teoremas de traslación, función escalón unitario y cambio de escala | `B Transformada de Laplace-2 (2) (1).pdf` (pp. 1–37); `Zill` Sec. 4.3 (PDF pp. 241–251 / libro pp. 207–217); `TP4-CA-22.pdf` (p. 3) | ✅ Completo | **Demostraciones obligatorias (#8, #10, #11):** $\mathcal{L}\{\mathcal{U}(t-a)\}$, 1.° y 2.° Teorema de traslación (ambas formas), cambio de escala temporal $\mathcal{L}\{g(at)\}$ y frecuencial $\mathcal{L}^{-1}\{F(ks)\}$. **SVG:** los 4 gráficos clásicos con $\mathcal{U}(t-a)$. |
| `#tema-u3-derivadas-convolucion-integral` | 3.4 Derivadas de transformadas, convolución, transformada de una integral y Volterra | `B Transformada de Laplace-2 (2) (1).pdf` (pp. 38–59); `Zill` Sec. 4.4.1–4.4.2 (PDF pp. 252–257 / libro pp. 218–223) | ✅ Completo | **Demostración obligatoria (#9):** $\mathcal{L}\{\int_0^t f(\tau)d\tau\}=F(s)/s$. **Trampa V/F:** falsa distributividad de $\mathcal{L}^{-1}\{F(s)G(s)\}$. **Doble camino:** $\frac{1}{s(s^2+1)}$, $\frac{2k^3}{(s^2+k^2)^2}$, $\frac{s^2}{(s^2+1)^2}$. Ecuaciones integro-diferenciales. |
| `#tema-u3-periodicas-dirac` | 3.5 Transformada de funciones periódicas e Impulso Unitario (Delta de Dirac) | `B Transformada de Laplace-2 (2) (1).pdf` (pp. 60–72); `Zill` Sec. 4.4.3 y 4.5 (PDF pp. 257–264 / libro pp. 223–230); `TP4-CA-22.pdf` (p. 4) | ✅ Completo | **Demostraciones obligatorias (#6 y #7):** función periódica (serie geométrica) y Delta de Dirac $\delta(t-t_0)$ como límite de pulso rectangular (L'Hôpital). **SVGs:** señal periódica y pulso rectangular $\to \delta(t-t_0)$. |
| `#tema-u3-sistemas-edo-redes` | 3.6 Sistemas de EDO por Laplace: redes eléctricas de dos mallas y resortes acoplados | `B Transformada de Laplace-2 (2) (1).pdf` (pp. 73–80); `Zill` Sec. 4.6 (PDF pp. 265–269 / libro pp. 231–235); `TP4-CA-22.pdf` (p. 3) | ✅ Completo | Planteo por Kirchhoff (redes de 2 mallas $RL$ y $RLC$) y resortes acoplados; resolución en dominio $s$. **SVG:** esquema de red eléctrica de 2 mallas (`schemdraw`). |
| `#tema-u3-transformada-z` | 3.7 Introducción acotada a la Transformada $z$ y Región de Convergencia (ROC) | `Transformada Z-1.pdf` (pp. 1–6); `cap05.pdf` Sec. 5.1–5.2 (pp. 1–16); `TP4-CA-22.pdf` (p. 4) | ✅ Completo | Cobertura acotada: definición $\mathcal{Z}\{x[n]\}=\sum x[n]z^{-n}$, ROC en el plano $z$ y ejemplo elemental ($a^n u[n]$ y $u[n]$). |

---

### Unidad 4 — Series de Fourier y Aplicaciones *(PRIORIDAD MUY ALTA / EN ALZA — 93% de finales, hasta 50% en dic/2026)*
- **Archivo objetivo:** `02_fases/04_unidad4_series_fourier.md`

| ID de Tema | Título del Tema | Fuentes exactas (PDF / Libro) | Cobertura | Demostraciones, Trampas y Gráficos Clave |
| --- | --- | --- | :---: | --- |
| `#tema-u4-ortogonalidad-coeficientes` | 4.1 Funciones periódicas, ortogonalidad y deducción de los coeficientes de Fourier | `FourierSeries - 1.pdf` (pp. 1–39); `Zill` Sec. 10.1–10.2 (PDF pp. 525–532 / libro pp. 491–498); `TP5 AM IV 2022.pdf` (p. 1) | ✅ Completo | **Demostración obligatoria (#12):** fórmulas de $a_0, a_n, b_n$ mediante ortogonalidad trigonométrica (convención $\frac{a_0}{2}$ uniforme). |
| `#tema-u4-convergencia-gibbs-sumas` | 4.2 Convergencia (Dirichlet), extensión periódica, fenómeno de Gibbs y suma de series numéricas | `FourierSeries-2.pdf` (pp. 18–30); `Zill` Sec. 10.2 (PDF pp. 532–534 / libro pp. 498–500); Banco de finales | ✅ Completo | **Trampa:** puntos remotos ($150\pi, -5\pi/4, -200, 3{,}14$) por reducción periódica + promedio lateral. Evaluación en un punto para sumar series numéricas. **SVGs:** extensión periódica con círculos abiertos/llenos y fenómeno de Gibbs ($N=3, 11, 51$). |
| `#tema-u4-simetrias-medio-intervalo` | 4.3 Simetrías, transformación de señales y desarrollos de medio intervalo | `FourierSeries-2.pdf` (pp. 5–17, 31–36); `Zill` Sec. 10.3 (PDF pp. 535–539 / libro pp. 501–505); `TP5 AM IV 2022.pdf` (p. 1) | ✅ Completo | **Trampa:** ondas desplazadas ($[0,2]$ o $[0,10\text{ V}]$) vía $g(t)=f(t)-c$ para forzar simetría impar; extensiones par (cosenos) e impar (senos) en $(0,L)$. **SVGs:** expansión par vs. impar en medio intervalo y transformación vertical de onda cuadrada. |
| `#tema-u4-fuerza-impulsora-periodica` | 4.4 Aplicación a EDO con fuerza impulsora periódica | `FourierSeries-2.pdf` (pp. 37–43); `Zill` Sec. 10.3 (PDF pp. 539–541 / libro pp. 505–507); `TP5 AM IV 2022.pdf` (p. 1) | ✅ Completo | **Demostración obligatoria (#13):** método completo para $mx''+kx=F(t)$ (expansión de $F$, propuesta $x_p$, derivación término a término, igualación armónica, chequeo de no resonancia). |

---

### Unidad 5 — Ecuaciones en Derivadas Parciales (EDP) *(Prioridad Baja / Defensivo — ausente en 2025–2026)*
- **Archivo objetivo:** `02_fases/05_unidad5_edp.md`

| ID de Tema | Título del Tema | Fuentes exactas (PDF / Libro) | Cobertura | Demostraciones, Trampas y Gráficos Clave |
| --- | --- | --- | :---: | --- |
| `#tema-u5-clasificacion-separacion-variables` | 5.1 Definición, clasificación de EDP de 2.° orden y separación de variables | `Zill` Sec. 11.1 (PDF pp. 562–565 / libro pp. 528–531); `TP5 AM IV 2022.pdf` (pp. 1–2) | ✅ Completo | Concepto, orden, linealidad; discriminante $B^2-4AC$ (hiperbólica, parabólica, elíptica); principio de superposición y ansatz producto $u=X(x)T(t)$. |
| `#tema-u5-ecuacion-onda` | 5.2 Ecuación de onda unidimensional y soluciones producto ($-\lambda^2<0$ y $\lambda^2>0$) | `Zill` Sec. 11.2 y 11.4 (PDF pp. 566–570, 574–578 / libro pp. 532–536, 540–544); `TP5 AM IV 2022.pdf` (p. 2); Banco de finales | ✅ Completo | Planteo físico de $a^2 u_{xx}=u_{tt}$ y obtención completa de $u(x,t)=X(x)T(t)$ para $-\lambda^2<0$ y $\lambda^2>0$. *(Excluye ecuación del calor).* |

---

## 4. Orden Sugerido de Redacción en `/02-fase`

Respetando la secuencia curricular (para que los enlaces de requisitos previos fluyan de U1 $\to$ U5 sin enlaces rotos al validar parcialmente cada fase), redactar en orden **Unidad 1 $\to$ Unidad 2 $\to$ Unidad 3 $\to$ Unidad 4 $\to$ Unidad 5**, dedicando la máxima profundidad, volumen de ejercicios de finales y detalle demostrativo a **Unidad 3 (Laplace)** y **Unidad 4 (Fourier)**, seguidas de **Unidad 2**, **Unidad 1** y cierre conciso en **Unidad 5**.

---

## 5. Estado del Apartado de Exámenes Finales (Fase 03)

- **Estado:** **Detectado 1 archivo maestro (`banco_de_ex_menes_finales_an_lisis_matem_tico_iv.md`) con 15 exámenes finales (2021–2026) + 2 fragmentos adicionales.**
- **Acción en `/03-examenes`:** Redactar `03_examenes_resueltos/90_finales_resueltos.md` resolviendo todos los ejercicios correspondientes a **Ingeniería en Informática** (verificados en Python, enlazando a `#tema-`, `#form-` y `#fig-` sin duplicar teoría, omitiendo únicamente incisos exclusivos de Torricelli/Calor de otras carreras, y documentando explícitamente las erratas impresas de 01/07/2023 y Nov 2023).
