# Espejo a Copilot Studio — el mismo agente, en producción corporativa (M365)

> El prototipo del reto es un agente con MCP en Claude Code (alt. Cursor / GitHub Copilot). **En producción
> interna es un agente de Copilot Studio** con el conector nativo de Microsoft Graph. Misma lógica; cambia el host.

## Equivalencias

| Prototipo (reto · Claude Code + MCP) | Producción interna (corporativo · Copilot Studio) |
|---|---|
| MCP `microsoft-365` (Graph/Viva, solo lectura) | **Conector nativo de Microsoft Graph** en Copilot Studio |
| MCP local `traza-humanos-exp` (`obtener_traza`) | **Acción** (Power Automate) que arma la traza |
| Skill `analista-jornada` (SKILL.md) | **Topics / Instructions** del agente |
| `correr_motor` (runner A→B→C) | **Acción** que llama Azure OpenAI / Copilot con los prompts del motor |
| `escribir_resultado` → P3 (Supabase) | **Acción** que escribe en **Dataverse** (tablas de P3) |
| `.mcp.json` | Configuración del agente + conexiones |

## Gobierno y privacidad (igual que el prototipo, reforzado)
- **Solo lectura, mínimo privilegio**; consentimiento del usuario gestionado por **Entra ID**.
- **Nunca contenido de correos** — solo metadatos para métodos y tiempos.
- Dato individual **privado**; equipo **agregado y anonimizado** (tamaño mínimo de grupo).
- El agente vive en un **entorno gestionado** de Power Platform; aplican políticas DLP (prevención de pérdida de datos) de la organización.
- Principio: **aumentar a las personas, no vigilarlas** — el agente trabaja *para* la persona.

## Por qué dos hosts
- **Claude Code + MCP:** prototipo rápido y demo del reto, con datos mock (sin tenant).
- **Copilot Studio:** producción dentro de M365, con identidad, conectores nativos y gobierno corporativo.
  El **flujo del agente y las salidas (motor `00_Motor/`) son idénticos**.
