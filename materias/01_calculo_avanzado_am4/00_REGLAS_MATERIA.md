# Reglas Específicas de la Materia — Análisis Matemático IV / Cálculo Avanzado (UCASAL)

> Este archivo sobrescribe o complementa a `AGENTS.md` (raíz del monorepo) para esta materia en particular. Ante cualquier conflicto con `AGENTS.md`, **prevalece este archivo**.

## Metadatos de la Materia
- **Nombre de la materia:** Cálculo Avanzado - AM4
- **Objetivo principal:** Examen final teórico-demostrativo y analítico (2 horas, 5 consignas principales, sin tabla de Transformada de Laplace) — Facultad de Ingeniería, UCASAL (Ingeniería en Informática).

---

## 1. Perfil del Examen y Alcance Exacto
- **Institución / Carrera:** Universidad Católica de Salta (UCASAL) — Facultad de Ingeniería — **Ingeniería en Informática**.
- **Condiciones reales del final:**
  - Duración habitual: **2 horas** (5 consignas principales, usualmente divididas en incisos *a* y *b*).
  - Enfoque de evaluación: **altamente teórico-demostrativo y conceptual**, combinado con modelado físico y resolución analítica. No es un examen mecánico: exige enunciar hipótesis, demostrar teoremas, clasificar ecuaciones y justificar cada propiedad aplicada.
  - **Restricción crítica de material:** solo se permite **tabla de integrales como máximo**. **NO se permite tabla de Transformada de Laplace.** Todo el resumen de Unidad 3 debe redactarse asumiendo memoria de transformadas básicas + deducción por propiedades.
- **Bibliografía y notación base:** Dennis G. Zill y Michael R. Cullen, *Matemáticas Avanzadas para Ingeniería, Vol. 1: Ecuaciones Diferenciales* (3.ª ed., McGraw-Hill), TPs oficiales de la cátedra y banco de 15 finales (2021–2026).

### Filtro obligatorio por carrera (Informática)
- **INCLUIR (prioritarios para Informática):**
  - Unidad 1: **Mezclas** (tanques con salmuera a volumen constante y variable), Enfriamiento de Newton (analítico y lectura de parámetros desde gráfica) y Circuito $RC$ en serie.
  - Unidad 2: Sistema **masa-resorte** (libre no amortiguado, libre amortiguado, forzado con y sin amortiguamiento, resonancia pura) y **Circuito $LRC$ en serie** (analogía mecánica y sobreamortiguamiento).
  - Unidad 5 (solo defensivo): **Ecuación de onda** por separación de variables.
- **EXCLUIR (no desarrollar ni mezclar en el resumen):**
  - Desagote de tanques / Ley de Torricelli (exclusivo Civil, Industrial y Telecomunicaciones).
  - Ecuación de transmisión de calor (exclusivo Industrial).
  - Capítulos y secciones de Zill **no evaluados en finales UCASAL**: Cap. 5 (series de potencias, Bessel, Legendre), Cap. 7–9 (álgebra matricial, determinantes, sistemas autónomos no lineales), Sec. 10.4–10.6 (series complejas de Fourier, Sturm-Liouville, Fourier-Bessel/Legendre) y Cap. 12–14 (coordenadas no rectangulares y métodos numéricos de EDP).

---

## 2. Jerarquía de Prioridad y Profundidad por Unidad
Ajustar el nivel de detalle y cantidad de ejemplos según el peso histórico y la tendencia reciente (2025–2026):

1. **Unidad 3 — Transformada de Laplace (MÁXIMA PRIORIDAD — 100% de finales, ~30–40% del puntaje):**
   - Desarrollo exhaustivo. Incluir una **"Tabla mínima de memoria"** ($1, t^n, e^{at}, \operatorname{sen}(kt), \cos(kt), \operatorname{senh}(kt), \cosh(kt), \mathcal{U}(t-a), \delta(t-t_0)$).
   - **Transformada $z$:** cobertura acotada (solo definición formal $\mathcal{Z}\{x[n]\}$, concepto de Región de Convergencia y 1 ejemplo elemental como el escalón discreto $u[n]$).
2. **Unidad 4 — Series de Fourier (PRIORIDAD MUY ALTA / EN ALZA — 93% de finales, hasta 50% en dic/2026):**
   - Desarrollo exhaustivo. Incluir convergencia (Dirichlet), fenómeno de Gibbs, extensiones de medio intervalo, transformación de señales para forzar simetría, **EDO con fuerza impulsora periódica** ($mx'' + kx = F(t)$) y **evaluación en un punto para sumar series numéricas** (formato múltiple choice reciente).
3. **Unidad 2 — EDO Lineales de Orden Superior y Modelos (PRIORIDAD ALTA — 93% de finales, ~20–30%):**
   - Fuerte foco en demostraciones estructurales, coeficientes indeterminados con duplicidad, masa-resorte forzado (parte transitoria vs. estacionaria) y resonancia pura ($\omega \neq \omega_0$ vs. $\omega = \omega_0$).
4. **Unidad 1 — EDO de 1.° Orden y Aplicaciones (PRIORIDAD MEDIA-ALTA — 80% de finales, ~15–20%):**
   - Foco en definiciones formales, primitiva a EDO, Teorema de Existencia y Unicidad, factor integrante, Bernoulli para **todos** los valores de $n$ ($n=0$, $n=1$, $n \neq 0,1$) y los 3 modelos de Informática.
5. **Unidad 5 — EDP (PRIORIDAD BAJA / DEFENSIVO — ausente en 2025–2026):**
   - Sección breve y concisa: definición/clasificación de EDP, planteo de la **ecuación de onda** $a^2 \frac{\partial^2 u}{\partial x^2} = \frac{\partial^2 u}{\partial t^2}$ y obtención de la solución producto $u(x,t)=X(x)T(t)$ para $-\lambda^2 < 0$ y $\lambda^2 > 0$.

---

## 3. Catálogo de Demostraciones Obligatorias ("Hoja en Blanco")
Cada demostración de esta lista **debe** aparecer completa, sin pasos salteados, con hipótesis explícitas y acompañada de un **"Guion mental" de 3 a 5 pasos** para poder reconstruirla de memoria en el final:

- **Unidad 1:** Deducción del factor integrante $\mu(x) = e^{\int a(x)\,dx}$ y reducción de la ecuación de Bernoulli.
- **Unidad 2:**
  1. Principio de superposición para EDO lineales homogéneas (explicitado hasta **$n = 4$**).
  2. Propiedad fundamental del Wronskiano para $n = 2$ (relación con independencia lineal).
  3. Obtención de la solución general **real** de $y'' + ay' + by = 0$ ante **raíces complejas conjugadas** (vía fórmula de Euler) y caso de raíces reales.
  4. Duplicidad en coeficientes indeterminados: demostrar que para $ay'' + by' + cy = e^{kx}$, si $k$ es raíz simple de la ecuación auxiliar, entonces $y_p = Axe^{kx}$ con $A = \frac{1}{2ak+b}$.
  5. Estructura $y = y_c + y_p$ para EDO lineales no homogéneas.
- **Unidad 3 (Laplace):**
  6. Transformada de una **función periódica** de período $T$ (descomposición de integral + serie geométrica).
  7. Transformada del **impulso unitario / Delta de Dirac** $\delta(t - t_0)$ (como límite del pulso rectangular).
  8. Transformada de la función **escalón unitario** $\mathcal{U}(t - a)$.
  9. Transformada de una **integral** $\mathcal{L}\{\int_0^t f(\tau)\,d\tau\} = \frac{F(s)}{s}$.
  10. **Primer y Segundo Teorema de Traslación** (incluir ambas formas del 2.° teorema: $f(t-a)\mathcal{U}(t-a)$ y $g(t)\mathcal{U}(t-a)$).
  11. **Cambio de escala** en tiempo ($\mathcal{L}\{g(at)\}$) y en frecuencia ($\mathcal{L}^{-1}\{F(ks)\}$) + propiedad de linealidad.
- **Unidad 4 (Fourier):**
  12. Fórmulas de los coeficientes **$a_n$ y $b_n$** usando relaciones de ortogonalidad del sistema trigonométrico.
  13. Método de **fuerza impulsora periódica** en $mx'' + kx = F(t)$ (expansión de $F(t)$, propuesta de $x_p(t)$, derivación término a término e igualación armónico por armónico).

---

## 4. Trampas de Examen y Errores Frecuentes a Destacar Explícitamente
Incluir advertencias visuales ("Trampa de examen") en cada unidad cubriendo estos casos reales del banco UCASAL:

- **Condiciones suficientes vs. necesarias:**
  - En Existencia y Unicidad (U1): que no se cumpla la continuidad de $\frac{\partial f}{\partial y}$ no implica que no exista solución, solo que no se garantiza unicidad (ej. $y' = 3y^{2/3}, y(0)=0$).
  - En Laplace (U3 — V/F clásico): que $f(t)$ no sea continua por tramos **no implica** que $\mathcal{L}\{f(t)\}$ no exista; la condición es *suficiente*, no *necesaria*.
- **Falsa distributividad en Laplace (V/F clásico):** $\mathcal{L}^{-1}\{F(s)G(s)\} \neq \mathcal{L}^{-1}\{F(s)\}\cdot\mathcal{L}^{-1}\{G(s)\}$; corresponde al **Teorema de Convolución**.
- **Fracciones impropias en antitransformada:** en expresiones como $\mathcal{L}^{-1}\left\{\frac{s^2 - 1}{s^2 + 1}\right\}$, hacer división polinómica previa $\left(1 - \frac{2}{s^2+1}\right)$, recordando que $\mathcal{L}^{-1}\{1\} = \delta(t)$.
- **Resolución por doble camino en Laplace:** mostrar cómo resolver antitransformadas como $\frac{1}{s(s^2+1)}$ tanto por fracciones parciales como por transformada de una integral/convolución, y patrones con denominadores cuadráticos repetidos como $\frac{2k^3}{(s^2+k^2)^2}$ y $\frac{s^2}{(s^2+1)^2}$.
- **Gráficos con Heaviside (U3):** distinguir claramente entre recorte sin desplazamiento ($f(t)\mathcal{U}(t-a)$), recorte inicial ($f(t) - f(t)\mathcal{U}(t-a)$), desplazamiento + recorte ($f(t-b)\mathcal{U}(t-b)$) y ventana ($f(t)[\mathcal{U}(t-a) - \mathcal{U}(t-b)]$), junto con su transformada.
- **Unidades en masa-resorte (sistema inglés):** el peso $W$ en libras **no es la masa** ($m = W/g$ con $g = 32\text{ pies/s}^2$) y las elongaciones en pulgadas deben convertirse a pies (ej. $18\text{ pulgadas} = 1{,}5\text{ pies}$), respetando la convención de signos del eje vertical ($x > 0$ hacia abajo desde equilibrio).
- **Simetrías y puntos remotos en Fourier (U4):**
  - Ante ondas desplazadas (ej. onda cuadrada entre $0$ y $2$, o $0$ y $10\text{ V}$), restar el valor medio ($g(t) = f(t) - c$) para volverla impar, hallar solo $b_n$ y re-sumar $c$.
  - Para evaluar convergencia en puntos lejanos ($x = 150\pi$, $x = -5\pi/4$, $x = 3{,}14$), reducir primero por periodicidad al intervalo base y aplicar el promedio lateral $\frac{f(x_0^+) + f(x_0^-)}{2}$ si cae en un salto.
- **Erratas conocidas en consignas históricas (aclarar si se cita el ejercicio):**
  - En el final 01/07/2023 (duplicidad), el impreso dice $A = \frac{1}{2ak - b}$, pero algebraicamente corresponde $A = \frac{1}{2ak + b}$.
  - En el final Nov 2023 (1.a), el impreso dice $y' + a(x)y = b(y)$ por errata de $b(x)$ en la lineal de 1.° orden.

---

## 5. Estándar Pedagógico, de Notación y Gráficos
- **Cero saltos algebraicos:** prohibido usar frases como "operando se obtiene", "trivialmente" o "se deja como ejercicio". Mostrar cada cambio de variable, integración por partes y fracción parcial.
- **Glosario por fórmula:** toda ecuación física o teorema debe incluir una tabla breve con **símbolo, significado físico/matemático, unidades típicas y restricciones de dominio/signo**.
- **Consistencia de notación:** usar siempre $\mathcal{L}\{\cdot\}$, $\mathcal{U}(t-a)$, $\delta(t-t_0)$, $y_c$ y $y_p$, $\omega_0$ / $\omega$, $a_0/2$ (verificar convención de Zill en Fourier y mantenerla uniforme en todo el documento).
- **Gráficos mínimos obligatorios por unidad (exactos y anotados):**
  - *U1:* región de existencia y unicidad (ej. $y > x$ para $\sqrt{y-x}$), lectura de $T_0, T_m, k$ desde curva de enfriamiento de Newton, esquema de tanque de mezclas ($r_e, c_e, r_s, V(t)$) y circuito $RC$.
  - *U2:* esquema masa-resorte (posición natural vs. equilibrio estático vs. dinámica), comparación de respuestas (subamortiguado con envolvente $\pm Ae^{-\lambda t}$, sobreamortiguado, crítico y resonancia pura con envolvente lineal $\pm Ct$) y circuito $LRC$.
  - *U3:* los 4 gráficos clásicos de manipulación con escalón $\mathcal{U}(t-a)$, pulso rectangular $\to \delta(t-t_0)$, señal periódica y esquema de red eléctrica de 2 mallas.
  - *U4:* extensión periódica con **círculos abiertos en límites laterales y círculos llenos en el punto medio de Dirichlet**, expansión par vs. impar en medio intervalo, transformación vertical de onda cuadrada y fenómeno de Gibbs con sumas parciales ($N = 3, 11, 51$).
- **Ejercicios base:** priorizar la resolución íntegra de ejercicios reales extraídos del banco de finales en `00_fuentes/` antes que inventar ejemplos genéricos.
