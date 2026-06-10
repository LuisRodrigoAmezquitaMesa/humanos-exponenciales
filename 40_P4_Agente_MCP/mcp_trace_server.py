#!/usr/bin/env python3
"""P4 — Servidor MCP que expone la traza digital al agente.

Expone la herramienta `obtener_traza(source)` que el agente (Claude Code / Cursor / GitHub Copilot)
invoca para conseguir la traza normalizada (compatible con el motor), sin exports manuales.

Requiere el SDK de MCP:  pip install "mcp[cli]"
Ejecuta:                 python mcp_trace_server.py     (transporte stdio)

La lógica de la traza vive en graph_trace.py (probada de forma independiente). Este archivo solo
la envuelve como herramienta MCP — así el dato es verificable aunque no tengas el SDK instalado.
"""
from __future__ import annotations

import json

from graph_trace import build_trace

try:
    from mcp.server.fastmcp import FastMCP
except ImportError as e:  # pragma: no cover
    raise SystemExit(
        "Falta el SDK de MCP. Instala con:  pip install \"mcp[cli]\"\n"
        f"(detalle: {e})"
    )

mcp = FastMCP("humanos-exponenciales-traza")


@mcp.tool()
def obtener_traza(source: str = "mock") -> str:
    """Devuelve la traza digital normalizada (JSON) lista para el motor A->B->C.

    Args:
        source: 'mock' (jornada sintética, sin tenant) o 'graph' (Microsoft Graph/Viva real).
    """
    return json.dumps(build_trace(source), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    mcp.run()
