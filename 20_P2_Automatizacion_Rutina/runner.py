#!/usr/bin/env python3
"""Runner P2 — la rutina semanal de Humanos Exponenciales.

Ejecuta la cadena del motor A -> B -> C (00_Motor/) sobre una traza digital, llamando a la
API de Claude, y escribe el diagnóstico + batería + caso de uso en un Markdown.

Esta es la *lógica portable*: el mismo encadenamiento que reproducen el flujo n8n
(flujo_n8n.json) y el espejo a Power Automate (espejo_power_automate.md).

Uso:
  python runner.py --entrada entrada_ejemplo.json --salida salida.md
  python runner.py --entrada entrada_ejemplo.json --dry-run     # arma los prompts; NO llama a la API

Modelo por defecto: claude-opus-4-8 · thinking adaptive · effort high (usa --effort xhigh para máxima intensidad).
Llamadas por **streaming** con reintentos (429/5xx) y auto-recuperación si se topa max_tokens.

Requisitos:
  - Python 3.8+ (solo biblioteca estándar).
  - Variable de entorno ANTHROPIC_API_KEY (salvo en --dry-run).

Privacidad: para la demo usa datos sintéticos. El uso real trata el dato individual como
privado; al escalar a equipo, agregado y anonimizado.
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
from datetime import date
from pathlib import Path

API_URL = "https://api.anthropic.com/v1/messages"
ANTHROPIC_VERSION = "2023-06-01"
DEFAULT_MODEL = "claude-opus-4-8"
# Defaults: Opus 4.8 + thinking adaptive + effort 'high'. Las llamadas usan STREAMING, así que un
# max_tokens alto es seguro (sin riesgo de timeout) y evita truncamiento. Usa --effort xhigh si quieres.
DEFAULT_EFFORT = "high"
DEFAULT_MAX_TOKENS = 32000
MAX_TOKENS_TECHO = 64000  # tope al auto-reintentar por truncamiento

# Rutas del motor (relativas a este archivo): 20_P2_.../ -> raíz -> 00_Motor/
MOTOR = Path(__file__).resolve().parent.parent / "00_Motor"
PROMPTS = MOTOR / "prompts"
PLANTILLAS = MOTOR / "plantillas"
RUBRICAS = MOTOR / "metodos_tiempos" / "rubricas.md"


def leer(p: Path) -> str:
    if not p.exists():
        sys.exit(f"[ERROR] No se encontró un archivo del motor: {p}")
    return p.read_text(encoding="utf-8")


def construir_paso_a(entrada: dict) -> tuple[str, str]:
    """Devuelve (system, user) para el Prompt A. Sustituye los {{placeholders}} con los datos."""
    prompt_a = leer(PROMPTS / "prompt_A_inventario_asis.md")
    ficha = leer(PLANTILLAS / "ficha_proceso_SURA.md")

    perfil = entrada.get("perfil_cargo") or "NO disponible"
    reemplazos = {
        "{{NOMBRE_DEL_PROCESO}}": entrada.get("proceso", "Proceso"),
        "{{n=1 personal | proceso de equipo}}": entrada.get("alcance", "n=1 personal"),
        "{{traza: Viva/Graph | registro guiado | descripción libre}}": entrada.get("fuente_traza", "descripción"),
        "{{perfil del cargo / ficha Bizagi | NO disponible}}": perfil,
    }
    for k, v in reemplazos.items():
        prompt_a = prompt_a.replace(k, str(v))

    system = prompt_a + "\n\n---\n## PLANTILLA — ficha_proceso_SURA.md (rellénala en la Parte 1)\n\n" + ficha

    par = entrada.get("parametros", {})
    user = (
        "Datos del proceso:\n"
        f"- Proceso: {entrada.get('proceso')}\n"
        f"- Alcance: {entrada.get('alcance')}\n"
        f"- Fuente de traza: {entrada.get('fuente_traza')}\n"
        f"- Perfil del cargo: {perfil}\n"
        f"Parámetros de tiempo: FV={par.get('FV', 1.0)}, suplementos={par.get('suplementos', 0.15)}, "
        f"costo_hora_cop={par.get('costo_hora_cop', '[SUPUESTO]')}, dias_habiles_mes={par.get('dias_habiles_mes', 22)}\n\n"
        "Traza digital (actividades observadas):\n"
        "```json\n" + json.dumps(entrada.get("traza", []), indent=2, ensure_ascii=False) + "\n```\n"
    )
    return system, user


def construir_paso_b(salida_a: str) -> tuple[str, str]:
    prompt_b = leer(PROMPTS / "prompt_B_diagnostico.md")
    rubricas = leer(RUBRICAS)
    system = prompt_b + "\n\n---\n## RÚBRICAS DE INGENIERÍA (aplícalas exactamente)\n\n" + rubricas
    user = "Salida del Prompt A (ficha + YAML de tareas). Usa el YAML `tareas:` como entrada:\n\n" + salida_a
    return system, user


def construir_paso_c(salida_b: str) -> tuple[str, str]:
    prompt_c = leer(PROMPTS / "prompt_C_ruteo_bateria.md")
    rubricas = leer(RUBRICAS)
    bateria = leer(PLANTILLAS / "bateria_indicadores_SURA.md")
    caso = leer(PLANTILLAS / "caso_de_uso_MAC.md")
    system = (
        prompt_c
        + "\n\n---\n## RÚBRICAS DE INGENIERÍA (aplícalas exactamente)\n\n" + rubricas
        + "\n\n---\n## PLANTILLA — batería de indicadores\n\n" + bateria
        + "\n\n---\n## PLANTILLA — caso de uso (formato MAC, provisional)\n\n" + caso
    )
    user = "Salida del Prompt B (diagnóstico + YAML enriquecido). Usa el YAML enriquecido como entrada:\n\n" + salida_b
    return system, user


def _stream_claude(cuerpo: dict, api_key: str) -> tuple[str, str | None]:
    """POST con stream=True (SSE). Devuelve (texto, stop_reason). Lanza HTTPError/URLError."""
    cuerpo = dict(cuerpo, stream=True)
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(cuerpo).encode("utf-8"),
        headers={"content-type": "application/json", "x-api-key": api_key, "anthropic-version": ANTHROPIC_VERSION},
        method="POST",
    )
    texto: list[str] = []
    stop: str | None = None
    with urllib.request.urlopen(req, timeout=600) as resp:
        for raw in resp:  # SSE: una línea por campo
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data:"):
                continue
            try:
                evt = json.loads(line[5:].strip())
            except json.JSONDecodeError:
                continue
            tp = evt.get("type")
            if tp == "content_block_delta" and evt.get("delta", {}).get("type") == "text_delta":
                texto.append(evt["delta"]["text"])
            elif tp == "message_delta":
                stop = evt.get("delta", {}).get("stop_reason") or stop
    return "".join(texto), stop


def llamar_claude(system: str, user: str, api_key: str, model: str, max_tokens: int, effort: str) -> str:
    """Llama a Claude por streaming, con reintentos (429/5xx) y auto-recuperación de truncamiento."""
    cuerpo = {
        "model": model,
        "max_tokens": max_tokens,
        "thinking": {"type": "adaptive"},
        "output_config": {"effort": effort},
        "system": system,
        "messages": [{"role": "user", "content": user}],
    }
    intentos = 3
    texto, stop = "", None
    for intento in range(1, intentos + 1):
        try:
            texto, stop = _stream_claude(cuerpo, api_key)
            break
        except urllib.error.HTTPError as e:
            detalle = e.read().decode("utf-8", "replace")
            if e.code in (429, 500, 502, 503, 529) and intento < intentos:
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

    # Auto-recuperación: si se topó max_tokens, reintenta con más presupuesto (hasta el techo).
    if stop == "max_tokens" and max_tokens < MAX_TOKENS_TECHO:
        nuevo = min(max_tokens * 2, MAX_TOKENS_TECHO)
        print(f"[AVISO] truncado por max_tokens; reintento con max_tokens={nuevo}", file=sys.stderr)
        return llamar_claude(system, user, api_key, model, nuevo, effort)
    return texto


def main() -> None:
    for _stream in (sys.stdout, sys.stderr):  # consola Windows (cp1252) -> UTF-8
        try:
            _stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Rutina semanal: corre A->B->C sobre una traza.")
    ap.add_argument("--entrada", required=True, help="JSON de entrada (ver entrada_ejemplo.json)")
    ap.add_argument("--salida", default="salida.md", help="Markdown de salida (def. salida.md)")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS)
    ap.add_argument("--effort", default=DEFAULT_EFFORT, choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--dry-run", action="store_true", help="Arma los prompts y los vuelca; no llama a la API.")
    args = ap.parse_args()

    entrada = json.loads(Path(args.entrada).read_text(encoding="utf-8"))

    if args.dry_run:
        # Solo valida lectura del motor + parseo de entrada y vuelca lo que se enviaría.
        sa, ua = construir_paso_a(entrada)
        debug = Path("dry_run_prompts.md")
        debug.write_text(
            "# Dry-run — prompts armados (NO se llamó a la API)\n\n"
            f"Motor: `{MOTOR}`\n\nArchivos del motor leídos correctamente.\n\n"
            "## PASO A — system (primeros 1200 car.)\n\n```\n" + sa[:1200] + "\n...\n```\n\n"
            "## PASO A — user\n\n```\n" + ua + "\n```\n\n"
            "> B y C se arman igual encadenando la salida del paso anterior.\n",
            encoding="utf-8",
        )
        print(f"[OK] Dry-run válido. Motor leído desde {MOTOR}. Detalle en {debug.resolve()}")
        return

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("[ERROR] Falta ANTHROPIC_API_KEY (o usa --dry-run).")

    print("[1/3] Prompt A — Inventario AS-IS...", file=sys.stderr)
    sa, ua = construir_paso_a(entrada)
    out_a = llamar_claude(sa, ua, api_key, args.model, args.max_tokens, args.effort)

    print("[2/3] Prompt B — Diagnóstico...", file=sys.stderr)
    sb, ub = construir_paso_b(out_a)
    out_b = llamar_claude(sb, ub, api_key, args.model, args.max_tokens, args.effort)

    print("[3/3] Prompt C — Ruteo + batería + caso de uso...", file=sys.stderr)
    sc, uc = construir_paso_c(out_b)
    out_c = llamar_claude(sc, uc, api_key, args.model, args.max_tokens, args.effort)

    doc = (
        f"# Diagnóstico de métodos y tiempos — {entrada.get('proceso')}\n\n"
        f"> Generado por la rutina semanal (P2) el {date.today().isoformat()} · modelo `{args.model}` · "
        f"fuente: {entrada.get('fuente_traza')}.\n"
        "> Validación humana obligatoria antes de cargar en la APP del Indicador IA.\n\n"
        "## A — Inventario AS-IS\n\n" + out_a + "\n\n"
        "## B — Diagnóstico\n\n" + out_b + "\n\n"
        "## C — Ruteo + batería de indicadores + caso de uso\n\n" + out_c + "\n"
    )
    Path(args.salida).write_text(doc, encoding="utf-8")
    print(f"[OK] Escrito {Path(args.salida).resolve()}", file=sys.stderr)


if __name__ == "__main__":
    main()
