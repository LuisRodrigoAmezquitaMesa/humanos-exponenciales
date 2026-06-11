# Humanos Exponenciales

Una solución punta a punta —replicable por **cualquier persona o empresa**— para **adoptar IA y
automatización con método**: analizar procesos con ingeniería de métodos y tiempos, plantear indicadores,
identificar dónde aplica IA vs. dónde reforzar a las personas, y **medir el impacto antes/después**.

> Responde la pregunta: *"Quiero adoptar automatización e IA en mis actividades, ¿por dónde empiezo?"*

## Empieza por aquí
- 🎯 **[VISION_Y_PRODUCTO.md](VISION_Y_PRODUCTO.md)** — el propósito, el recorrido del usuario y el medidor de impacto.
- 🧠 **[`00_Motor/`](00_Motor/)** — el cerebro: cadena de prompts **A→B→C**, rúbricas de métodos y tiempos, plantillas.
- 🧭 **[`00_Motor/GUIA_DE_INSUMOS.md`](00_Motor/GUIA_DE_INSUMOS.md)** — **si eres nuevo, empieza aquí**: qué entregarle al Prompt A, cómo obtener tu traza digital en cualquier ecosistema, cómo documentar tu proceso desde cero, y el glosario de siglas.
- 🏅 **[70_Reto_Platzi/00_PORTAFOLIO_RETO.md](70_Reto_Platzi/00_PORTAFOLIO_RETO.md)** — portafolio de 5 capas + matriz de cobertura de cursos.

## Las 5 capas de la solución
| Capa | Carpeta | Qué aporta | Estado |
|---|---|---|---|
| P1 — Sistema de prompts | [`10_P1_Sistema_Prompts/`](10_P1_Sistema_Prompts/) | El cerebro de métodos y tiempos (A→B→C) | ✅ |
| P2 — Automatización | [`20_P2_Automatizacion_Rutina/`](20_P2_Automatizacion_Rutina/) | La rutina semanal que ejecuta el motor | 🛠️ runner + n8n |
| P3 — App web | [`30_P3_App_Web_Inventario/`](30_P3_App_Web_Inventario/) | Puerta de entrada + dashboard antes/después | 🛠️ demo + schema |
| P4 — Agente + MCP | [`40_P4_Agente_MCP/`](40_P4_Agente_MCP/) | Conexión a datos reales (calendario/correo vía API) | 🛠️ MCP + skill |
| P5 — LLM vía API | [`50_P5_LLM_API_Priorizacion/`](50_P5_LLM_API_Priorizacion/) | Priorización autónoma de casos de uso | 🛠️ priorizador |

## Material de soporte
- 📚 [`80_Informacion_Base/Estado_del_Arte_Adopcion_IA/`](80_Informacion_Base/Estado_del_Arte_Adopcion_IA/) — base de evidencia: **11 estudios** (matriz + fichas; incl. RPA, gestión del cambio y seguros) y `aplicacion_evidencia.md` (evidencia → decisiones).
- 🧘 **Lente de bienestar** operacionalizada en [`00_Motor/metodos_tiempos/rubricas.md`](00_Motor/metodos_tiempos/rubricas.md) §8: candidatura por carga psicosocial + gate "no automatizar como primera respuesta" + salvaguardas.
- 📋 La actividad se alimenta de la **traza digital + registro guiado** (ver [`00_Motor/plantillas/registro_actividad.md`](00_Motor/plantillas/registro_actividad.md) y la [guía de insumos](00_Motor/GUIA_DE_INSUMOS.md)).

## Verificación
```bash
python -m unittest discover -s tests          # núcleo P5 + carga del motor (offline, sin API)
python 20_P2_Automatizacion_Rutina/runner.py --entrada 20_P2_Automatizacion_Rutina/entrada_ejemplo.json --dry-run
```
Runners y priorizador son **solo stdlib** (no requieren instalar nada). El MCP de P4 requiere `pip install "mcp[cli]"`.

## Principios (siempre)
ECRS antes de automatizar (Eliminar → Combinar → Reordenar → Simplificar) · 7+1 desperdicios Lean ·
todo impacto **cuantificado** (h/mes, $/mes) · **aumentar a las personas, no vigilarlas** · privacidad
por diseño (dato individual privado, equipo agregado/anonimizado) · **stack dual** (prototipo con
herramientas abiertas ↔ producción en el ecosistema de tu empresa).
