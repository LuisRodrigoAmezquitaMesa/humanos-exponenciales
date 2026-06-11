# Matriz de estudios — Adopción de IA y automatización

Registro único de la evidencia que sustenta el proyecto. **Deduplica aquí:** si dos herramientas
traen el mismo estudio, una sola fila. Cómo se traduce a decisiones de diseño: [`aplicacion_evidencia.md`](aplicacion_evidencia.md).

## Leyenda de columnas
- **Dim.**: 1 Tecnológico · 2 Ing. procesos · 3 Métodos y tiempos · 4 Psicológico · 5 Administrativo · 6 Productividad · 7 Gestión del tiempo.
- **Tipo**: RCT · Cuasi-exp · Meta-análisis · Encuesta · Caso · Reporte industria · Teórico.
- **Fiab.** (fiabilidad): A (revisado por pares / Tier-1) · M (institución sólida, no académica) · B (blog/opinión).
- **Rel. proy.**: relevancia para el proyecto (Platzi multi-ecosistema y aplicación corporativa M365) — A / M / B.
- **Estado**: por leer · leído · citado.

> Regla del proyecto: **prohibido inventar citas o cifras.** Las cifras de abajo provienen de las fuentes enlazadas.

## Tabla

| ID | Dim. | Título | Autores / Institución | Año | Tipo | Hallazgo clave + cifra/efecto | Causal/Corr. | Fiab. | Rel. | Enlace | Estado |
|----|------|--------|------------------------|-----|------|-------------------------------|--------------|-------|------|--------|--------|
| 001 | 6,1,4 | Generative AI at Work | Brynjolfsson, Li, Raymond (MIT/NBER, QJE) | 2025 | Cuasi-exp (rollout escalonado), n=5.179 | **+14%** casos/hora en promedio; **+34% en novatos**, ~0 en expertos; difunde mejores prácticas; mejora sentimiento del cliente y **reduce rotación** | Causal | A | A | https://www.nber.org/papers/w31161 | citado |
| 002 | 6,3,4 | Experimental evidence on the productivity effects of generative AI | Noy, Zhang (MIT, Science) | 2023 | RCT, n=453 | Tareas de redacción: **−40% tiempo**, **+18% calidad**; **reduce la desigualdad** entre trabajadores | Causal | A | A | https://www.science.org/doi/10.1126/science.adh2586 | citado |
| 003 | 6,2 | Navigating the Jagged Technological Frontier | Dell'Acqua et al. (Harvard/BCG, Org. Science) | 2023/25 | RCT de campo, n=758 | Dentro de la frontera: **+12,2% tareas**, **+25,1% rapidez**, **+40% calidad**. **Fuera de la frontera: ~19 pp menos aciertos** con IA | Causal | A | A | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4573321 | citado |
| 004 | 6,2,4 | Measuring the Impact of Early-2025 AI on Experienced OS Developers | Becker, Rush, Barnes, Rein (METR) | 2025 | RCT, n=16 devs, 246 tareas | Expertos en su propio repo fueron **+19% más LENTOS** con IA, aunque esperaban −24%. Percepción ≠ realidad | Causal | A | A | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | citado |
| 005 | 6,1 | The Impact of AI on Developer Productivity: GitHub Copilot | Peng, Kalliamvakou et al. (GitHub/MS) | 2023 | RCT de lab, n=95 | Tarea de programación **−55,8% tiempo**; los menos experimentados se benefician más | Causal | A | M | https://arxiv.org/abs/2302.06590 | citado |
| 006 | 7,6 | Shifting Work Patterns with Generative AI (M365 Copilot) | Dillon, Jaffe et al. (Microsoft/NBER) | 2025 | RCT de campo, n=7.137, 6 meses | Redistribuye el tiempo: **menos correo/lectura, más documentos y foco**; ahorros concentrados en comunicación | Causal | M | A | https://www.nber.org/system/files/working_papers/w33795/w33795.pdf | citado |
| 007 | 7,5 | Work Trend Index 2023 — Will AI Fix Work? | Microsoft WorkLab | 2023 | Encuesta, n=31.000 (31 países) | **64%** no tiene tiempo/energía para su trabajo; **68%** sin foco; se busca info (27%) > se crea (24%) → "deuda digital" | Correlacional | M | A | https://www.microsoft.com/en-us/worklab/work-trend-index/will-ai-fix-work | citado |
| 008 | 4,5 | AI's dual impact on work and life well-being (JD-R) | Int. J. Information Management (ScienceDirect) | 2025 | Cuanti (modelo JD-R) | **Doble efecto:** el tecnoestrés por IA aumenta agotamiento y conflicto trabajo-familia y baja la satisfacción; la eficacia con IA la mejora | Correlacional | A | A | https://www.sciencedirect.com/science/article/pii/S0268401225000192 | citado |
| 009 | 5,6,1 | Global RPA Survey | Deloitte | 2018 | Encuesta industria | Automatización por reglas: **payback <12 meses**; ~**20% de capacidad FTE** por robots (los que escalan creen 52%); cumplimiento **92%**, calidad **90%**, **costo −32%** | Correlacional | M | A | https://www2.deloitte.com/bg/en/pages/technology/articles/deloitte-global-rpa-survey-2018.html | citado |
| 010 | 5 | Best Practices in Change Management (correlación con éxito) | Prosci | 2023 (12ª ed.) | Benchmark (>25 años) | Gestión del cambio **excelente → 7× más probable cumplir objetivos** (88% vs 13% cumple/supera); patrocinio efectivo 79% vs 27% | Correlacional | M | A | https://www.prosci.com/blog/the-correlation-between-change-management-and-project-success | citado |
| 011 | 6,2,1 | The potential of gen AI in insurance | McKinsey (Financial Services) | 2024 | Reporte industria | Usuarios efectivos **+20% productividad**; ~**50% de actividades manuales** automatizables; valor 60–80% IA tradicional + 20–40% gen AI; **complementar, no reemplazar** | Correlacional | M | A | https://www.mckinsey.com/industries/financial-services/our-insights/the-potential-of-gen-ai-in-insurance-six-traits-of-frontrunners | citado |

### Apoyo complementario (industria, fiabilidad M/B)
- **Upwork Research Institute (2024):** 77% de los trabajadores dicen que las herramientas de IA **les añadieron carga**; 47% no logra cumplir las mayores expectativas de productividad. Refuerza el gate de bienestar (no automatizar para exigir más).
- **Technostress and generative AI (Frontiers, 2025):** dimensiones del tecnoestrés (sobrecarga, invasión, complejidad, inseguridad, incertidumbre) — https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2025.1728881/full
- **Casos de automatización de siniestros (vendors, fiab. B):** reducción de TAT del **40–76%** y mayor *straight-through processing* (p. ej. Datamatics 76% TAT). Ilustra el rango de RPA en seguros; **no es evidencia causal** (sesgo de proveedor).

---

## Plantilla de ficha (para estudios de Rel. proy. = Alta)
Las fichas viven en [`fichas/`](fichas/). Plantilla:

```markdown
# [NNN] Título del estudio
- **Autores / institución:**  | **Año / publicación:**
- **Dimensión(es):**  | **Tipo / muestra / contexto:**  | **Evidencia:** causal / correlacional  | **Fiabilidad:** A/M/B
- **Enlace:**
## Hallazgo(s) clave  (cifra/efecto exacto, no el titular)
## Cómo aplica a Humanos Exponenciales  (ruteo · batería · personas · caso de uso)
## Cautelas  (sesgos, validez externa, ¿aplica fuera de su sector/ecosistema?)
```
