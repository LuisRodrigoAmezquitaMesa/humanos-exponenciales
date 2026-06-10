# Portafolio — Reto AI Academy de Platzi (5 proyectos en 4 semanas)

> **Tesis del portafolio:** los 5 proyectos NO son 5 tareas sueltas. Son **5 capas de una sola solución**
> —*Humanos Exponenciales*— que responde "quiero adoptar IA, ¿por dónde empiezo?". Cada proyecto resuelve un
> problema real de mi trabajo (líder/coordinador) y, a la vez, es **portable a Microsoft 365 / Power Platform**,
> el ecosistema donde trabajo. Por eso cada herramienta del reto se presenta con su **espejo** corporativo.

## Cómo se evalúa el reto (recordatorio operativo)
- **5 proyectos, 4 semanas.** Cada semana: cursos del nivel + construir el proyecto (~4–6 h/semana).
- Cada entrega se **publica en los comentarios** de la clase con **link público + descripción del problema**.
- Los proyectos más votados van a **Platzi Live** (jueves). Para competir por premios: ser estudiante **Expert**.
- **Fechas de entrega:** P1 **10-jun** · P2 **13-jun** · P3 **17-jun** · P4 **27-jun** · P5 **1-jul-2026**.
- **Platzi Live (Top 3):** 11, 18, 25-jun y 2-jul.

## Los 5 proyectos como capas de la solución

| # | Fecha | Qué construyo | Problema real que resuelve | Herramientas del curso | **Espejo M365 / Power Platform** | Entregable público |
|---|---|---|---|---|---|---|
| **P1** | 10-jun ✅ | **Sistema de prompts** profesional: cadena A→B→C (≥3 prompts interconectados). | El análisis "¿qué automatizar, qué necesita IA, qué sigue humano?" hoy se hace a ojo. | Claude / ChatGPT + Prompt Engineering | Copilot 365 + agentes *Diseñador de Procesos* / *Analista de Procesos para IA* | Repo de prompts + ejemplo n=1 reproducible |
| **P2** | 13-jun | **Automatización**: la rutina semanal que toma la traza, corre A→B→C y entrega diagnóstico. | Consolidar y analizar mi jornada cada semana me quita horas. | Make / n8n | Power Automate (flujo programado) + Copilot | Flujo público + video de la corrida |
| **P3** | 17-jun | **App web**: puerta de entrada + inventario de actividad + **dashboard antes/después**. | No hay un lugar donde una persona "cuente sus actividades" y vea su impacto. | Lovable / v0 + Supabase + Vibe Coding | Power Apps + Dataverse (row-level security) | App con link público |
| **P4** | 27-jun | **Agente + MCP**: conexión a datos reales (Microsoft Graph/Viva). | Depender de exports manuales no escala. | Claude Code (alt. Cursor / GitHub Copilot) + MCP | Copilot Studio agent / Copilot extensions | Repo del agente + demo |
| **P5** | 1-jul | **LLM vía API**: prioriza casos de uso (impacto × facilidad) + guía de presentación interna. | Decidir qué caso de uso va primero es subjetivo. | OpenAI API + Fundamentos de LLMs | Azure OpenAI / Copilot Studio | Servicio/endpoint + guía de pitch |

> **Narrativa de progresión (la que cuenta Platzi):** empiezo escribiendo *prompts como sistema* → los *automatizo*
> → les pongo *una puerta de entrada* (app) → los conecto a *datos reales* (agente) → y les doy *inteligencia
> autónoma* (LLM por API). Empiezo pensando en prompts y termino enviando algo a producción.

## Matriz de cobertura de cursos — versatilidad total con propósito

> Objetivo: que se vea que **tomé todos los cursos de la ruta** y fui versátil. Cada curso tiene un **uso real**
> en la solución (no de relleno) y su **espejo** en mi ecosistema corporativo. Las 6 rutas de
> `Escuela_de_AI_Academy/Rutas/` están cubiertas.

### Ruta 1 — Marco / encuadre del reto
| Curso | Uso real en la solución | Espejo M365 |
|---|---|---|
| Encuadre del reto | Narrativa del portafolio: 5 capas = 1 solución, atada a un problema real. | — |

### Ruta 2 — Adopción Profesional de AI Generativa
| Curso | Uso real en la solución | Espejo M365 |
|---|---|---|
| **Microsoft 365 Copilot** | El motor en **producción interna** (núcleo del espejo). | — (nativo) |
| **Claude AI** | Ejecutar la cadena A→B→C; Projects para el contexto del proceso. | Copilot / Copilot Studio (knowledge) |
| **ChatGPT** | Ejecutar A→B→C; *deep research* del estado del arte. | Copilot Chat |
| **Gemini** | *Deep Research* como segunda opinión multimodelo. | Copilot (Researcher) |
| **Perplexity AI** | *Deep Research* académico → `Estado_del_Arte/matriz_estudios.md`. | Copilot (Researcher) |

### Ruta 3 — Automatizaciones de flujos de trabajo
| Curso | Uso real en la solución | Espejo M365 |
|---|---|---|
| **Make** | Prototipo de la rutina semanal (P2): orquesta la corrida del motor. | Power Automate |
| **n8n** | Rutina semanal con branching/lógica y llamadas a LLM (P2). | Power Automate / Azure Logic Apps |
| **Crear Videos con IA** | Cápsulas de **gestión del cambio / divulgación** y demos públicas de cada proyecto. | Clipchamp / Copilot en PowerPoint |
| **Generación de Imágenes con IA** | Diagramas del recorrido, infografías y la **identidad visual** de la app (P3). | Designer / Image Creator (Copilot) |

### Ruta 4 — Creación de aplicaciones web con IA
| Curso | Uso real en la solución | Espejo M365 |
|---|---|---|
| **Lovable** (curso + curso gratis) | La app: puerta de entrada e inventario de actividad (P3). | Power Apps (canvas) |
| **v0** | UI alterna / componentes del **dashboard antes-después** (P3). | Power Apps / Power Pages |
| **Prompt Engineering** | Rigor y versionado de A→B→C; contratos YAML entre prompts. | Copilot Studio (prompts/system) |
| **Supabase** + **Supabase Avanzado** | Persistencia del inventario + **RLS** (dato individual privado) (P3). | Dataverse + row-level security |
| **Vibe Coding** | Método de construcción no-code/low-code de la app. | Power Platform (low-code) |

### Ruta 5 — Desarrollo de software con agentes de AI
| Curso | Uso real en la solución | Espejo M365 |
|---|---|---|
| **Claude Code** | Construir el agente + MCP y la ingeniería de este repo (P4). | Copilot Studio agents / extensions |
| **Cursor AI** | Alternativa de desarrollo del agente / repo (P4). | VS Code + Copilot |
| **GitHub Copilot** | Pair-programming del agente y la API (P4/P5). | GitHub Copilot / Copilot in VS Code |

### Ruta 6 — Ingeniería de Aplicaciones con LLMs y Agentes
| Curso | Uso real en la solución | Espejo M365 |
|---|---|---|
| **Fundamentos de LLMs** | Base conceptual del clasificador/priorizador (P5). | Azure OpenAI (fundamentos) |
| **OpenAI API** | Priorización autónoma de casos de uso vs. criterios de negocio (P5). | Azure OpenAI Service |

## Privacidad y gobierno (aplica a todo el portafolio)
- Las **demos públicas** usan **datos sintéticos/anonimizados** (ver `10_P1/ejemplo_n1_sintetico.md`).
- El uso real trata el **dato individual como privado** y, al escalar a equipo, **agregado y anonimizado**.
- Principio rector: **aumentar a las personas, no vigilarlas**.

## Estado y siguiente paso
- ✅ **P1** entregado (`10_P1_Sistema_Prompts/`).
- 🛠️ **P2** — rutina con `runner.py` (verificado en dry-run) + flujo n8n + espejo Power Automate.
- 🛠️ **P3** — prototipo `index.html` abrible + `schema.sql` (RLS) + brief Lovable/v0 + espejo Power Platform.
- 🛠️ **P4** — `graph_trace.py` + servidor MCP + `.mcp.json` + skill del agente; verificado P4→P2. Espejo Copilot Studio.
- 🛠️ **P5** — `priorizador.py` (engine local verificado + OpenAI) + casos + guía de presentación. Espejo Azure OpenAI.
- La lógica vive en `00_Motor/` y se reutiliza en cada capa (no se reinventa).
