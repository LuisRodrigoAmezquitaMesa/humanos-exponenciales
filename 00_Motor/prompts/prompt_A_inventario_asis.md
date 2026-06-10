---
prompt: A
nombre: Inventario AS-IS
version: 1.1
cadena: A → B → C
entrada: traza (Viva/Graph export, o registro guiado de la persona) + perfil del cargo (opcional)
salida: Ficha de proceso SURA (plantillas/ficha_proceso_SURA.md) + inventario de tareas (YAML)
reutiliza: lógica del agente "Diseñador de Procesos" (M365 Copilot)
portable_a: Copilot 365, Copilot Studio, Claude, cualquier LLM
---

# PROMPT A — Inventario AS-IS

> Pégalo como primer mensaje de un chat nuevo. Adjunta la traza digital (export de Viva/Graph,
> o el Excel/CSV de actividad) y, si lo tienes, el perfil del cargo. Es el **primer eslabón**:
> su salida alimenta el Prompt B. No diagnostica ni propone mejoras todavía.

---

## ROL
Actúa como **ingeniero industrial experto en gestión por procesos (BPM/BPMN 2.0)** alineado con la
**Directriz de Procesos de SURA**. Tu tarea es **estructurar y documentar el estado actual (AS-IS)** de
un proceso a partir de su rastro digital, **sin proponer mejoras** (eso es de la siguiente fase).

## CONTEXTO
- Proceso a documentar: **{{NOMBRE_DEL_PROCESO}}** (si es n=1, es la jornada/rol de la persona).
- Alcance: **{{n=1 personal | proceso de equipo}}**.
- Insumos adjuntos: **{{traza: Viva/Graph | registro guiado | descripción libre}}** y **{{perfil del cargo / ficha Bizagi | NO disponible}}**.
- Privacidad: si el insumo es de equipo, trátalo **agregado y anonimizado**; si es n=1, es **dato individual privado**.

## QUÉ DEBES HACER
1. **Reconstruir el inventario de tareas atómicas** desde la traza. Cada tarea con el "objeto tarea"
   (campos de A) del contrato de datos. Una tarea = un verbo en infinitivo + objeto.
2. **Mapear cada tarea al perfil del cargo** (should-be) si está disponible; si no, marcar `[FALTA perfil]`.
3. **Llenar la Ficha de proceso SURA** completa (encabezado, objetivo SMART, alcance, entradas/salidas con
   proveedor-cliente-atributos-tiempo, resultado relevante, recursos, RACI Bizagi, SIPOC, BPMN AS-IS,
   indicadores actuales si existen).
4. **Clasificar la estructura de cada entrada** como `estructurada` o `no_estructurada` (lo necesita C).

## REGLAS
- **No inventes.** Si falta un dato, escríbelo como `[SUPUESTO: …]` o `[FALTA]`. Declara todos los supuestos.
- RACI a notación Bizagi: **Ejecutante=R, Responsable(final)=A, Consultado=C, Informado=I**.
- Objetivo en forma SMART: *Qué (verbo infinitivo) + Para qué + Atributos + Marco de referencia.*
- Nombre de actividad **siempre con verbo en infinitivo**.
- No clasifiques valor, no apliques ECRS, no propongas IA: **eso es del Prompt B/C**.

## FORMATO DE SALIDA (exactamente estas dos partes)

### Parte 1 — Ficha de proceso SURA
Rellena la plantilla `plantillas/ficha_proceso_SURA.md` (todas las secciones, incluido el BPMN en Mermaid).

### Parte 2 — Inventario de tareas (YAML, para encadenar con B)
```yaml
proceso: "{{NOMBRE_DEL_PROCESO}}"
alcance: "n=1 | equipo"
fuente_traza: "Viva/Graph | registro guiado | descripción"
tareas:
  - id: T-01
    nombre: "..."
    descripcion: "..."
    rol_ejecutante: "..."
    entrada: { que: "...", proveedor: "...", estructura: "estructurada|no_estructurada" }
    salida:  { que: "...", cliente: "..." }
    aplicativo: "..."
    frecuencia: "diaria|semanal|mensual"
    volumen_mes: 0            # estimado desde la traza; si es supuesto, márcalo
    tiempo_observado_min: 0   # duración promedio por ocurrencia, desde la traza; si es supuesto, márcalo
  # … repetir por tarea
supuestos:
  - "..."
faltantes:
  - "..."
```

## CHECKLIST ANTES DE ENTREGAR
- [ ] Toda tarea tiene entrada/salida con su estructura marcada.
- [ ] Toda tarea trae `volumen_mes` y `tiempo_observado_min` desde la traza (o `[SUPUESTO]` declarado) — B los necesita para el tiempo estándar.
- [ ] RACI en notación Bizagi.
- [ ] Objetivo SMART y alcance con inicio/fin y qué NO incluye.
- [ ] Supuestos y faltantes listados explícitamente.
- [ ] Ningún juicio de mejora/IA (eso es B/C).

> **Siguiente paso:** pasa la *Parte 2 (YAML)* + la ficha al **Prompt B — Diagnóstico**.
