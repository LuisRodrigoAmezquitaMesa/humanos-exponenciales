# Espejo a Azure OpenAI / Copilot Studio — la misma priorización, en producción interna

> El prototipo del reto usa la **API de OpenAI** (curso Ruta 6) con salida estructurada. **En producción
> interna la misma lógica corre en Azure OpenAI o como una acción de Copilot Studio.** Cambia el endpoint, no la rúbrica.

## Equivalencias

| Prototipo (reto · OpenAI API) | Producción corporativa (M365/Azure) |
|---|---|
| `https://api.openai.com/v1/chat/completions` | **Azure OpenAI** (deployment del modelo en el tenant) |
| `response_format: json_schema` (salida estructurada) | Structured outputs de Azure OpenAI (mismo esquema) |
| `priorizador.py --engine openai` | **Acción** de Copilot Studio / Power Automate que llama Azure OpenAI |
| Entrada `casos_ejemplo.json` (del motor) | Casos desde **Dataverse** (tabla `use_cases` de P3) |
| Salida ranking (Markdown/JSON) | Escribe `score_impacto`/`score_facilidad`/`cuadrante` en Dataverse + **Power BI** |

## Por qué hay un motor `local` además del LLM
- **`--engine local`** (determinista): baseline reproducible y verificable sin red — útil para CI, para
  auditar la rúbrica y para no depender del LLM cuando el criterio es claro.
- **`--engine openai`**: el LLM aporta matiz (lee descripciones, pondera las 5 dimensiones) cuando los casos
  son ambiguos. La rúbrica (impacto 0.6 / facilidad 0.4, cuadrante 2×2) es **la misma** en ambos.

## Gobierno
- Se priorizan **casos de uso** (descripciones de proceso), no datos personales → dato individual privado.
- En un tenant corporativo, Azure OpenAI vive dentro de la organización (datos no salen); aplican DLP y el catálogo de modelos aprobados.

## Por qué dos endpoints
- **OpenAI API:** rápido para el prototipo y para demostrar el curso de la ruta (versatilidad).
- **Azure OpenAI / Copilot Studio:** producción dentro de M365, con gobierno e integración a Dataverse/Power BI.
  La **rúbrica de priorización es idéntica**; portar es cambiar credenciales y endpoint.
