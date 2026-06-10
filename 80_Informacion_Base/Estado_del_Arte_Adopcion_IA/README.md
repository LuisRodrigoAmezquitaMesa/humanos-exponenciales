# Estado del arte — Adopción de IA y automatización

Base de evidencia (estudios, artículos revisados por pares, metaanálisis y reportes
institucionales de primer nivel) que sustenta el proyecto **Humanos Exponenciales**.
Objetivo: que cada decisión de diseño (ruteo de tareas, batería de indicadores, casos de uso,
gestión del cambio) se apoye en evidencia cuantificada, no en intuición.

> **Encuadre del proyecto.** Humanos Exponenciales es una **iniciativa y proyecto personal** con
> doble destino: (a) el **Reto Platzi AI Academy**, abierto a múltiples ecosistemas de IA y
> automatización; y (b) su aplicación interna en **Seguros SURA** (ecosistema Microsoft 365/Copilot).
> Por eso la evidencia y la lógica deben ser **agnósticas de herramienta y portables** entre
> ecosistemas: Microsoft 365/Copilot, Google (Gemini/Workspace), Claude, ChatGPT y otras plataformas
> de IA y automatización del mercado (p. ej. n8n, Make, Power Platform).

> Regla del proyecto: *"Toda estimación de impacto debe estar cuantificada, nunca 'creo que sí'."*
> Esta carpeta es el respaldo de esa regla.

## Las 7 lentes (dimensiones de búsqueda)
Cada prompt barre la adopción de IA/automatización en trabajo de oficina/conocimiento desde:

1. **Tecnológico** — aceptación y adopción de tecnología (TAM, UTAUT/UTAUT2), madurez de RPA/IPA,
   despliegue de GenAI/Copilot en empresa, integración a flujos existentes.
2. **Ingeniería de procesos** — process mining, task mining, BPM, Lean, **ECRS**, hiperautomatización,
   rediseño del proceso *antes* de automatizar.
3. **Métodos y tiempos** — medición del trabajo, tiempo estándar, estudio de tiempos, MTM/sistemas
   predeterminados, medición de productividad del trabajo del conocimiento.
4. **Psicológico** — resistencia al cambio, tecnoestrés, confianza en la automatización, aversión/
   aprecio al algoritmo, inseguridad laboral, percepción aumentar-vs-reemplazar, carga cognitiva,
   colaboración humano-IA.
5. **Administrativo / gestión** — gestión del cambio (Kotter, ADKAR), gobierno de IA, diseño
   organizacional, liderazgo, KPIs de adopción, ROI de programas de automatización.
6. **Productividad** — ganancias medidas de GenAI/Copilot (experimentos de campo, RCT), ROI de
   automatización, efecto en calidad de la salida, no solo velocidad.
7. **Gestión del tiempo** — asignación del tiempo en trabajo del conocimiento, carga de reuniones/
   correo, focus time, estudios tipo Viva Insights, tiempo recuperado por automatización.

## Restricciones de calidad (las heredan todos los prompts)
- **Ventana:** 2018–2026 (salvo fuentes seminales: TAM, Lean, estudio de tiempos).
- **Jerarquía de fuentes:** revisado por pares y/o instituciones Tier-1 (MIT, Stanford HAI, NBER,
  OECD, WEF, McKinsey, BCG, Gartner, Forrester, Microsoft WorkLab/Research). Marcar lo que sea
  blog/opinión.
- **Métrica obligatoria:** preferir estudios con efecto cuantificado (tamaño de efecto, % de ahorro,
  minutos/tarea). Distinguir **causal vs. correlacional**.
- **Idioma:** buscar en **inglés y español**; sintetizar **en español**.
- **Integridad:** prohibido inventar citas o enlaces. Si no se verifica la fuente, se omite.
- **Anclaje:** señalar relevancia para el proyecto en sus **dos destinos** (portafolio Platzi
  multi-ecosistema y aplicación interna SURA sobre M365), con enfoque de **aumentar a las personas,
  no vigilarlas** (privacidad por diseño).

## Cómo se usa
1. Corre el prompt de cada herramienta (carpeta [`prompts/`](prompts/)). Cada archivo es
   **copia-y-pega listo** y autosuficiente.
2. Usa varias herramientas a propósito: se solapan, pero cada una pesca fuentes que las otras no.
3. Vuelca cada estudio encontrado a [`matriz_estudios.md`](matriz_estudios.md) (deduplica ahí).
4. Para los estudios de alto valor, crea una ficha siguiendo la plantilla del final de la matriz.
5. Descarga los PDF relevantes a una subcarpeta `fuentes/` (no versionada si pesan).

## Archivos
- [`prompts/01_Claude.md`](prompts/01_Claude.md) — Claude (Research / Projects)
- [`prompts/02_Gemini.md`](prompts/02_Gemini.md) — Gemini (Deep Research)
- [`prompts/03_ChatGPT.md`](prompts/03_ChatGPT.md) — ChatGPT (Deep Research)
- [`prompts/04_Copilot_Researcher.md`](prompts/04_Copilot_Researcher.md) — Microsoft 365 Copilot (Researcher)
- [`prompts/05_Perplexity.md`](prompts/05_Perplexity.md) — Perplexity (Deep Research / Academic)
- [`matriz_estudios.md`](matriz_estudios.md) — registro unificado (**poblado: 11 estudios**, dim. 1–7) + plantilla de ficha
- [`aplicacion_evidencia.md`](aplicacion_evidencia.md) — **evidencia → decisiones de diseño** (qué sustenta cada elección y dónde se aplica)
- [`fichas/`](fichas/) — fichas clave (001 Brynjolfsson · 002 Noy-Zhang · 003 Dell'Acqua · 004 METR · 008 JD-R bienestar · 011 McKinsey seguros)

> **Estado:** poblado con RCT/causal Tier-1 + su contraevidencia (METR, jagged frontier) e industria para
> **RPA** (Deloitte), **gestión del cambio** (Prosci) y **seguros** (McKinsey). Pendiente: estudio causal de
> RPA y evidencia académica del sector LATAM (ver `aplicacion_evidencia.md`).
