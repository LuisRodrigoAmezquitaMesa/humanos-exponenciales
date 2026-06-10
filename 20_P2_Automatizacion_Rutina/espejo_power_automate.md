# Espejo a Power Automate — la misma rutina, en producción interna (SURA)

> El prototipo del reto corre en n8n / runner local. **En producción interna la misma lógica vive en
> Power Automate + Azure OpenAI/Copilot.** Cambia el motor de ejecución, no la lógica (stack dual).

## Equivalencias de nodos

| Paso (runner / n8n) | Power Automate (cloud flow) |
|---|---|
| Trigger semanal (`scheduleTrigger`) | **Recurrence** (frecuencia: semanal) |
| Config con prompts + traza | **Compose** (o variables) que cargan los prompts del motor desde **SharePoint/Dataverse** |
| Obtener traza | **Get items / Get file content** (Viva/Graph export) — en el futuro lo entrega P4 |
| HTTP a la API de Claude (Prompt A) | **HTTP** o conector **Azure OpenAI** / **Copilot** — system = prompt_A, user = traza |
| HTTP Prompt B (input = salida A) | misma acción; user = salida del paso anterior (`outputs(...)`) |
| HTTP Prompt C (input = salida B) | misma acción; user = salida del paso anterior |
| Resultado (Markdown) | **Create file** (SharePoint) + **Send an email (V2)** + **Update row** (Dataverse, alimenta P3) |

## Notas de implementación
- **Encadenamiento:** cada acción usa la salida de la anterior (`body('Prompt_A')?['content']`), igual que el
  contrato YAML A→B→C. No se pierde información entre pasos.
- **Credenciales:** la clave de la API se guarda como **conexión segura** / variable de entorno de la solución,
  nunca en el flujo en claro.
- **Gobernanza:** el flujo vive en una **solución de Power Platform** (entorno gestionado); DLP aplica.
- **Privacidad:** dato individual privado; al escalar a equipo, agregado y anonimizado (ver `../CLAUDE.md`).
- **Validación humana:** el resultado se revisa antes de cargar la batería (E1) y el caso de uso (E2) en la APP.

## Por qué dos motores
- **n8n / runner:** rápido para el prototipo y la demo pública (datos sintéticos), sin fricción de licencias.
- **Power Automate:** producción dentro del ecosistema M365 de SURA, con gobierno, conectores nativos y
  trazabilidad corporativa. La **lógica del motor (`00_Motor/`) es idéntica** en ambos.
