# P5 — LLM vía API: priorización autónoma + presentación (entrega 1-jul-2026)

> **Capa 5 de la solución Humanos Exponenciales.** El cierre: tomar los casos de uso que produce el motor y
> **darles inteligencia autónoma** vía API para que la solución **piense, clasifique y priorice sola** cuál
> caso va primero —contra criterios de negocio—, y preparar la **presentación interna**.

## El problema que resuelve
Cuando el motor entrega varios casos de uso, decidir **cuál implementar primero** suele ser subjetivo. P5
automatiza esa decisión: un servicio que puntúa cada caso por **impacto × facilidad** contra las **5
dimensiones** (eficiencia operativa, reducción del gasto, servicio, cumplimiento, talento) y devuelve un
ranking accionable y reproducible.

## Qué entrego
- Un **servicio/endpoint** (OpenAI API; base conceptual del curso de *Fundamentos de LLMs*) que:
  - recibe los casos de uso (YAML/JSON del motor),
  - aplica una **rúbrica de puntuación** estructurada (salida JSON), y
  - devuelve el **ranking priorizado** + el cuadrante (quick-win / apuesta / descartar).
- Una **guía de presentación interna** para mostrar la solución y los casos priorizados.

## Espejo M365 / Power Platform
| En el reto (prototipo) | En producción interna |
|---|---|
| OpenAI API (structured outputs) | **Azure OpenAI Service** |
| Endpoint propio | **Copilot Studio** (acción de priorización) |
| Rúbrica en el prompt | Prompt corporativo + base de criterios SURA |

## Privacidad
- Se priorizan **casos de uso** (descripciones de proceso), no datos personales. Dato individual privado.

## Cómo se conecta con las otras capas
- **Consume** la salida de C (`../00_Motor/`) y de la app P3 (`use_cases`).
- **Devuelve** el ranking a P3 (para ordenar el dashboard) y al charter SURA (insumo de priorización 2027).

## Artefactos de esta carpeta
| Archivo | Qué es |
|---|---|
| [`priorizador.py`](priorizador.py) | Prioriza casos por **impacto × facilidad** (5 dimensiones SURA). `--engine local` (determinista, verificable) y `--engine openai` (salida estructurada; curso OpenAI API). Sin dependencias. |
| [`casos_ejemplo.json`](casos_ejemplo.json) | 4 casos de uso del ejemplo n=1 (T-01, T-02, T-03, T-08) con sus dimensiones y datos de facilidad. |
| [`guia_presentacion.md`](guia_presentacion.md) | La **guía para presentar el proyecto en la empresa** (aterrizada al Indicador IA). |
| [`espejo_azure_openai.md`](espejo_azure_openai.md) | Cómo se traduce a **Azure OpenAI / Copilot Studio** para producción interna. |

### Verificado (engine local)
`python priorizador.py --entrada casos_ejemplo.json` ordena los casos: **T-01 triage de correo = quick-win**
(impacto 74 / facilidad 100 / total 84.4), coherente con el ejemplo n=1.
```bash
python priorizador.py --entrada casos_ejemplo.json                 # baseline reproducible
python priorizador.py --entrada casos_ejemplo.json --engine openai # requiere OPENAI_API_KEY
```

Plan de construcción detallado: [`spec.md`](spec.md).
