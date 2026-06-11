# Guía de insumos — qué entregarle al Prompt A y cómo conseguirlo

> Para correr la cadena A→B→C solo necesitas **una cosa**: información sobre cómo trabajas.
> Esta guía te muestra las opciones de la más automática a la más manual, cómo obtener cada una
> en tu ecosistema, y cómo describir tu proceso si **nunca has documentado uno**. Al final hay un
> **glosario** con todas las siglas del proyecto.

## 1. Las opciones de insumo (elige la que tengas a mano)

| # | Insumo | Qué es | Esfuerzo | Calidad del dato |
|---|---|---|---|---|
| 1 | **Traza digital** | El registro que ya dejan tus herramientas: reuniones del calendario, volumen de correos, registros de tiempo. | Bajo (exportar) | Alta (objetiva) |
| 2 | **Registro guiado** | Llenas una tabla con tus actividades una sola vez (~15–20 min): [`plantillas/registro_actividad.md`](plantillas/registro_actividad.md). | Medio | Alta (tú sabes lo que haces) |
| 3 | **Descripción o relato** | Escribes (o dictas) cómo es tu semana típica: qué haces, con qué frecuencia, cuánto te toma. | Bajo | Media (la percepción engaña) |
| 4 | **Transcripción** | Grabas 10 minutos contándole a alguien tu proceso y transcribes el audio. | Bajo | Media |
| 5 | **Documentos existentes** | Procedimientos, instructivos, manuales de funciones o el perfil de tu cargo. | Bajo (adjuntar) | Media (suelen estar desactualizados) |

**Lo ideal es combinar**: una fuente objetiva (1) + tu conocimiento (2 o 3). Los tiempos que escribas
"de memoria" se marcan como `[SUPUESTO]` y se validan después contra la traza — la percepción del
tiempo propio suele fallar.

## 2. ¿Qué es la "traza digital" y cómo la obtengo?

Es el **rastro medible** que tu trabajo deja en las herramientas digitales: cuánto tiempo pasas en
reuniones, cuántos correos gestionas, qué bloques de concentración tienes. No requiere vigilancia:
son datos que **ya existen** y son **tuyos**.

### En Microsoft 365 (el caso "Viva/Graph" que verás en este repo)
- **Viva Insights** (si tu empresa lo licenció): app *Viva Insights* en Teams u Outlook → muestra horas
  de reunión, tiempo de correo, bloques de foco. Copia/exporta tus cifras personales.
- **Calendario de Outlook:** exporta tu calendario a CSV (Archivo → Abrir y exportar) o copia la vista
  semanal: cada reunión trae duración y frecuencia.
- **Microsoft Graph** (vía técnica, lo usa la capa P4): la API (interfaz de programación) con la que
  una app autorizada puede leer tu calendario y los **metadatos** del correo (cuántos, cuándo — no el
  contenido). Requiere permisos de solo lectura y tu consentimiento.

### En Google Workspace
- **Time Insights de Google Calendar** (panel lateral del calendario): desglose de horas en reuniones.
- **Google Takeout:** exporta tu calendario (.ics) y métricas de Gmail.

### En cualquier ecosistema
- **Apps de registro de tiempo:** Toggl, Clockify, RescueTime, ActivityWatch (gratuita y de código
  abierto) — registran en qué aplicaciones/tareas se va tu tiempo.
- **A mano:** una semana anotando en una hoja qué hiciste por bloques de 30 min también es una traza.

### Formato mínimo que espera el motor
Una lista de actividades con estos campos (en CSV, JSON, Excel o texto — el Prompt A lo estructura):

```
actividad              | aplicativo | frecuencia | duracion_min_prom | volumen_mes
Depurar correo         | Outlook    | diaria     | 60                | 22
Reporte semanal        | Excel      | semanal    | 120               | 4
```

## 3. ¿Nunca has documentado un proceso? Empieza así

Un **proceso** es solo una secuencia de actividades que convierte una entrada en una salida con valor.
Para el Prompt A no necesitas diagramas ni teoría — necesitas **contar bien lo que haces**:

1. **Lista tus actividades** como *verbo + objeto*: "Revisar facturas", "Agendar reuniones",
   "Responder consultas del equipo". Una tarea = una acción concreta.
2. **Para cada una, responde 6 preguntas:**
   - ¿Qué recibes para hacerla y de quién? (la *entrada* y su *proveedor*)
   - ¿Qué entregas y a quién? (la *salida* y su *cliente*)
   - ¿Con qué herramienta la haces? (Excel, correo, un sistema…)
   - ¿Cada cuánto? (diaria / semanal / mensual) y ¿cuántas veces al mes?
   - ¿Cuánto te toma cada vez, aproximadamente?
   - ¿Requiere tu criterio/decisión, o es mecánica?
3. **Escríbelo como te salga** — tabla, lista o párrafo. Ejemplo de relato perfectamente válido:
   > "Todos los días dedico como una hora a depurar el correo. Los lunes armo el reporte de avance,
   > me toma unas dos horas porque junto datos de cuatro fuentes. Cada semana hago seguimiento a los
   > compromisos de las actas, una hora y media…"

Con eso el Prompt A reconstruye el inventario formal (ficha de proceso, tareas, RACI). Lo que no
sepas, el prompt lo marcará como `[FALTA]` o `[SUPUESTO]` — eso es normal y esperado.

## 4. Glosario de siglas y términos del proyecto

| Sigla / término | Significado |
|---|---|
| **AS-IS** | "Tal como es": el estado actual del proceso, antes de mejorarlo. |
| **API** | Interfaz de programación: la "puerta" por la que una app habla con otra. |
| **BPM** | *Business Process Management*: gestión por procesos de negocio. |
| **BPMN** | Notación estándar para diagramar procesos. |
| **ECRS** | Eliminar → Combinar → Reordenar → Simplificar: mejora el proceso **antes** de automatizar. |
| **FV** | Factor de valoración: ajuste por ritmo de trabajo al calcular tiempos (por defecto 1.0). |
| **KPI / indicador** | Métrica clave para medir desempeño (con fórmula, meta y fuente). |
| **Lean** | Filosofía de mejora que elimina desperdicios (lo que no agrega valor). |
| **LLM** | Modelo de lenguaje grande (Claude, ChatGPT, Gemini, Copilot…). |
| **MCP** | *Model Context Protocol*: estándar para conectar un agente de IA con datos y herramientas. |
| **n=1** | Piloto personal: el análisis aplicado a una sola persona (tú) antes de escalar. |
| **NVA / NVA-N / VA** | Clasificación de valor de una tarea: No agrega Valor / No agrega valor pero es Necesaria / agrega Valor. |
| **RACI** | Matriz de responsabilidades: **R**esponsable de ejecutar, **A**probador, **C**onsultado, **I**nformado. |
| **RLS** | *Row-Level Security*: seguridad por filas en una base de datos (cada quien ve solo lo suyo). |
| **RPA** | Automatización robótica de procesos: software que repite tareas de pantalla/teclado. |
| **should-be** | Lo que el rol "debería" hacer según su perfil de cargo (contraste con lo real). |
| **SIPOC** | Vista resumen del proceso: **S**uppliers (proveedores), **I**nputs, **P**rocess, **O**utputs, **C**ustomers. |
| **SMART** | Objetivo específico, medible, alcanzable, relevante y con plazo. |
| **Task mining** | Captura automática de tareas a nivel de clic/aplicación. |
| **TE / TO / TN** | Tiempo estándar / observado / normal: `TE = TO × FV × (1 + suplementos)`. |
| **Traza digital** | El rastro medible de tu trabajo en las herramientas (ver §2). |
| **Suplementos** | Holgura por fatiga/interrupciones al calcular el tiempo estándar (por defecto 15%). |

> **Privacidad, siempre:** tu dato individual es **privado**; al escalar a un equipo, los datos se
> usan **agregados y anonimizados** (con tamaño mínimo de grupo). La meta es **aumentar a las
> personas, no vigilarlas**.
