# Estado del Arte con Evidencia — Adopción de IA y Automatización en el Trabajo de Oficina/Conocimiento
## Proyecto "Humanos Exponenciales" (Reto Platzi AI Academy · Seguros SURA / Microsoft 365–Copilot)

---

## NOTA SOBRE CALIDAD Y CONSISTENCIA DE LA EVIDENCIA (razonamiento previo)

Antes de la síntesis, evalúo el cuerpo reunido:

- **Lo más sólido (causal, Tier-1):** existen al menos cinco experimentos controlados aleatorizados (RCT) o experimentos de campo con diseño causal sobre GenAI en trabajo del conocimiento: Brynjolfsson-Li-Raymond (atención al cliente), Noy-Zhang (escritura), Dell'Acqua et al. (consultoría BCG), Peng et al. y Cui et al. (desarrolladores), y Dillon-Jaffe-Immorlica-Stanton (M365 Copilot, 66 firmas). Convergen en una señal robusta: GenAI acelera tareas individuales de producción de texto/código entre 14% y 56%, con mayor beneficio para trabajadores noveles/de menor habilidad. Esta convergencia entre contextos y equipos independientes es la evidencia más confiable del informe.
- **Hallazgo que NO resiste el hype:** la idea de que "Copilot recorta reuniones" no se sostiene causalmente — el RCT de Microsoft/M365 no halla efecto significativo en tiempo de reuniones (los aumentos en unas firmas se cancelan con las caídas en otras). Asimismo, las cifras de productividad de proveedores (encuestas de UiPath, Microsoft WorkLab self-report) son percepción, no medición objetiva, y deben marcarse como tales.
- **Lo correlacional/débil:** los marcos de aceptación (TAM/UTAUT) explican varianza pero no son causales; las cifras de ROI de RPA de vendedores están infladas; la evidencia LatAm/Colombia es mayormente de encuestas e índices (no experimental) y de menor tier.
- **El "frente irregular" (jagged frontier)** es el matiz central: la IA mejora dentro de su frontera y degrada fuera de ella, lo que justifica el ruteo tarea-por-tarea del proyecto en lugar de automatización indiscriminada.

---

## 1. SÍNTESIS EJECUTIVA

- **GenAI en atención al cliente: +14% de productividad** (issues resueltos/hora), con +34% para trabajadores noveles y efecto casi nulo en los expertos — RCT escalonado con 5.179 agentes (Brynjolfsson, Li & Raymond, NBER 2023; publicado en *Quarterly Journal of Economics* 2025). **Causal.**
- **Escritura profesional con ChatGPT: −40% de tiempo y +18% de calidad** en tareas de redacción de nivel medio; comprime la desigualdad entre trabajadores (Noy & Zhang, *Science* 2023, n=453). **Causal.**
- **Consultoría con GPT-4 (BCG): +12,2% más tareas, 25,1% más rápido y 40% más calidad** dentro de la frontera; pero **−19 puntos** de desempeño en tareas FUERA de la frontera ("jagged technological frontier") (Dell'Acqua et al., HBS/*Organization Science* 2023/2025, n=758). **Causal.**
- **Desarrollo de software: tareas 55,8% más rápidas** con GitHub Copilot en experimento controlado (Peng et al., 2023, n=95); en campo, +26% de tareas completadas (Cui et al., 2024, ~4.867 devs). **Causal.**
- **M365 Copilot (RCT, 66 firmas, 7.137 trabajadores):** los usuarios regulares dedicaron **~3,6 horas menos a correo por semana (−31%)** y ganaron **~2 horas de tiempo de concentración**; **sin efecto significativo en reuniones** (Dillon, Jaffe, Immorlica & Stanton, NBER w33795, 2025). **Causal.**
- **Potencial económico (McKinsey Global Institute, junio 2023):** "We identified 63 generative AI use cases spanning 16 business functions that could deliver total value in the range of **$2.6 trillion to $4.4 trillion** in economic benefits annually when applied across industries" — un alza de 15–40% sobre el valor de la IA no generativa. **Proyección/modelo, no medición.**
- **Potencial técnico de automatización (MGI, junio 2023):** "the current capabilities of generative AI have the theoretical potential to automate work activities… that currently occupy **60% to 70% of the time** employees spend working" (vs 50% estimado en 2017). **Modelo.**
- **Futuro del trabajo (WEF Future of Jobs Report 2025, 8 ene 2025):** encuesta a más de 1.000 empleadores que representan 22 clusters industriales, >14 millones de trabajadores y 55 economías. Hoy 47% de tareas las hacen humanos, 22% máquinas, 30% híbrido; para 2030 se reparte casi en tercios. La disrupción equivale al 22% de los empleos actuales, con **170M creados / 92M desplazados → saldo neto +78 millones (+7%)**. **Proyección basada en encuesta a empleadores.**
- **Aceptación tecnológica:** UTAUT explica ~70% de la varianza en intención de uso y UTAUT2 hasta **74% (intención) y 52% (uso)** — la expectativa de desempeño es el predictor dominante (Venkatesh et al. 2003/2012). **Correlacional, validado.**
- **Aversión al algoritmo:** las personas abandonan algoritmos tras verlos errar, incluso cuando superan al humano; pero la aversión cae drásticamente si pueden **modificar levemente** el output (Dietvorst, Simmons & Massey 2015/2018). **Causal (experimental).**
- **Tecnoestrés:** los cinco "creadores" de tecnoestrés (sobrecarga, invasión, complejidad, inseguridad, incertidumbre) reducen significativamente productividad y satisfacción (Tarafdar/Ragu-Nathan, JMIS 2007/ISR 2008). **Correlacional (SEM).**
- **Gestión del cambio (Prosci "Best Practices in Change Management"):** "**88%** of participants with excellent change management met or exceeded objectives, while only **13%** of those with poor change management met or exceeded objectives… seven times more likely" (escalonado: fair 39%, good 73%, excellent 88%). **Correlacional, consultora.**
- **LatAm/Colombia (IBM Global AI Adoption Index 2023):** "**67%** de los profesionales de tecnología de Argentina, Brasil, Chile, Colombia, México y Perú dijeron que sus organizaciones aceleraron el uso de IA en los últimos 24 meses. Esta cifra está por encima de la media mundial, que es del **59%**". Colombia se ubica como "adoptante" (5º LatAm, ILIA 2024). **Encuestas, menor tier.**

---

## 2. EVIDENCIA POR LENTE

### LENTE 1 — TECNOLÓGICO (TAM, UTAUT/UTAUT2, RPA/IPA, GenAI/Copilot empresarial)

**1. "Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology" — Fred D. Davis (MIS Quarterly, 1989).** Seminal. Define el TAM: la *utilidad percibida* y la *facilidad de uso percibida* determinan la aceptación; la utilidad tiene mayor correlación con el uso que la facilidad. Escalas con fiabilidad 0,98 y 0,94 (n=152). Enlace: https://www.jstor.org/stable/249008 · **Fiabilidad: Alta** (revisado por pares, fundacional).

**2. UTAUT — Venkatesh, Morris, Davis & Davis (MIS Quarterly, 2003).** Consolida 8 modelos previos en cuatro constructos (expectativa de desempeño, de esfuerzo, influencia social, condiciones facilitadoras). Explica **~70% de la varianza en intención de uso** y ~50% en uso real. Enlace: https://www.jstor.org/stable/30036540 · **Fiabilidad: Alta.**

**3. UTAUT2 — Venkatesh, Thong & Xu (MIS Quarterly, 2012).** Añade motivación hedónica, valor-precio y hábito. Mejora la varianza explicada de **56%→74% (intención) y 40%→52% (uso)** (n=1.512 usuarios de Internet móvil). Enlace: https://www.jstor.org/stable/41410412 · **Fiabilidad: Alta.**

**4. Estado RPA/IPA (Deloitte Global Intelligent Automation Survey, 479 ejecutivos, 35 países).** RPA cumple expectativas no financieras en 85%; pero **solo 3% escaló su fuerza laboral digital** y 63% subestimó el tiempo de implementación. Las barreras top al escalar son resistencia al cambio, falta de preparación de TI y fragmentación de procesos. Indica que la madurez está en la transición de tareas aisladas a automatización end-to-end (RPA+IA). Enlace: https://www.deloitte.com/us/en/insights/topics/talent/intelligent-automation-2022-survey-results.html · **Fiabilidad: Media** (consultora, encuesta, no revisado por pares).

### LENTE 2 — INGENIERÍA DE PROCESOS (process/task mining, BPM, Lean, ECRS, hiperautomatización)

**1. Process Mining — Wil van der Aalst (IEEE Process Mining Manifesto, 2011; tutoriales).** Define las tres familias: *descubrimiento* (genera el modelo desde logs de eventos), *verificación de conformidad* (desviaciones modelo vs realidad) y *mejora/enhancement*. Es el fundamento para mapear el proceso REAL antes de automatizar. Enlace: https://www.vdaalst.rwth-aachen.de/publications/p775.pdf · **Fiabilidad: Alta** (académico fundacional).

**2. "Process mining techniques and applications – A systematic mapping study" (Expert Systems with Applications, 2019).** Revisión sistemática que confirma la consolidación del campo y su adopción cross-industria (Celonis, Signavio, Minit). Enlace: https://www.sciencedirect.com/science/article/abs/pii/S0957417419303161 · **Fiabilidad: Alta.**

**3. Task mining como puente a RPA (Deloitte/IBM).** El task mining captura interacciones del usuario (visión por máquina + NLP) y se combina con process mining para identificar candidatos a automatización; el caso Telkomsel escaló ~100 procesos ahorrando **>110.000 horas/mes** combinando RPA + procesamiento inteligente de documentos. Enlace: https://www.deloitte.com/us/en/insights/topics/talent/intelligent-automation-2022-survey-results.html · **Fiabilidad: Media** (caso de consultora).

**4. Rediseño antes de automatizar (Gartner/Deloitte hiperautomatización).** Gartner proyecta que combinar hiperautomatización con rediseño de procesos reduciría costos operativos ~30%; las principales causas de fallo al escalar son resistencia al cambio, falta de preparación de TI y fragmentación de procesos. Refuerza el principio Lean/ECRS (Eliminate-Combine-Rearrange-Simplify): eliminar y simplificar ANTES de automatizar el desperdicio. Enlace: https://www.gartner.com/ · **Fiabilidad: Media** (proyección de consultora).

### LENTE 3 — MÉTODOS Y TIEMPOS (medición del trabajo, tiempo estándar, MTM, productividad del conocimiento)

**1. Estudio de tiempos y movimientos — Taylor / Gilbreth (clásico).** Seminal. Establece la medición del trabajo, el tiempo estándar y la descomposición de tareas en elementos (therbligs de Gilbreth), base metodológica del análisis de métodos y tiempos hoy aplicable a tareas administrativas y cognitivas. **Fiabilidad: Alta** (fundacional).

**2. APQC — encuesta a 982 trabajadores del conocimiento.** Cuantifica el desperdicio: **3,6 h/semana** en comunicación interna, **2,8 h** buscando o solicitando información y **2,2 h** en reuniones improductivas — ~25% del tiempo perdido en "drenajes de productividad". Útil como línea base de medición. Enlace: https://www.apqc.org/about-apqc/news-press-release/apqc-survey-finds-one-quarter-knowledge-workers-time-lost-due · **Fiabilidad: Media** (encuesta de instituto especializado).

**3. McKinsey Global Institute — potencial técnico de automatización (2023).** "the current capabilities of generative AI have the theoretical potential to automate work activities… that currently occupy **60% to 70% of the time** employees spend working" (vs 50% en estimaciones de 2017), por su capacidad con lenguaje natural. Enlace: https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-economic-potential-of-generative-ai-the-next-productivity-frontier · **Fiabilidad: Media** (modelo de consultora, no medición empírica directa).

**4. Microsoft WorkLab — "Breaking down the infinite workday" (2025).** Telemetría de M365: el trabajador medio recibe **153 mensajes de Teams/día**; el 50% de las reuniones cae en las franjas de mayor energía circadiana (9–11h y 13–15h), desplazando el trabajo profundo. Enlace: https://www.microsoft.com/en-us/worklab/work-trend-index/breaking-down-infinite-workday · **Fiabilidad: Media** (telemetría propietaria del proveedor).

### LENTE 4 — PSICOLÓGICO (resistencia, tecnoestrés, aversión al algoritmo, carga cognitiva, colaboración humano-IA)

**1. "Algorithm Aversion" — Dietvorst, Simmons & Massey (J. Experimental Psychology: General, 2015).** Causal (5 estudios). Las personas pierden confianza en un algoritmo más rápido que en un humano tras ver el mismo error, y prefieren al humano inferior. Enlace: https://marketing.wharton.upenn.edu/wp-content/uploads/2016/10/Dietvorst-Simmons-Massey-2014.pdf · **Fiabilidad: Alta.**

**2. "Overcoming Algorithm Aversion" — Dietvorst, Simmons & Massey (Management Science, 2018).** Causal. La aversión cae sustancialmente si las personas pueden **modificar aunque sea levemente** el pronóstico del algoritmo; el deseo es de control, no de mayor precisión. Implicación directa para diseño "humano-en-el-bucle". Enlace: https://pubsonline.informs.org/doi/10.1287/mnsc.2016.2643 · **Fiabilidad: Alta.**

**3. Tecnoestrés — Tarafdar, Tu, Ragu-Nathan & Ragu-Nathan (JMIS 2007; ISR 2008).** SEM sobre datos de 233 usuarios. Identifica cinco creadores de tecnoestrés (techno-overload, -invasion, -complexity, -insecurity, -uncertainty) que se relacionan **inversamente con productividad** y satisfacción del usuario final. Enlace: https://www.tandfonline.com/doi/abs/10.2753/MIS0742-1222240109 · **Fiabilidad: Alta** (revisado por pares; correlacional/SEM).

**4. "Navigating the Jagged Technological Frontier" — Dell'Acqua et al. (HBS WP 24-013; *Organization Science* 2025).** Causal (RCT, 758 consultores BCG). Documenta sobre-confianza: en tareas FUERA de la frontera, los consultores que adoptaron acríticamente la IA tuvieron **19 pp peor desempeño**; identifica modos "centauro" (división clara de trabajo humano/IA) vs "cyborg" (interacción constante). Enlace: https://www.hbs.edu/faculty/Pages/item.aspx?num=64700 · **Fiabilidad: Alta.**

### LENTE 5 — ADMINISTRATIVO/GESTIÓN (Kotter, ADKAR, gobierno de IA, KPIs, ROI)

**1. Prosci — ADKAR y correlación con éxito de proyectos ("Best Practices in Change Management").** "**88%** of participants with excellent change management met or exceeded objectives, while only **13%** of those with poor change management met or exceeded objectives… seven times more likely" (escalonado: fair 39%, good 73%, excellent 88%). El modelo ADKAR (Awareness-Desire-Knowledge-Ability-Reinforcement) opera como marco de medición individual del cambio. Enlace: https://www.prosci.com/blog/the-correlation-between-change-management-and-project-success · **Fiabilidad: Media** (consultora, correlacional, no revisado por pares).

**2. NIST AI Risk Management Framework (AI RMF 1.0, enero 2023; Generative AI Profile NIST AI 600-1, julio 2024).** Marco voluntario, agnóstico de sector y de tecnología, con cuatro funciones — **Govern, Map, Measure, Manage** — y siete características de IA confiable (válida/fiable, segura, resiliente, transparente/responsable, explicable, con privacidad, justa). Base portable para gobierno de IA en cualquier ecosistema (M365/Copilot, Gemini, Claude, ChatGPT, n8n/Make/Power Platform). Enlace: https://www.nist.gov/itl/ai-risk-management-framework · **Fiabilidad: Alta** (estándar institucional).

**3. OECD AI Principles (2019, actualizados 2023/2024).** Consenso internacional adoptado por el G20; definiciones interoperables de "sistema de IA" y principios de transparencia, rendición de cuentas y supervisión humana. NIST publica crosswalks con OECD e ISO/IEC 42001. Enlace: https://oecd.ai/ · **Fiabilidad: Alta** (institucional).

**4. McKinsey — potencial económico de la GenAI (junio 2023).** "We identified 63 generative AI use cases spanning 16 business functions that could deliver total value in the range of **$2.6 trillion to $4.4 trillion** in economic benefits annually". El 75% del valor se concentra en cuatro funciones: operaciones de cliente, marketing/ventas, ingeniería de software e I+D. Útil para priorizar dónde el ROI es mayor. Enlace: https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-economic-potential-of-generative-ai-the-next-productivity-frontier · **Fiabilidad: Media** (modelo, proyección).

### LENTE 6 — PRODUCTIVIDAD (ganancias medidas de GenAI/Copilot, ROI, calidad)

**1. "Generative AI at Work" — Brynjolfsson, Li & Raymond (NBER w31161, 2023; QJE 2025).** RCT escalonado, 5.179 agentes de soporte. **+14% issues/hora** (+34% noveles, ~0 expertos); mejora el sentimiento del cliente, la retención y difunde las mejores prácticas de los agentes top. Enlace: https://www.nber.org/papers/w31161 · **Fiabilidad: Alta.**

**2. "Experimental evidence on the productivity effects of GenAI" — Noy & Zhang (*Science* 2023).** RCT, 453 profesionales. **−40% tiempo, +18% calidad**; comprime la desigualdad (beneficia más a los de menor habilidad). Enlace: https://www.science.org/doi/10.1126/science.adh2586 · **Fiabilidad: Alta.**

**3. GitHub Copilot — Peng et al. (2023) y Cui et al. (2024).** Peng (n=95): tareas **55,8% más rápidas** (IC 95%: 21–89%). Cui et al. (campo, ~4.867 devs en Microsoft/Accenture/Fortune 100): **+26% tareas completadas**. Enlaces: https://arxiv.org/abs/2302.06590 · https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4945566 · **Fiabilidad: Alta.**

**4. "Shifting Work Patterns with Generative AI" — Dillon, Jaffe, Immorlica & Stanton (NBER w33795, 2025).** RCT, 66 firmas, 7.137 trabajadores, sep-2023 a oct-2024. Los usuarios regulares de Copilot redujeron **~3,6 h/semana de correo (−31%)**; en la versión arXiv v1 (56 firmas) el efecto intent-to-treat es −1,35 h (−81 min) y el efecto en usuarios (LATE/IV) −2,95 h (−177 min/sem), ambos significativos a q<0,01. Ganaron **~2 h/semana de tiempo de concentración** (IV +2,05 h, significativo) y redujeron el correo fuera de horario. Evidencia *sugestiva* de documentos 6–20% más rápidos, **significativa solo en documentos colaborativos** (no en promedio). Enlace: https://www.nber.org/papers/w33795 · **Fiabilidad: Alta** (RCT; reporte de Microsoft con co-autoría académica). *Nota: existe un documento hermano de Microsoft, "Early Impacts of M365 Copilot" (arXiv 2504.11443), con métricas algo distintas — p. ej. usuarios "ahorraron más de media hora a la semana leyendo correo" y documentos Word ~12% más rápido — que no son intercambiables con las del paper económico.*

### LENTE 7 — GESTIÓN DEL TIEMPO (asignación, reuniones/correo, focus time, tiempo recuperado)

**1. RCT M365 Copilot (Dillon et al., 2025) — citado arriba.** Es la mejor evidencia causal de "tiempo recuperado por IA": **~2 h/semana de concentración** y **−31% de correo** para usuarios regulares. Crucialmente, los cambios ocurren en tareas **individuales** (correo, escritura solitaria), no en las de **coordinación** (reuniones). **Fiabilidad: Alta.**

**2. Reuniones — sin efecto causal (Dillon et al., 2025).** "we find no changes for Copilot users in the time spent in meetings or the types of meetings attended". El efecto promedio nulo enmascara heterogeneidad: ~6 firmas con aumentos significativos (+26 min/sem, +13%) y otras con caídas (−25 min/sem, −9%) que se cancelan. **Fiabilidad: Alta** (advertencia clave contra el hype).

**3. Microsoft Work Trend Index 2024 (31.000 personas, 31 países, incl. Colombia, Brasil, México, Argentina).** **75%** de trabajadores del conocimiento usan IA; los "power users" reportan ahorrar **>30 min/día**. *Autorreporte de percepción*, no medición objetiva. Enlace: https://www.microsoft.com/en-us/worklab/work-trend-index/ai-at-work-is-here-now-comes-the-hard-part · **Fiabilidad: Media** (encuesta del proveedor, self-report).

**4. Microsoft WorkLab — "What Can Copilot's Earliest Users Teach Us" (estudios observacionales).** Resumen de reunión **~4x más rápido** (11 min vs 42 min); correos **18% más claros**; usuarios reportan ahorrar **~14 min/día**. *Estudios observacionales pequeños del proveedor.* Enlace: https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work · **Fiabilidad: Baja-Media** (proveedor, muestras pequeñas).

---

## 3. TABLA DE SÍNTESIS

| Lente | Estudio | Año | Tipo | Métrica/efecto | Relevancia | Enlace |
|---|---|---|---|---|---|---|
| Tecnológico | Davis (TAM) | 1989 | Seminal/validación | Utilidad y facilidad percibidas → uso | Alta | jstor.org/stable/249008 |
| Tecnológico | Venkatesh UTAUT | 2003 | Validación | ~70% varianza intención | Alta | jstor.org/stable/30036540 |
| Tecnológico | Venkatesh UTAUT2 | 2012 | Validación | 74% intención / 52% uso | Alta | jstor.org/stable/41410412 |
| Tecnológico | Deloitte IA Survey | 2022 | Encuesta | Solo 3% escala fuerza digital | Media | deloitte.com |
| Ing. Procesos | van der Aalst | 2011 | Académico | 3 familias de process mining | Alta | vdaalst.rwth-aachen.de |
| Ing. Procesos | Mapping study ESWA | 2019 | Revisión sistemática | Consolidación del campo | Alta | sciencedirect.com |
| Ing. Procesos | Caso Telkomsel (Deloitte) | 2022 | Caso | 110.000 h/mes ahorradas | Media | deloitte.com |
| Ing. Procesos | Gartner hiperautomatización | 2022 | Proyección | −30% costos op. | Media | gartner.com |
| Métodos/Tiempos | Taylor/Gilbreth | clásico | Seminal | Tiempo estándar / therbligs | Alta | — |
| Métodos/Tiempos | APQC | 2023 | Encuesta | ~25% tiempo en drenajes | Media | apqc.org |
| Métodos/Tiempos | McKinsey potencial | 2023 | Modelo | 60–70% tiempo automatizable | Media | mckinsey.com |
| Métodos/Tiempos | MS "infinite workday" | 2025 | Telemetría | 153 msgs Teams/día | Media | microsoft.com |
| Psicológico | Dietvorst et al. aversión | 2015 | Experimental (causal) | Abandono tras ver error | Alta | wharton.upenn.edu |
| Psicológico | Dietvorst et al. overcoming | 2018 | Experimental (causal) | Modificar reduce aversión | Alta | informs.org |
| Psicológico | Tarafdar/Ragu-Nathan | 2007/08 | SEM | 5 creadores ↓ productividad | Alta | tandfonline.com |
| Psicológico | Dell'Acqua jagged | 2023/25 | RCT campo | −19pp fuera de frontera | Alta | hbs.edu |
| Admin/Gestión | Prosci ADKAR | 2023 | Encuesta correlacional | 88% vs 13% (7x) | Media | prosci.com |
| Admin/Gestión | NIST AI RMF | 2023/24 | Estándar | Govern-Map-Measure-Manage | Alta | nist.gov |
| Admin/Gestión | OECD AI Principles | 2019/24 | Estándar | Consenso G20 | Alta | oecd.ai |
| Admin/Gestión | McKinsey económico | 2023 | Modelo | 2,6–4,4 B USD/año | Media | mckinsey.com |
| Productividad | Brynjolfsson-Li-Raymond | 2023 | RCT escalonado | +14% (+34% noveles) | Alta | nber.org/papers/w31161 |
| Productividad | Noy & Zhang | 2023 | RCT | −40% tiempo, +18% calidad | Alta | science.org |
| Productividad | Peng / Cui (Copilot) | 2023/24 | RCT/campo | 55,8% más rápido / +26% | Alta | arxiv.org/abs/2302.06590 |
| Productividad | Dillon et al. M365 | 2025 | RCT | −31% correo, +2h foco | Alta | nber.org/papers/w33795 |
| G. del Tiempo | Dillon et al. M365 | 2025 | RCT | tiempo recuperado; reuniones sin efecto | Alta | nber.org/papers/w33795 |
| G. del Tiempo | APQC | 2023 | Encuesta | drenajes de tiempo | Media | apqc.org |
| G. del Tiempo | MS Work Trend Index | 2024 | Encuesta self-report | >30 min/día power users | Media | microsoft.com |
| G. del Tiempo | MS Copilot earliest users | 2024 | Observacional | 4x resumen reunión | Baja-Media | microsoft.com |
| LatAm/Global | WEF Future of Jobs | 2025 | Encuesta empleadores | +78M empleos netos (+7%) | Media | weforum.org |
| LatAm | IBM Global AI Adoption | 2023 | Encuesta | 67% LatAm vs 59% global | Media | ibm.com |
| LatAm | ILIA / CEPAL | 2024 | Índice | Colombia "adoptante" (5º) | Baja-Media | cepal.org |

---

## 4. IMPLICACIONES PARA "HUMANOS EXPONENCIALES"

- **Ruteo tarea-por-tarea, no proceso-por-proceso (jagged frontier):** la evidencia de Dell'Acqua (−19 pp fuera de frontera) exige clasificar cada tarea como "dentro" o "fuera" de la frontera de la IA. Dentro → IA aumenta calidad y velocidad; fuera → IA degrada. El router Humano/Reglas/IA/Hiperautomatización debe incluir un test explícito de frontera por tarea, con validación humana obligatoria en las tareas fuera de frontera.
- **Prioriza tareas individuales de texto/código para "IA":** los RCT convergen en que las mayores ganancias medidas están en redacción, resumen, atención al cliente y código (−40% tiempo; +14–56% productividad). Estas son candidatas de primera línea a la ruta "IA". En seguros: borradores de comunicaciones, resúmenes de siniestros, primera versión de respuestas a clientes.
- **Reglas/RPA para lo estructurado y determinista; IA para lo no estructurado:** Deloitte muestra que RPA pura se estanca con datos no estructurados (solo 3% escala). Mapea: estructurado+determinista+alto volumen → Reglas/RPA; no estructurado+lenguaje → IA; flujo completo multi-sistema → Hiperautomatización (RPA+IA) **tras** rediseño.
- **Mide ANTES de automatizar (process/task mining + métodos y tiempos):** van der Aalst y APQC justifican levantar el proceso real (logs de eventos) y el tiempo estándar antes de decidir. Aplica ECRS — eliminar y combinar antes de automatizar — para no "automatizar el desperdicio" (el ~25% de tiempo en drenajes que documenta APQC es el primer objetivo).
- **Diseña control humano sobre la IA (anti-aversión):** Dietvorst demuestra que permitir modificar el output del algoritmo dispara su adopción y el desempeño. Cada salida de IA debe ser editable y supervisable — esto operacionaliza directamente la filosofía "aumentar, no vigilar" y combate tanto la aversión como la sobre-confianza.
- **Gestiona el tecnoestrés explícitamente:** monitorea los cinco creadores de Tarafdar; la **inseguridad laboral (techno-insecurity)** es crítica dado el mensaje de aumento (no reemplazo). Comunicar el destino del tiempo recuperado (a trabajo de mayor valor, no a recortes) es parte del diseño.
- **El predictor de adopción es organizacional, no individual:** en el RCT M365, los efectos fijos de firma explican ~18% de la variación de uso (más que el comportamiento individual, ~9%), y el rango entre firmas va de 21% a 75% de uso. Los KPIs de adopción deben segmentarse por equipo y la gestión del cambio (ADKAR) enfocarse en normas de equipo y campeones internos, no solo en individuos.
- **Batería de indicadores con base causal, no self-report:** usa los efectos del RCT M365 como benchmarks realistas (tiempo de correo, tiempo de concentración) en lugar de cifras de percepción infladas; combínalos con UTAUT2 (intención/uso, R²≈0,74/0,52) para medir aceptación y con ADKAR para readiness al cambio.
- **No prometas reducción de reuniones por IA:** el RCT no halla efecto significativo (los aumentos y caídas entre firmas se cancelan). Las reuniones requieren intervención de coordinación (políticas de calendario, focus time protegido), no herramienta. Evita KPIs que sobrevendan este punto.
- **Gobierno portable y agnóstico (NIST AI RMF + OECD):** adopta Govern-Map-Measure-Manage como capa de gobierno transferible entre M365/Copilot, Gemini/Workspace, Claude, ChatGPT y n8n/Make/Power Platform — clasifica casos de uso por nivel de riesgo, mantén trazas de auditoría y revisión humana en alto impacto.

---

## 5. VACÍOS Y SESGOS

- **Sesgo geográfico y sectorial:** casi toda la evidencia causal es de EE.UU./global y de sectores de software, consultoría y atención al cliente. NO hay RCT publicados de GenAI en seguros ni en Colombia/LatAm. La evidencia regional (IBM Global AI Adoption Index, NTT DATA/MIT Technology Review, ILIA/CENIA, CEPAL, encuesta GoDaddy) es de encuestas e índices, no experimental — útil para contexto de adopción (Colombia "adoptante", 5º LatAm; 67% de grandes empresas regionales aceleraron IA) pero no para estimar efectos. Tómese como Tier-2/3.
- **Self-report inflado y brecha lab-vs-campo:** las cifras de Microsoft WorkLab (>30 min/día, 4x resúmenes) y de vendedores de RPA (ROI 200–300%) son percepción o marketing. El propio RCT de Microsoft (Dillon et al.) muestra efectos reales **menores que los de laboratorio** y **nulos en reuniones**. Existe una brecha sistemática entre experimentos de laboratorio/percepción y efectos de campo.
- **Hallazgos sobre-vendidos:** (a) "la IA recorta reuniones" — no soportado causalmente; (b) "automatización masiva inminente" — McKinsey/WEF son proyecciones con rangos amplios y supuestos de adopción, no mediciones; (c) homogeneización del output — Dell'Acqua y trabajos relacionados señalan que la IA reduce la diversidad de ideas/outputs, un riesgo de calidad que las métricas de velocidad no capturan.
- **TAM/UTAUT son correlacionales:** explican varianza de intención pero no prueban causalidad ni capturan bien factores propios de la IA generativa (confianza, alucinaciones, verificación). Úsense como instrumento de diagnóstico, no como predicción dura de impacto.
- **Discrepancia de versiones en el RCT M365:** el paper económico (NBER w33795, 66 firmas/7.137 trabajadores) y su versión arXiv v1 (56 firmas/>6.000) reportan magnitudes de correo distintas (−31%/−3,6 h vs −25%/−3 h), y el documento hermano de Microsoft usa métricas diferentes ("tiempo leyendo correo" vs "tiempo total en Outlook"). Cítese cada cifra con su versión específica para no mezclarlas.
- **Vacío de calidad y de largo plazo:** la mayoría de RCT miden velocidad y calidad inmediata; falta evidencia robusta sobre deterioro de habilidades ("deskilling"), dependencia excesiva y efectos a 12+ meses.
- **Vacío específico del proyecto:** no hay evidencia pública sobre Copilot en flujos de seguros (suscripción, siniestros, servicio) ni comparativos rigurosos entre ecosistemas (M365 vs Gemini vs Claude vs ChatGPT). **Recomendación de fondo:** Humanos Exponenciales debería generar su propia evidencia interna con un diseño cuasi-experimental (grupos con y sin acceso, líneas base de tiempo medidas por task mining), replicando localmente la lógica del RCT de Dillon et al. — éticamente, midiendo tiempo recuperado y calidad, nunca vigilancia individual.

---

### Recomendaciones escalonadas (próximos pasos y umbrales de decisión)

1. **Fase 0 — Medir (semanas 1–6):** aplicar process/task mining + estudio de tiempos en 2–3 procesos piloto de SURA para construir la línea base (tiempo estándar por tarea). *Umbral:* si una tarea consume >2 h/persona/semana y es repetitiva, pasa a evaluación de ruteo.
2. **Fase 1 — Rediseñar (ECRS) antes de automatizar:** eliminar/combinar pasos; solo lo que sobrevive se enruta. *Umbral:* no automatizar ninguna tarea que pueda eliminarse.
3. **Fase 2 — Rutear y pilotar:** estructurado/determinista → Reglas/RPA; lenguaje/no estructurado dentro de frontera → IA con humano-en-el-bucle; multi-sistema → Hiperautomatización. *Umbral de avance a escala:* uso regular ≥40% del equipo a las 12 semanas (benchmark del RCT M365) y ahorro medido ≥ línea base esperada.
4. **Fase 3 — Gobernar y escalar (NIST RMF):** clasificar por riesgo, trazas de auditoría, revisión humana en alto impacto. *Umbral de freno:* si aparece degradación de calidad fuera de frontera o señales de tecnoestrés (encuesta de inseguridad), pausar y rediseñar.
5. **Indicadores que cambian la decisión:** adopción por equipo (no individual), tiempo recuperado medido (correo/concentración), calidad/diversidad de output, y nivel de tecnoestrés. Si la adopción se concentra en pocos equipos (efecto-firma), invertir en campeones internos antes de comprar más licencias.