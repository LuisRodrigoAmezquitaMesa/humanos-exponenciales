# P2 — Automatización: la rutina semanal (entrega 13-jun-2026)

> **Capa 2 de la solución Humanos Exponenciales.** Si P1 es el cerebro (la cadena A→B→C), **P2 es el
> sistema nervioso**: una rutina programada que ejecuta ese cerebro sola, cada semana, sobre tu rastro
> digital, y te deja el diagnóstico + roadmap servido sin que muevas un dedo.

## El problema que resuelve
Correr el análisis a mano (exportar la traza, pegar el Prompt A, luego B, luego C, recopilar las salidas)
funciona una vez, pero **no se sostiene semana a semana**. El trabajo de "analizarme para mejorar" se vuelve,
él mismo, una tarea repetitiva. P2 lo automatiza: *un flujo que se dispara solo cuando se cumple una condición*.

## Qué entrego
- Un **flujo en Make o n8n** que: (1) recibe/lee la traza (export de Viva/Graph o CSV), (2) ejecuta la cadena
  **A → B → C** llamando a un LLM, encadenando el YAML de un paso al siguiente, y (3) entrega el diagnóstico +
  roadmap + batería (a un correo, un doc o la base de la app P3).
- Un **video corto** (curso de *Creación de Videos con IA*) mostrando la corrida de punta a punta.
- El **espejo documentado** a Power Automate para producción interna.

## Espejo M365 / Power Platform
| En el reto (prototipo) | En producción interna |
|---|---|
| Make / n8n (trigger programado + módulos HTTP/LLM) | **Power Automate** (cloud flow programado) + **Copilot** |
| Llamada a API de Claude/OpenAI | Conector de Copilot / Azure OpenAI |
| Almacenamiento en Supabase / Google Sheet | Dataverse / SharePoint / Excel |

> La **lógica del flujo es idéntica**; cambia el motor de ejecución. Eso es el *stack dual*.

## Privacidad
La demo pública corre con el **export sintético** de `../10_P1_Sistema_Prompts/ejemplo_n1_sintetico.md`.
El uso real trata el dato individual como **privado**; al escalar a equipo, **agregado y anonimizado**.

## Cómo se conecta con las otras capas
- **Consume** los prompts de `../00_Motor/prompts/` y las rúbricas de `../00_Motor/metodos_tiempos/rubricas.md`.
- **Alimenta** la app P3 (escribe el inventario y los resultados) y puede invocar la priorización de P5.

## Artefactos de esta carpeta
| Archivo | Qué es |
|---|---|
| [`runner.py`](runner.py) | **La lógica portable, ejecutable.** Corre A→B→C sobre una traza llamando a la API de Claude (`claude-opus-4-8`). Sin dependencias (solo stdlib). |
| [`entrada_ejemplo.json`](entrada_ejemplo.json) | Traza sintética de un coordinador (las 9 tareas del ejemplo n=1) para probar de inmediato. |
| [`flujo_n8n.json`](flujo_n8n.json) | El mismo encadenamiento como **flujo n8n importable** (esqueleto: Schedule → 3× HTTP a Claude → Resultado). |
| [`espejo_power_automate.md`](espejo_power_automate.md) | Cómo se traduce el flujo a **Power Automate** para producción interna. |

### Probarlo en 1 minuto (runner local)
```bash
# 1) Validar sin llamar a la API (lee el motor, arma los prompts):
python runner.py --entrada entrada_ejemplo.json --dry-run
# 2) Corrida real (requiere la clave):
#   PowerShell:  $env:ANTHROPIC_API_KEY="sk-ant-..."
#   bash:        export ANTHROPIC_API_KEY="sk-ant-..."
python runner.py --entrada entrada_ejemplo.json --salida salida.md
```

### Usar el flujo n8n
1. Importa `flujo_n8n.json` en n8n.
2. Crea una credencial **Header Auth** con `x-api-key = <tu clave>` y asígnala a los 3 nodos HTTP.
3. Pega el contenido de los prompts del motor en el nodo **Config** (o cablea nodos de lectura de archivo).
4. Ajusta la cadencia del **trigger** y ejecuta. (El `runner.py` es la vía sin configuración.)

Plan de construcción detallado: [`spec.md`](spec.md).
