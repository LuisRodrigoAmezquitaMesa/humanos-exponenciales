# P5 — Spec de construcción (LLM vía API)

> **Estado (construido):** `priorizador.py` (engine local **verificado** + engine OpenAI con salida
> estructurada) ✅ · `casos_ejemplo.json` ✅ · `guia_presentacion.md` ✅ · `espejo_azure_openai.md` ✅.
> **Verificado:** engine local ordena los 4 casos (T-01 = quick-win, total 84.4). **Pendiente:** corrida
> con `OPENAI_API_KEY`, wire a P3 (`use_cases`) y endpoint/servicio desplegado.

## Objetivo
Un servicio que prioriza casos de uso de forma autónoma y reproducible (impacto × facilidad contra las 5
dimensiones de negocio), con salida estructurada, y una guía para presentarlo internamente.

## Entrada / Salida
- **Entrada:** lista de casos de uso (JSON/YAML) con: nombre, proceso de origen, tarea atacada, ruteo,
  ahorro_h_mes, ahorro_cop_mes, dimensión(es) de impacto, nivel de evolución actual→objetivo.
- **Salida (JSON estructurado):** por caso → `score_impacto (0-100)`, `score_facilidad (0-100)`,
  `cuadrante ∈ {quick-win, apuesta, incremental, descartar}`, `justificacion`, y un **ranking** global.

## Rúbrica de puntuación
- **Impacto:** suma ponderada de las 5 dimensiones (eficiencia operativa, reducción del gasto, servicio,
  cumplimiento normativo, talento) + magnitud del ahorro (h/mes, $/mes).
- **Facilidad:** complejidad técnica, disponibilidad de datos, nivel de evolución actual, capacidad del equipo
  (capacidad digital real del equipo), gobierno/privacidad.
- **Cuadrante:** impacto Alto/Bajo × facilidad Fácil/Complejo → matriz 2×2.

## Pasos de implementación
1. **Definir el esquema de salida** (JSON Schema) y usar *structured outputs* del API.
2. **Escribir el system prompt** con la rúbrica (reusar criterios de `../00_Motor/plantillas/caso_de_uso.md` §Priorización).
3. **Endpoint** (función serverless o script): recibe casos → llama al LLM → valida el JSON → devuelve ranking.
4. **Integración:** leer `use_cases` de Supabase (P3); escribir el `score`/`cuadrante` de vuelta.
5. **Guía de presentación:** plantilla de pitch interno (problema → método → casos priorizados → impacto cuantificado → siguiente paso 2027).

## Espejo a producción
- Reemplazar OpenAI por **Azure OpenAI** (mismo esquema) o exponer la rúbrica como **acción en Copilot Studio**.

## Definition of Done
- [x] Recibe ≥2 casos y devuelve ranking + cuadrante con justificación (engine local verificado sobre 4 casos).
- [x] Puntuación **reproducible** (engine local determinista; engine OpenAI con `json_schema` strict).
- [x] Guía de presentación interna lista (`guia_presentacion.md`).
- [x] Espejo a Azure OpenAI / Copilot Studio documentado.
- [ ] Corrida con `OPENAI_API_KEY` (engine openai) e integración con P3 (`use_cases`).
- [ ] Endpoint/demo pública + descripción del problema.

## Gaps / supuestos
- Pesos de las 5 dimensiones: usar los criterios de negocio cuando se formalicen; mientras tanto, pesos por defecto documentados.
- Capacidad digital del equipo: si no hay dato, marcar como supuesto.
