#!/usr/bin/env python3
"""P4 — Obtener la traza digital (Microsoft Graph / Viva) y normalizarla para el motor.

Es la pieza que rompe la dependencia de los exports manuales: el agente llama a esta lógica
(vía el servidor MCP, mcp_trace_server.py) para construir la traza que consume P2/el motor.

- source="mock": traza sintética (la jornada n=1) — sirve para demo/CI sin tenant.
- source="graph": construye la traza desde Microsoft Graph/Viva (requiere auth + consentimiento;
  documentado abajo, no se ejecuta sin un tenant real).

La salida es **compatible con P2** (mismo esquema que 20_P2_.../entrada_ejemplo.json).

Uso:
  python graph_trace.py --source mock --out entrada_p4.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Parámetros por defecto (supuestos explícitos; documentar si cambian).
PARAMS = {"FV": 1.0, "suplementos": 0.15, "costo_hora_cop": 40000, "dias_habiles_mes": 22}

# Traza sintética = la jornada n=1 (coherente con 10_P1 y P2). Datos inventados, sin info personal.
_MOCK_TAREAS = [
    {"actividad": "Depurar bandeja de correo", "aplicativo": "Outlook", "frecuencia": "diaria", "duracion_min_prom": 60, "volumen_mes": 22, "entrada": "correos (texto libre)", "salida": "correos atendidos", "cliente": "equipo"},
    {"actividad": "Consolidar reporte semanal de avance", "aplicativo": "Excel", "frecuencia": "semanal", "duracion_min_prom": 120, "volumen_mes": 4, "entrada": "datos de 4 fuentes (estructurado)", "salida": "reporte", "cliente": "gerencia"},
    {"actividad": "Agendar y reagendar reuniones", "aplicativo": "Outlook", "frecuencia": "diaria", "duracion_min_prom": 25, "volumen_mes": 22, "entrada": "solicitudes (estructurado)", "salida": "agenda", "cliente": "equipo"},
    {"actividad": "Hacer seguimiento a compromisos de actas", "aplicativo": "OneNote", "frecuencia": "semanal", "duracion_min_prom": 90, "volumen_mes": 4, "entrada": "actas (texto libre)", "salida": "tareas con responsable", "cliente": "equipo"},
    {"actividad": "Preparar presentación de estado", "aplicativo": "PowerPoint", "frecuencia": "mensual", "duracion_min_prom": 180, "volumen_mes": 1, "entrada": "reporte (estructurado)", "salida": "presentación", "cliente": "comité"},
    {"actividad": "Responder consultas de criterio del equipo", "aplicativo": "Teams", "frecuencia": "diaria", "duracion_min_prom": 40, "volumen_mes": 22, "entrada": "preguntas (texto libre)", "salida": "decisiones", "cliente": "equipo"},
    {"actividad": "Conducir 1:1 de liderazgo", "aplicativo": "Teams", "frecuencia": "semanal", "duracion_min_prom": 45, "volumen_mes": 8, "entrada": "contexto persona (texto libre)", "salida": "acuerdos de desarrollo", "cliente": "colaborador"},
    {"actividad": "Re-digitar datos entre Excel y sistema", "aplicativo": "Excel+Sistema", "frecuencia": "semanal", "duracion_min_prom": 50, "volumen_mes": 4, "entrada": "datos (estructurado)", "salida": "registros en sistema", "cliente": "sistema"},
    {"actividad": "Generar reporte de control que nadie consume", "aplicativo": "Excel", "frecuencia": "semanal", "duracion_min_prom": 40, "volumen_mes": 4, "entrada": "datos (estructurado)", "salida": "reporte", "cliente": "[nadie]"},
]


def build_trace(source: str = "mock") -> dict:
    """Devuelve la traza normalizada (compatible con P2)."""
    if source == "mock":
        tareas = _MOCK_TAREAS
        fuente = "Viva/Graph (sintético)"
    elif source == "graph":
        tareas = _build_from_graph()
        fuente = "Microsoft Graph/Viva (real)"
    else:
        raise ValueError(f"source desconocido: {source!r} (usa 'mock' o 'graph')")
    return {
        "proceso": "Jornada de coordinación (n=1)",
        "alcance": "n=1 personal",
        "fuente_traza": fuente,
        "perfil_cargo": None,
        "parametros": PARAMS,
        "traza": tareas,
    }


def _build_from_graph() -> list[dict]:
    """Construye la traza desde Microsoft Graph/Viva. NO se ejecuta sin tenant + consentimiento.

    Señales y endpoints (solo lectura, mínimo privilegio):
      - Reuniones (duración/volumen):  GET /me/calendarView?startDateTime=..&endDateTime=..
      - Correo (carga/backlog):        GET /me/mailFolders  ·  /me/messages?$count=true  (metadatos, NO contenido)
      - Chats/Teams (volumen):         GET /me/chats  (metadatos)
      - Foco/colaboración (Viva):      Viva Insights / Graph reports (agregado)
    Reglas: scopes de SOLO lectura (Calendars.Read, Mail.Read metadata, Reports.Read.All según licencia),
    consentimiento explícito y revocable, nunca leer el cuerpo de correos. Agregar a duraciones/volúmenes
    por actividad y mapear al mismo esquema que la traza mock.
    """
    raise NotImplementedError(
        "source='graph' requiere un tenant M365 con consentimiento. "
        "Conéctalo vía el MCP de Microsoft 365 (ver .mcp.json) y completa el mapeo de señales."
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Obtener traza digital normalizada (P4).")
    ap.add_argument("--source", default="mock", choices=["mock", "graph"])
    ap.add_argument("--out", default="entrada_p4.json")
    args = ap.parse_args()
    try:
        traza = build_trace(args.source)
    except NotImplementedError as e:
        sys.exit(f"[INFO] {e}")
    Path(args.out).write_text(json.dumps(traza, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] Traza ({args.source}) con {len(traza['traza'])} actividades -> {Path(args.out).resolve()}")


if __name__ == "__main__":
    main()
