# 00_Motor / prompts — El cerebro de Métodos y Tiempos (cadena A → B → C)

Esta es la **capa P1** del proyecto: tres prompts interconectados que **son** el motor de análisis de
métodos y tiempos. Son agnósticos de herramienta (Copilot, Claude, cualquier LLM) y portables a producción
(Copilot 365 / Copilot Studio / Power Platform). Reutilizan la lógica de los agentes SURA existentes
(**Diseñador de Procesos** → A; **Analista de Procesos para IA** → B/C), sin reinventarlos.

## La cadena

```
   Traza (Viva/Graph export · registro guiado · descripción)
            │   + perfil del cargo (opcional, should-be)
            ▼
   ┌─────────────────────┐   YAML tareas   ┌─────────────────────┐  YAML enriquecido  ┌─────────────────────┐
   │ PROMPT A            │ ───────────────▶ │ PROMPT B            │ ─────────────────▶ │ PROMPT C            │
   │ Inventario AS-IS    │                  │ Diagnóstico         │                    │ Ruteo + batería     │
   │ (Diseñador)         │                  │ (Analista)          │                    │ + caso de uso       │
   └─────────────────────┘                  └─────────────────────┘                    └─────────────────────┘
   Ficha SURA + tareas       valor/ECRS/tiempo/nivel/variación      ruteo + ahorro + batería + caso de uso MAC
            │                          │                                       │
            └──────────────► Entregable 1 SURA (8%) ◄────────────────────────┘ (batería)
                                                  └──► Entregable 2 SURA (4%) (caso de uso)
```

**Contrato entre eslabones:** el "objeto tarea" (YAML) definido en `../metodos_tiempos/rubricas.md`
(sección final). A lo crea, B lo enriquece, C lo rutea. Cada eslabón **pega como entrada el YAML del anterior**.

## Cómo ejecutarla

1. **Chat nuevo por proceso** (igual que el instructivo SURA de revisión de procesos).
2. **Prompt A:** pega `prompt_A_inventario_asis.md`, reemplaza los `{{placeholders}}` y adjunta la traza
   (export de Viva/Graph y/o el registro guiado de la persona) y el perfil del cargo si lo tienes. → Obtienes ficha + YAML.
3. **Prompt B:** pega `prompt_B_diagnostico.md` y, debajo, el **YAML de A**. → Obtienes diagnóstico + variación + YAML enriquecido.
4. **Prompt C:** pega `prompt_C_ruteo_bateria.md` y, debajo, el **YAML enriquecido de B**. → Obtienes roadmap + batería + caso de uso.
5. **Validación humana:** revisa cada salida contra tu conocimiento del proceso (la IA puede equivocarse).
   Carga la batería (E1) y el caso de uso (E2) en la APP SURA cuando esté disponible.

## Insumos que consume (rúbricas y plantillas)
- Criterios de ingeniería: [`../metodos_tiempos/rubricas.md`](../metodos_tiempos/rubricas.md)
- Salidas: [`../plantillas/ficha_proceso_SURA.md`](../plantillas/ficha_proceso_SURA.md) ·
  [`../plantillas/bateria_indicadores_SURA.md`](../plantillas/bateria_indicadores_SURA.md) ·
  [`../plantillas/caso_de_uso_MAC.md`](../plantillas/caso_de_uso_MAC.md)

## Portabilidad (stack dual)
- **Prototipo/portafolio Platzi:** correr en Claude o ChatGPT con datos **sintéticos/anonimizados** (ver `../../10_P1_Sistema_Prompts/`).
- **Producción interna SURA:** correr en **Copilot 365 / Copilot Studio**; A↔Diseñador de Procesos, B/C↔Analista de Procesos para IA. La lógica es la misma; cambia el motor de ejecución.

## Gaps conocidos (del plan)
- Formato **oficial de caso de uso MAC** pendiente (la plantilla es provisional).
- **Perfil del cargo** del n=1 ausente → el análisis de variación de B usa supuestos hasta tenerlo.
- **Task mining** no disponible aún → la traza primaria del n=1 es Viva/Graph; el YAML ya está listo para ingerir task mining después.

## Versionado
Cada prompt declara `version:` en su frontmatter. Los cambios de criterio se hacen en `rubricas.md`
(fuente de verdad) y se sube la versión del prompt afectado. Documentar el **porqué** del cambio.

- **v1.1 (2026-06-09) — A y B.** Cerraba un gap del contrato: A no exportaba `tiempo_observado_min`
  y B (que solo recibe el YAML de A) no veía las duraciones de la traza para calcular el tiempo
  estándar. Ahora A lo exporta por tarea y B lo valida. El contrato (`rubricas.md`) también declara
  `valor_just`, `ecrs_como` y `continua_a_ruteo` (B los emitía y C los consumía sin estar en el esquema).
