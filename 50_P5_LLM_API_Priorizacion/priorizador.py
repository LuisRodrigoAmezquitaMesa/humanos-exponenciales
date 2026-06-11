#!/usr/bin/env python3
"""P5 — Prioriza casos de uso de IA: impacto x facilidad contra los criterios de negocio.

Capa 5 de Humanos Exponenciales: toma los casos de uso que produce el motor (P1/P2) y los
ordena de forma reproducible para alimentar la priorización del portafolio de casos de uso.

Dos motores:
  --engine local   (def.): rúbrica DETERMINISTA en Python. Sin red, verificable, reproducible.
  --engine openai        : el LLM puntúa con salida estructurada (curso OpenAI API). Requiere OPENAI_API_KEY.

Las 5 dimensiones de negocio: eficiencia_operativa · reduccion_gasto · servicio · cumplimiento_normativo · talento.
Cuadrante = impacto (Alto/Bajo) x facilidad (Fácil/Complejo).

Uso:
  python priorizador.py --entrada casos_ejemplo.json                 # engine local
  python priorizador.py --entrada casos_ejemplo.json --salida ranking.md
  python priorizador.py --entrada casos_ejemplo.json --engine openai --model gpt-4o
"""
from __future__ import annotations

import argparse
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DIMENSIONES = ["eficiencia_operativa", "reduccion_gasto", "servicio", "cumplimiento_normativo", "talento"]
COMPLEJIDAD_FACILIDAD = {"Bajo": 85, "Medio": 60, "Alto": 35}

OPENAI_URL = "https://api.openai.com/v1/chat/completions"
DEFAULT_MODEL = "gpt-4o"


# ---------- Motor LOCAL (determinista, verificable) -------------------------
def _score_impacto(caso: dict) -> int:
    dims = [d for d in caso.get("dimensiones", []) if d in DIMENSIONES]
    dims_score = min(60, len(dims) * 18)            # más dimensiones = más impacto (cap 60)
    ahorro = float(caso.get("ahorro_h_mes", 0) or 0)
    ahorro_score = min(40, round(ahorro * 3))        # magnitud del ahorro (cap 40)
    return int(min(100, dims_score + ahorro_score))


def _score_facilidad(caso: dict) -> int:
    base = COMPLEJIDAD_FACILIDAD.get(caso.get("complejidad", "Medio"), 60)
    bonus = 0
    if caso.get("herramienta_disponible"):
        bonus += 10                                  # herramienta ya licenciada (p. ej. Copilot)
    if caso.get("datos_disponibles"):
        bonus += 5
    return int(max(0, min(100, base + bonus)))


def _cuadrante(impacto: int, facilidad: int) -> str:
    alto, facil = impacto >= 60, facilidad >= 60
    if alto and facil:
        return "quick-win"
    if alto and not facil:
        return "apuesta"
    if not alto and facil:
        return "incremental"
    return "descartar"


def priorizar_local(casos: list[dict]) -> list[dict]:
    out = []
    for c in casos:
        imp, fac = _score_impacto(c), _score_facilidad(c)
        total = round(imp * 0.6 + fac * 0.4, 1)
        out.append({
            "nombre": c.get("nombre"),
            "tarea": c.get("tarea"),
            "score_impacto": imp,
            "score_facilidad": fac,
            "score_total": total,
            "cuadrante": _cuadrante(imp, fac),
            "justificacion": (
                f"{len([d for d in c.get('dimensiones', []) if d in DIMENSIONES])} dimensión(es) de negocio, "
                f"ahorro {c.get('ahorro_h_mes', 0)} h/mes, complejidad {c.get('complejidad', 'Medio')}"
                + (", herramienta disponible" if c.get("herramienta_disponible") else "")
            ),
        })
    out.sort(key=lambda x: x["score_total"], reverse=True)
    return out


# ---------- HTTP con reintentos (429/5xx + backoff exponencial) -------------
def _post_con_reintentos(url: str, cuerpo: dict, headers: dict, timeout: int = 120, intentos: int = 4) -> dict:
    """POST JSON con reintentos exponenciales en 429/5xx. Devuelve el JSON parseado o aborta."""
    req = urllib.request.Request(url, data=json.dumps(cuerpo).encode("utf-8"), headers=headers, method="POST")
    for intento in range(1, intentos + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            detalle = e.read().decode("utf-8", "replace")
            if e.code in (429, 500, 502, 503, 504) and intento < intentos:
                espera = min(2 ** intento + random.uniform(0, 1), 30)
                print(f"[reintento {intento}/{intentos - 1}] HTTP {e.code}; espero {espera:.1f}s", file=sys.stderr)
                time.sleep(espera)
                continue
            sys.exit(f"[ERROR API {e.code}] {detalle}")
        except urllib.error.URLError as e:
            if intento < intentos:
                espera = min(2 ** intento, 30)
                print(f"[reintento {intento}] red: {e.reason}; espero {espera:.0f}s", file=sys.stderr)
                time.sleep(espera)
                continue
            sys.exit(f"[ERROR red] {e.reason}")
    return {}  # inalcanzable


# ---------- Motor OPENAI (salida estructurada) ------------------------------
def priorizar_openai(casos: list[dict], model: str, api_key: str) -> list[dict]:
    schema = {
        "type": "object",
        "properties": {
            "ranking": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "nombre": {"type": "string"},
                        "tarea": {"type": "string"},
                        "score_impacto": {"type": "integer"},
                        "score_facilidad": {"type": "integer"},
                        "score_total": {"type": "number"},
                        "cuadrante": {"type": "string", "enum": ["quick-win", "apuesta", "incremental", "descartar"]},
                        "justificacion": {"type": "string"},
                    },
                    "required": ["nombre", "tarea", "score_impacto", "score_facilidad", "score_total", "cuadrante", "justificacion"],
                    "additionalProperties": False,
                },
            }
        },
        "required": ["ranking"],
        "additionalProperties": False,
    }
    system = (
        "Eres un priorizador de casos de uso de IA para una organización. Puntúa cada caso 0-100 en IMPACTO "
        "(según las 5 dimensiones: eficiencia operativa, reducción del gasto, servicio, cumplimiento "
        "normativo, talento; y la magnitud del ahorro en h/mes) y en FACILIDAD (complejidad, datos "
        "disponibles, herramienta ya licenciada, nivel de evolución actual). score_total = impacto*0.6 + "
        "facilidad*0.4. Cuadrante = impacto(>=60 Alto) x facilidad(>=60 Fácil): quick-win / apuesta / "
        "incremental / descartar. Ordena el ranking por score_total desc. Justifica en 1 línea."
    )
    cuerpo = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": "Casos de uso:\n" + json.dumps(casos, ensure_ascii=False)},
        ],
        "response_format": {"type": "json_schema", "json_schema": {"name": "ranking", "schema": schema, "strict": True}},
    }
    headers = {"content-type": "application/json", "authorization": f"Bearer {api_key}"}
    data = _post_con_reintentos(OPENAI_URL, cuerpo, headers)
    contenido = data["choices"][0]["message"]["content"]
    return json.loads(contenido)["ranking"]


# ---------- Salida ----------------------------------------------------------
def a_markdown(ranking: list[dict], proceso: str, engine: str) -> str:
    filas = "\n".join(
        f"| {i+1} | {r['nombre']} ({r['tarea']}) | {r['score_impacto']} | {r['score_facilidad']} | "
        f"**{r['score_total']}** | {r['cuadrante']} | {r['justificacion']} |"
        for i, r in enumerate(ranking)
    )
    return (
        f"# Priorización de casos de uso — {proceso}\n\n"
        f"> Motor: `{engine}` · impacto × facilidad contra las 5 dimensiones de negocio. "
        "Insumo para priorizar el portafolio de casos de uso.\n\n"
        "| # | Caso | Impacto | Facilidad | Total | Cuadrante | Justificación |\n"
        "|---|---|---|---|---|---|---|\n" + filas + "\n"
    )


def main() -> None:
    for _stream in (sys.stdout, sys.stderr):  # consola Windows (cp1252) -> UTF-8
        try:
            _stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Prioriza casos de uso (impacto x facilidad).")
    ap.add_argument("--entrada", required=True)
    ap.add_argument("--salida", default=None, help="Markdown de salida (si se omite, imprime a stdout)")
    ap.add_argument("--engine", default="local", choices=["local", "openai"])
    ap.add_argument("--model", default=DEFAULT_MODEL)
    args = ap.parse_args()

    data = json.loads(Path(args.entrada).read_text(encoding="utf-8"))
    casos = data.get("casos", data if isinstance(data, list) else [])
    proceso = data.get("proceso", "Proceso") if isinstance(data, dict) else "Proceso"

    if args.engine == "openai":
        key = os.environ.get("OPENAI_API_KEY")
        if not key:
            sys.exit("[ERROR] Falta OPENAI_API_KEY (o usa --engine local).")
        ranking = priorizar_openai(casos, args.model, key)
    else:
        ranking = priorizar_local(casos)

    md = a_markdown(ranking, proceso, args.engine)
    if args.salida:
        Path(args.salida).write_text(md, encoding="utf-8")
        print(f"[OK] {len(ranking)} casos priorizados -> {Path(args.salida).resolve()}", file=sys.stderr)
    else:
        print(md)


if __name__ == "__main__":
    main()
