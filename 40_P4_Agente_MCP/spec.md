# P4 — Spec de construcción (Agente + MCP)

> **Estado (construido):** `graph_trace.py` (obtener traza; mock verificado) ✅ · `mcp_trace_server.py`
> (servidor MCP) ✅ · `.mcp.json` (config) ✅ · skill `analista-jornada` ✅ · `espejo_copilot_studio.md` ✅.
> **Verificado:** P4 produce traza → runner de P2 la consume (dry-run). **Pendiente:** conector M365 real
> (consentimiento + scopes), `pip install mcp[cli]`, y completar `source="graph"`.

## Objetivo
Un agente que obtiene la traza digital real (Microsoft Graph/Viva) vía MCP, ejecuta la cadena A→B→C y entrega
el resultado, con acceso de solo lectura y mínimo privilegio.

## Arquitectura
```
[Agente (Claude Code / Cursor / GitHub Copilot)]
   ├── MCP: Microsoft Graph / Viva  → calendario, metadatos de correo, foco (solo lectura)
   ├── Skill: obtener_traza         → normaliza a CSV/JSON del contrato
   ├── Skill: correr_motor          → ejecuta A→B→C con prompts de ../00_Motor/prompts/
   └── Skill: escribir_resultado    → persiste en Supabase (P3) / envía resumen
```

## Pasos de implementación
1. **Elegir runtime del agente:** Claude Code (recomendado: skills + MCP nativo y este repo como contexto). Documentar por qué frente a Cursor/GitHub Copilot.
2. **Conectar MCP de Microsoft 365 / Graph:** registrar app, scopes **de solo lectura** (Calendars.Read, Mail.Read metadata, Reports si aplica). Para el MVP puede usarse un MCP mock que sirva el ejemplo sintético.
3. **Skill `obtener_traza`:** consulta Graph, agrega duraciones por actividad y produce el JSON de entrada del motor.
4. **Skill `correr_motor`:** encadena A→B→C (reusa los prompts y el contrato YAML de `../00_Motor/`).
5. **Skill `escribir_resultado`:** inserta `tasks`/`indicators` en Supabase (P3) o envía un resumen.
6. **Salvaguardas:** consentimiento explícito; log de accesos; nunca leer cuerpo de correos (solo metadatos).

## Espejo a Copilot Studio (producción)
- Crear un agente en Copilot Studio con el conector Graph; las skills → Actions/Topics; el contexto → knowledge.
- Mismo flujo lógico; cambia el host del agente.

## Definition of Done
- [x] El agente obtiene una traza (mock) sin export manual (`graph_trace.py` + MCP).
- [x] La traza encadena con el motor A→B→C (verificado: runner de P2 la consume, dry-run).
- [x] Espejo a Copilot Studio documentado (`espejo_copilot_studio.md`).
- [ ] `source="graph"` real (tenant + consentimiento + scopes de solo lectura).
- [ ] Escribe el resultado en P3 (Supabase/Dataverse) automáticamente.
- [ ] Demo pública (link/descr.) con el agente corriendo en Claude Code.

## Gaps / supuestos
- Permisos de Graph/Viva en el tenant: si no se obtienen a tiempo, demostrar con MCP mock sobre datos sintéticos.
- Viva Insights expone datos agregados/limitados a nivel individual según licencia; documentar qué señales sí están disponibles.
