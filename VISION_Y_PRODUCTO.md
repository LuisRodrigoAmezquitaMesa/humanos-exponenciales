# Humanos Exponenciales — Visión y producto

> **Pregunta que responde el producto:** *"Quiero adoptar automatización e inteligencia artificial en
> mis actividades y procesos… ¿por dónde empiezo?"*
>
> No es un proyecto suelto: es **sentar las bases para una adopción adecuada de IA** —para una persona y
> para una empresa— con método de ingeniería, evidencia cuantificada y respeto por las personas.

## 1. El problema

La mayoría de personas y equipos quieren usar IA, pero no saben **dónde** aplica, **qué** automatizar
primero, ni **cómo** saber si valió la pena. El resultado típico: se "automatiza el desperdicio", se compran
herramientas sin caso de uso, o se vigila a la gente en vez de aumentarla. Falta un **punto de partida
riguroso y replicable**.

## 2. La promesa — las 6 preguntas que el producto resuelve

| # | Pregunta de la persona/empresa | Cómo la responde la solución |
|---|---|---|
| 1 | ¿Por dónde empiezo? ¿Qué tengo que hacer? | Inventario AS-IS de tu jornada/proceso desde tu rastro digital (Prompt A) → un mapa claro de tareas. |
| 2 | ¿Dónde me genera valor? | Clasificación VA / NVA-N / NVA + análisis de variación vs. el perfil del cargo (Prompt B). |
| 3 | ¿En qué actividades mejoro la productividad? | Ruteo de cada tarea a Humano / Automatización / IA / Hiperautomatización con **ahorro en horas/mes** (Prompt C). |
| 4 | ¿Cómo genero bienestar con IA y automatización? | Lente de **carga y riesgo psicosocial** (demandas cuantitativas) → solo se automatiza para **descargar**, nunca para exigir más. |
| 5 | ¿Cómo potencio las capacidades de las personas? | Lo que es trabajo de criterio/liderazgo NO se reemplaza: se **potencia**; el tiempo liberado se reinvierte en valor. |
| 6 | ¿Cómo mido el antes y el después? | **Medidor de impacto**: línea base → batería de indicadores → dashboard antes/después → compromiso cuantificado. |

## 3. El recorrido del usuario (cualquier persona)

```
  1. INTERACTÚA              2. CUENTA SUS              3. LA IA EXTRAE            4. MUESTRA LA RUTA        5. MIDE EL
     con la solución            ACTIVIDADES               CANDIDATOS                de soluciones             ANTES / DESPUÉS
                               + funciones del cargo      de caso de uso            (Humano/Auto/IA/Hiper)
        │                          │                          │                          │                        │
        ▼                          ▼                          ▼                          ▼                        ▼
   App (puerta de            Prompt A                   Prompt B + lente           Prompt C                  Batería de
   entrada)                  Inventario AS-IS           psicosocial                Ruteo + ahorro            indicadores +
   [P3]                      [P1]                       Diagnóstico [P1]           Caso de uso [P1]          dashboard [P3/P5]
```

Cada etapa del recorrido **ya tiene** un componente construido o planificado (ver capas abajo). El usuario no
ve la maquinaria: ve un asistente que lo guía desde "no sé por dónde empezar" hasta "estas 3 cosas, en este
orden, te liberan ~40 h/mes y este es el indicador que lo prueba".

## 4. El motor (lo que ya existe)

El corazón es una **cadena de 3 prompts interconectados** (`00_Motor/`), agnóstica de herramienta y portable:

- **Prompt A — Inventario AS-IS:** estructura la jornada/proceso desde la traza digital (Viva/Graph) en ficha
  de proceso + inventario de tareas (contrato YAML).
- **Prompt B — Diagnóstico:** clasifica valor, mapea los **7+1 desperdicios Lean**, calcula **tiempo estándar**,
  aplica **ECRS**, asigna nivel de evolución 0–4 y hace análisis de variación.
- **Prompt C — Ruteo + batería + caso de uso:** rutea cada tarea por 4 ejes, cuantifica el ahorro, arma la
  batería de indicadores y el caso de uso de mayor impacto.

Reglas de ingeniería no negociables (de `CLAUDE.md` y `00_Motor/metodos_tiempos/rubricas.md`): **ECRS antes de
automatizar** (nunca automatizar desperdicio), 7+1 desperdicios, tiempo estándar, ruteo por volumen/
variabilidad/estructura/juicio, y **toda estimación cuantificada** (horas/mes, $/mes) con supuestos explícitos.

## 5. Las 5 capas = una sola solución

| Capa | Qué aporta al recorrido | Estado |
|---|---|---|
| **P1 — Sistema de prompts** | El cerebro de métodos y tiempos (A→B→C). | ✅ Construido (`10_P1_Sistema_Prompts/`) |
| **P2 — Automatización** | La **rutina semanal** que ejecuta el motor sobre tu traza, sin intervención. | Planificado (`20_P2_…`) |
| **P3 — App web** | La **puerta de entrada**: cuentas tus actividades, cargas las funciones del cargo y ves el **dashboard antes/después**. | Planificado (`30_P3_…`) |
| **P4 — Agente + MCP** | Conexión a **datos reales** (Microsoft Graph/Viva): deja de depender de exports manuales. | Planificado (`40_P4_…`) |
| **P5 — LLM vía API** | **Prioriza** los casos de uso de forma autónoma (impacto × facilidad) y prepara la presentación. | Planificado (`50_P5_…`) |

## 6. El medidor de impacto (antes / después) — capacidad transversal

La gran promesa del objetivo 3 es **medir el impacto real de la IA**. Se logra encadenando:

1. **Línea base** — el diagnóstico (Prompt B) fija el punto de partida (p. ej. *28% del tiempo en trabajo de valor*).
2. **Batería de indicadores** — ≤5 indicadores SMART, cada uno etiquetado **Persona** vs. **Agente/Tecnología**.
3. **Dashboard antes/después** (P3) — compara línea base contra el dato tras implementar.
4. **Compromiso cuantificado** (caso de uso) — *p. ej. 12.65 h/mes liberadas en el triage de correo (T-01)*.
5. **Priorización autónoma** (P5) — ordena los casos por impacto × facilidad contra criterios de negocio.

> Ejemplo de referencia (jornada sintética de un coordinador, `10_P1/ejemplo_n1_sintetico.md`): de **~86 h/mes**
> de jornada, **~40 h/mes (~46%) son recuperables**, subiendo el trabajo de valor del 28% hacia 45–50%. Las
> cifras del usuario real saldrán de su export de Viva/Graph.

## 7. Principios de diseño (siempre)

- **ECRS antes de automatizar.** Eliminar → Combinar → Reordenar → Simplificar. Nunca automatizar desperdicio.
- **Aumentar a las personas, no vigilarlas.** La IA descarga trabajo y reduce carga; no exige más velocidad ni control.
- **Bienestar primero.** Si la sobrecarga viene de falta de personal o metas mal dimensionadas, eso se arregla
  con gestión, no con tecnología (ver `90_Psicosocial/`).
- **Privacidad por diseño.** Dato individual **privado**; dato de equipo **agregado y anonimizado** (tamaño
  mínimo de grupo). Empezar por el **piloto personal (n=1)**.
- **Cuantificar, no opinar.** Toda recomendación trae número + supuesto. La **base de evidencia**
  (`Estado_del_Arte_Adopcion_IA/`) está **poblada con 11 estudios** (8 RCT/causal Tier-1 + 3 reportes de
  industria: RPA, gestión del cambio y seguros) con su contraevidencia; cada decisión de diseño se ata a ellos
  en `aplicacion_evidencia.md`. Las cifras del piloto
  son **supuestos** que caen dentro de los rangos observados, a validar con datos reales. **Prohibido inventar citas.**
- **Bienestar operacionalizado, no decorativo.** La lente psicosocial (`90_Psicosocial/`) está incrustada en el
  motor (`00_Motor/metodos_tiempos/rubricas.md` §8): clasifica candidatura, bloquea "no automatizar como
  primera respuesta" y exige salvaguardas.
- **Stack dual.** Prototipar con herramientas abiertas; mantener la lógica **portable** a Microsoft 365 / Power Platform para producción.

## 8. Plan de validación (probar que funciona)

Se prueba la solución de **punta a punta** con necesidades reales:

- **Necesidad de trabajo (ancla):** la **jornada del líder/coordinador** (correo + reuniones + seguimiento de
  compromisos). Se corre A→B→C con la traza real, se implementa el caso de uso de mayor impacto y se mide el
  antes/después en horas/mes.
- **Necesidad personal (ligera):** un proceso personal recurrente, para demostrar que el método **no es solo
  corporativo** y que cualquier persona puede usarlo.

**Criterio de éxito:** la solución produce, para un caso real, (a) un inventario y diagnóstico cuantificados,
(b) una ruta priorizada de intervención, y (c) un indicador con línea base y meta que permita ver el impacto
después de implementar.

## 9. Dónde vive cada cosa

- Motor: [`00_Motor/`](00_Motor/) · P1: [`10_P1_Sistema_Prompts/`](10_P1_Sistema_Prompts/)
- Capas: `20_P2_Automatizacion_Rutina/` · `30_P3_App_Web_Inventario/` · `40_P4_Agente_MCP/` · `50_P5_LLM_API_Priorizacion/`
- Base de evidencia (11 estudios + aplicación): [`80_Informacion_Base/Estado_del_Arte_Adopcion_IA/`](80_Informacion_Base/Estado_del_Arte_Adopcion_IA/) · Bienestar (en el motor §8): [`90_Psicosocial/`](90_Psicosocial/)
- Aplicación interna SURA: [`60_Indicador_IA/00_CHARTER_INDICADOR_IA.md`](60_Indicador_IA/00_CHARTER_INDICADOR_IA.md)
