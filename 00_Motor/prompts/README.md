# 00_Motor / prompts — El cerebro de Métodos y Tiempos (cadena A → B → C)

Esta es la **capa P1** del proyecto: tres prompts interconectados que **son** el motor de análisis de
métodos y tiempos (la disciplina de medir cómo se trabaja y cuánto toma, para mejorarlo). Son agnósticos
de herramienta (Copilot, Claude, ChatGPT, Gemini, cualquier LLM) y aplicables a **cualquier persona o
empresa**: no dependen de software ni de formatos corporativos.

## La cadena

```
   Insumo (traza digital · registro guiado · descripción del proceso)
            │   + perfil del cargo (opcional, el "should-be": lo esperado del rol)
            ▼
   ┌─────────────────────┐   YAML tareas   ┌─────────────────────┐  YAML enriquecido  ┌─────────────────────┐
   │ PROMPT A            │ ───────────────▶ │ PROMPT B            │ ─────────────────▶ │ PROMPT C            │
   │ Inventario AS-IS    │                  │ Diagnóstico         │                    │ Ruteo + batería     │
   │ (estado actual)     │                  │ (valor/tiempos/ECRS)│                    │ + caso de uso       │
   └─────────────────────┘                  └─────────────────────┘                    └─────────────────────┘
   Ficha de proceso + tareas      valor/desperdicios/tiempo estándar          ruteo + ahorro + indicadores
            │                          │                                       │
            └────────────► Análisis del proceso + batería ◄───────────────────┘
                                              └──► Caso(s) de uso priorizables
```

**Contrato entre eslabones:** el "objeto tarea" (YAML) definido en `../metodos_tiempos/rubricas.md`
(sección final). A lo crea, B lo enriquece, C lo rutea. Cada eslabón **pega como entrada el YAML del anterior**.

## Cómo ejecutarla

1. **Prepara tu insumo.** Si no sabes qué entregar o cómo construirlo, lee la
   [**Guía de insumos**](../GUIA_DE_INSUMOS.md) (qué es la traza digital, cómo obtenerla en tu
   ecosistema, y cómo describir tu proceso si nunca lo has documentado).
2. **Chat nuevo por proceso.** Pega `prompt_A_inventario_asis.md`, reemplaza los `{{placeholders}}`
   y adjunta tu insumo (y el perfil del cargo si lo tienes). → Obtienes ficha + YAML.
3. **Prompt B:** pega `prompt_B_diagnostico.md` y, debajo, el **YAML de A**. → Obtienes diagnóstico + variación + YAML enriquecido.
4. **Prompt C:** pega `prompt_C_ruteo_bateria.md` y, debajo, el **YAML enriquecido de B**. → Obtienes roadmap + batería + caso de uso.
5. **Validación humana:** revisa cada salida contra tu conocimiento del proceso (la IA puede equivocarse)
   antes de presentar o implementar nada.

## Insumos que consume (rúbricas y plantillas)
- Criterios de ingeniería: [`../metodos_tiempos/rubricas.md`](../metodos_tiempos/rubricas.md)
- Salidas: [`../plantillas/ficha_proceso.md`](../plantillas/ficha_proceso.md) ·
  [`../plantillas/bateria_indicadores.md`](../plantillas/bateria_indicadores.md) ·
  [`../plantillas/caso_de_uso.md`](../plantillas/caso_de_uso.md)

## Portabilidad (stack dual)
- **Prototipo / uso personal:** correr en Claude, ChatGPT o Gemini con datos **propios o sintéticos**
  (ver `../../10_P1_Sistema_Prompts/`).
- **Uso corporativo:** correr en el asistente del ecosistema de tu empresa (p. ej. **Copilot 365 /
  Copilot Studio** en Microsoft, o Gemini en Google Workspace). La lógica es la misma; cambia el motor
  de ejecución.

## Gaps conocidos
- **Perfil del cargo ausente** → el análisis de variación de B usa supuestos hasta tenerlo (decláralo).
- **Task mining** (captura automática a nivel de clic) suele no estar disponible → la traza primaria es
  el calendario/correo + el registro guiado; el YAML ya está listo para ingerir task mining después.
- Si tu organización tiene **formatos propios** (ficha de proceso, casos de uso), las plantillas de
  `../plantillas/` se trasladan fácil.

## Versionado
Cada prompt declara `version:` en su frontmatter. Los cambios de criterio se hacen en `rubricas.md`
(fuente de verdad) y se sube la versión del prompt afectado. Documentar el **porqué** del cambio.

- **v1.2 (2026-06-10) — A, B y C.** Generalización: roles sin sesgo de profesión ("experto en gestión
  por procesos"), insumos de entrada estándar (traza digital, registro guiado, descripción, relato,
  transcripción o procedimientos — sin formatos corporativos), RACI y siglas explicadas, herramientas
  abiertas a cualquier ecosistema, y nueva [Guía de insumos](../GUIA_DE_INSUMOS.md).
- **v1.1 (2026-06-09) — A y B.** Cerraba un gap del contrato: A no exportaba `tiempo_observado_min`
  y B (que solo recibe el YAML de A) no veía las duraciones de la traza para calcular el tiempo
  estándar. Ahora A lo exporta por tarea y B lo valida. El contrato (`rubricas.md`) también declara
  `valor_just`, `ecrs_como` y `continua_a_ruteo`.
