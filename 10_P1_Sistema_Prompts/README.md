# P1 — Sistema de prompts profesional (Reto AI Academy · entrega 10-jun-2026)

> **Capa 1 de la solución Humanos Exponenciales.** No es una tarea suelta: estos 3 prompts **son el cerebro
> de métodos y tiempos** que el resto de capas (P2–P5) automatiza, persiste, conecta y prioriza.

## El problema que resuelve
Como líder/coordinador, cada semana se van **horas** en trabajo de conocimiento repetitivo: consolidar
reportes, depurar la bandeja de correo, agendar y reagendar reuniones, hacer seguimiento a compromisos y
armar presentaciones de estado. Hoy ese análisis "¿qué de esto debería automatizarse, qué necesita IA y qué
debe seguir siendo humano?" se hace a ojo. **Este sistema lo vuelve un método repetible y cuantificado.**

## Qué entrego (los 3 prompts interconectados)
Una cadena **A → B → C** donde la salida de cada prompt es la entrada del siguiente (contrato YAML):

| Prompt | Hace | Salida |
|---|---|---|
| **A — Inventario AS-IS** | Estructura la jornada/proceso desde la traza digital (Viva/Graph) en ficha SIPOC/BPMN/RACI | Ficha de proceso + inventario de tareas |
| **B — Diagnóstico** | Clasifica valor, mapea desperdicios Lean, calcula tiempo estándar, aplica ECRS, nivel 0–4 | Diagnóstico + inventario enriquecido |
| **C — Ruteo + batería** | Rutea cada tarea (Humano/Automatización/IA/Hiperautomatización), cuantifica ahorro, arma indicadores y un caso de uso | Roadmap + batería de indicadores + caso de uso |

Los prompts viven en [`../00_Motor/prompts/`](../00_Motor/prompts/) y usan las rúbricas de ingeniería de
[`../00_Motor/metodos_tiempos/rubricas.md`](../00_Motor/metodos_tiempos/rubricas.md). **Cualquiera del equipo
los reutiliza** copiándolos en un chat nuevo; son agnósticos de herramienta y versionados.

## Demostración
[`ejemplo_n1_sintetico.md`](ejemplo_n1_sintetico.md) corre la cadena completa sobre una **jornada sintética
de un coordinador** (datos inventados, sin información personal) y muestra las salidas reales: ficha,
diagnóstico, ruteo con **ahorro estimado en horas/mes**, batería de indicadores y un caso de uso.

## Por qué es "profesional" y no una demo
- **Rigor de ingeniería:** ECRS antes de automatizar, 7+1 desperdicios, tiempo estándar, ruteo por 4 ejes.
- **Reutilizable y versionado:** lógica en rúbricas, prompts con `version:`, contrato de datos explícito.
- **Portable (stack dual):** corre en Claude/ChatGPT para el portafolio y en **Copilot 365 / Power Platform**
  para producción interna; A↔agente *Diseñador de Procesos*, B/C↔agente *Analista de Procesos para IA* de SURA.
- **Cuantifica el impacto:** cada recomendación trae horas/mes y supuestos, no opiniones.

## Privacidad
La demo pública usa **datos sintéticos**. El uso interno (n=1 real) trata el dato individual como **privado**
y, al escalar a equipo, **agregado y anonimizado** (tamaño mínimo de grupo). Aumentar a las personas, no vigilarlas.

## Cómo usarlo (3 pasos)
1. Abre un chat nuevo y pega [`prompt_A`](../00_Motor/prompts/prompt_A_inventario_asis.md); adjunta tu export de Viva/Graph.
2. Pega [`prompt_B`](../00_Motor/prompts/prompt_B_diagnostico.md) con el YAML que devolvió A.
3. Pega [`prompt_C`](../00_Motor/prompts/prompt_C_ruteo_bateria.md) con el YAML que devolvió B. Valida y listo.
