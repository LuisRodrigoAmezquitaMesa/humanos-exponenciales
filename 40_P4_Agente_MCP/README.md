# P4 — Agente + MCP: conexión a datos reales (entrega 27-jun-2026)

> **Capa 4 de la solución Humanos Exponenciales.** Hasta aquí la traza entraba por **export manual**. P4
> rompe esa dependencia: un **agente** que, vía **MCP** (Model Context Protocol), llega a los datos reales de
> Microsoft 365 (Graph / Viva), corre el motor y actúa. La solución deja de necesitar que la persona exporte nada.

## El problema que resuelve
Pedirle a alguien que exporte su calendario y su correo cada semana no escala y desgasta. Un agente con acceso
**de solo lectura** a las fuentes correctas obtiene la traza, ejecuta A→B→C y entrega el resultado —y puede
ejecutar acciones acotadas (p. ej. crear el borrador del reporte) bajo supervisión.

## Qué entrego
- Un **agente** construido con **Claude Code** (alternativas evaluadas: **Cursor**, **GitHub Copilot**) con:
  - **MCP a Microsoft Graph/Viva** (lectura de calendario, metadatos de correo, foco) — o un MCP propio.
  - **Skills**: "obtener traza", "correr motor (A→B→C)", "escribir resultado en P3".
  - **Contexto**: las rúbricas y prompts de `../00_Motor/` como conocimiento del agente.
- El **espejo documentado** a Copilot Studio (agente corporativo).

## Espejo M365 / Power Platform
| En el reto (prototipo) | En producción interna |
|---|---|
| Agente con MCP (Claude Code) | **Copilot Studio agent** / Copilot extensions |
| MCP a Microsoft Graph | Conector Graph nativo de Copilot |
| Skills del agente | Topics / Actions de Copilot Studio |

## Privacidad (crítico aquí)
- Acceso **de solo lectura** y **de mínimo privilegio**; la persona **consiente** y puede revocar.
- Dato individual **privado**; nunca exponer contenido de correos, solo lo necesario para métodos y tiempos
  (duraciones, volúmenes, metadatos). Equipo **agregado y anonimizado**.
- **Aumentar, no vigilar:** el agente trabaja *para* la persona, no *sobre* ella.

## Cómo se conecta con las otras capas
- **Reemplaza** el paso "Obtener traza" de P2 con datos reales.
- **Reutiliza** el motor `../00_Motor/` y **escribe** en la base de P3.

## Artefactos de esta carpeta
| Archivo | Qué es |
|---|---|
| [`graph_trace.py`](graph_trace.py) | **Obtiene la traza** normalizada (compatible con P2). `mock` = jornada sintética; `graph` = plan documentado de Microsoft Graph/Viva (solo lectura). |
| [`mcp_trace_server.py`](mcp_trace_server.py) | **Servidor MCP** que expone `obtener_traza(source)` al agente (envuelve `graph_trace`). Requiere `pip install "mcp[cli]"`. |
| [`.mcp.json`](.mcp.json) | Config MCP para **Claude Code** (o Cursor/Codex): servidor de traza local + conector M365 (placeholder a reemplazar por el aprobado). |
| [`skills/analista-jornada/SKILL.md`](skills/analista-jornada/SKILL.md) | El **agente**: rol, 3 skills (obtener_traza → correr_motor → escribir_resultado), reglas de privacidad. |
| [`espejo_copilot_studio.md`](espejo_copilot_studio.md) | Cómo se traduce a un **agente de Copilot Studio** para producción interna. |

### Verificado (P4 → P2)
`graph_trace.py --source mock` produce una traza de 9 actividades que el **runner de P2 consume** (dry-run OK).
Probar:
```bash
python graph_trace.py --source mock --out entrada_p4.json
python ../20_P2_Automatizacion_Rutina/runner.py --entrada entrada_p4.json --dry-run
```
Como agente en Claude Code: copia `.mcp.json` y la skill a tu proyecto, instala `mcp[cli]`, y pídele
"analiza mi jornada" — llamará a `obtener_traza` y correrá el motor.

Plan de construcción detallado: [`spec.md`](spec.md).
