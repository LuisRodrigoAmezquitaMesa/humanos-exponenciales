# Humanos Exponenciales

Una solución punta a punta —replicable a personas y empresas— para **adoptar IA y automatización con método**:
analizar procesos con ingeniería de métodos y tiempos, plantear indicadores, identificar dónde aplica IA vs.
dónde reforzar a las personas, y **medir el impacto antes/después**.

> Responde la pregunta: *"Quiero adoptar automatización e IA en mis actividades, ¿por dónde empiezo?"*

## Empieza por aquí
- 🎯 **[VISION_Y_PRODUCTO.md](VISION_Y_PRODUCTO.md)** — el propósito, el recorrido del usuario y el medidor de impacto.
- 🧠 **[`00_Motor/`](00_Motor/)** — el cerebro: cadena de prompts **A→B→C**, rúbricas de métodos y tiempos, plantillas.
- 🏢 **[60_Indicador_IA/00_CHARTER_INDICADOR_IA.md](60_Indicador_IA/00_CHARTER_INDICADOR_IA.md)** — encuadre y plan del proyecto (E1/E2/E3, 30-sep-2026).
- 🏅 **[70_Reto_Platzi/00_PORTAFOLIO_RETO.md](70_Reto_Platzi/00_PORTAFOLIO_RETO.md)** — portafolio de 5 capas + matriz de cobertura de cursos.

## Las 5 capas de la solución
| Capa | Carpeta | Qué aporta | Estado |
|---|---|---|---|
| P1 — Sistema de prompts | [`10_P1_Sistema_Prompts/`](10_P1_Sistema_Prompts/) | El cerebro de métodos y tiempos (A→B→C) | ✅ |
| P2 — Automatización | [`20_P2_Automatizacion_Rutina/`](20_P2_Automatizacion_Rutina/) | La rutina semanal que ejecuta el motor | 🛠️ runner + n8n |
| P3 — App web | [`30_P3_App_Web_Inventario/`](30_P3_App_Web_Inventario/) | Puerta de entrada + dashboard antes/después | 🛠️ demo + schema |
| P4 — Agente + MCP | [`40_P4_Agente_MCP/`](40_P4_Agente_MCP/) | Conexión a datos reales (Graph/Viva) | 🛠️ MCP + skill |
| P5 — LLM vía API | [`50_P5_LLM_API_Priorizacion/`](50_P5_LLM_API_Priorizacion/) | Priorización autónoma de casos de uso | 🛠️ priorizador |

## Material de soporte
- 📚 [`80_Informacion_Base/Estado_del_Arte_Adopcion_IA/`](80_Informacion_Base/Estado_del_Arte_Adopcion_IA/) — base de evidencia: **11 estudios** (matriz + fichas; incl. RPA, gestión del cambio y seguros) y `aplicacion_evidencia.md` (evidencia → decisiones).
- 🧘 [`90_Psicosocial/`](90_Psicosocial/) — lente de bienestar **operacionalizada** en `00_Motor/.../rubricas.md` §8 (candidatura + gate "no automatizar" + salvaguardas).
- 📂 [`60_Indicador_IA/`](60_Indicador_IA/) · [`80_Informacion_Base/`](80_Informacion_Base/) — material del indicador y guías. _(Sin `Datasets/`: la actividad se alimenta de Viva/Graph + registro guiado; ver [`00_Motor/plantillas/registro_actividad.md`](00_Motor/plantillas/registro_actividad.md).)_

## Verificación
```bash
python -m unittest discover -s tests          # núcleo P5 + carga del motor (offline, sin API)
python 20_P2_Automatizacion_Rutina/runner.py --entrada 20_P2_Automatizacion_Rutina/entrada_ejemplo.json --dry-run
```
Runners y priorizador son **solo stdlib**. El MCP de P4 requiere `pip install "mcp[cli]"`.

## Principios (siempre)
ECRS antes de automatizar · 7+1 desperdicios · todo impacto **cuantificado** (h/mes, $/mes) · **aumentar a las
personas, no vigilarlas** · privacidad por diseño (dato individual privado, equipo agregado/anonimizado) ·
**stack dual** (prototipo abierto ↔ producción en M365/Power Platform).

> Contexto permanente y reglas operativas en [`CLAUDE.md`](CLAUDE.md).
