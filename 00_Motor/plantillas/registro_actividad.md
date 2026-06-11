# Plantilla — Registro guiado de actividad (insumo de estructura para el Prompt A)

> **Para qué:** aportar la **estructura** que la traza digital no ve — qué tareas existen, su
> entregable, volumen y nivel de juicio. **No es un diario de tiempos.** Los **tiempos los propone el sistema
> desde Viva** y tú los **confirmas/ajustas**.
>
> **Cómo se usa (dos momentos, bajo esfuerzo):**
> 1. **Registro guiado único** (~15–20 min, una vez por proceso): llenas la estructura de abajo.
> 2. **Confirmación periódica ligera** (~5 min): cada cierto tiempo revisas los tiempos/volúmenes que el
>    sistema estimó desde tu traza digital y los validas o corriges.
>
> ¿No sabes qué es la traza digital o cómo obtenerla en tu ecosistema? Lee [`../GUIA_DE_INSUMOS.md`](../GUIA_DE_INSUMOS.md).
>
> Principio: **la percepción engaña** (METR 2025) → lo que escribas a mano de tiempos es `[SUPUESTO]` hasta
> triangularlo con la traza. Privacidad: tu dato es **privado**; al escalar a equipo, **agregado y anonimizado**.

## 0. Encabezado
| Campo | Valor |
|---|---|
| Proceso / jornada | |
| Rol | |
| Alcance | n=1 personal |
| Perfil del cargo adjunto | sí / no |

## 1. Tus actividades (la estructura — esto solo lo sabes tú)
Una fila por tarea. **Tiempo:** déjalo vacío si el sistema lo estima desde Viva; si lo pones tú, va como supuesto.

| # | Actividad (verbo + objeto) | Entregable / salida | ¿Para quién? | Aplicativo | Frecuencia | Volumen/mes | ¿Requiere criterio/decisión? (Alto/Bajo) | Tiempo aprox. (opcional, supuesto) | ¿Te genera presión/sobretiempo? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | diaria/semanal/mensual | | | | sí/no |
| 2 | | | | | | | | | |
| … | | | | | | | | | |

## 2. Confirmación de tiempos (el sistema propone, tú validas)
> Se llena en la **confirmación periódica**. El sistema precarga la columna "Estimado (Viva)"; tú ajustas.

| # | Actividad | Estimado por el sistema (Viva) | Tu ajuste | ¿Por qué difiere? |
|---|---|---|---|---|
| 1 | | … min | | |

## 3. Contexto para el diagnóstico (opcional pero útil)
- ¿Qué te roba más horas y desearías no hacer? …
- ¿Dónde sientes que tu criterio/liderazgo sí agrega valor y NO debería automatizarse? …
- ¿Hay sobrecarga que venga de **falta de personal / metas / cultura** (no de la tarea)? … *(→ §8: "no automatizar como primera respuesta")*

---

## Mapeo al objeto-tarea (contrato con el Prompt A)
Cada fila de §1 + §2 alimenta el `tareas:` del Prompt A:
`nombre`←Actividad · `salida`←Entregable · `entrada/aplicativo/frecuencia/volumen_mes` · `tiempo_observado_min`←Estimado(Viva) ó tu ajuste (si es a mano, `[SUPUESTO]`) · señales de juicio y presión → ayudan a §1 valor, §5 ruteo y §8 bienestar.

> **Fuente futura (mismo mapeo):** cuando exista **task mining** (Power Automate), sus salidas se normalizan a
> este mismo objeto-tarea y complementan el llenado manual.
