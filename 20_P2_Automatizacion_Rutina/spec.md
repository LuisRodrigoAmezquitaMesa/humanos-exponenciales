# P2 — Spec de construcción (Make / n8n)

> **Estado (construido):** `runner.py` (lógica portable, ejecutable) ✅ · `entrada_ejemplo.json` ✅ ·
> `flujo_n8n.json` (esqueleto importable) ✅ · `espejo_power_automate.md` ✅. El runner pasó el **dry-run**
> (lee el motor y arma A→B→C correctamente). **Pendiente:** corrida real con `ANTHROPIC_API_KEY` y el video.

## Objetivo
Automatizar la corrida de la cadena **A → B → C** sobre una traza digital, de forma programada y sin
intervención, entregando diagnóstico + roadmap + batería.

## Arquitectura del flujo

```
[Trigger: Schedule semanal]
        │
        ▼
[1. Obtener traza]  ── lee CSV/JSON del export Viva/Graph (o fila nueva en Supabase/Sheet)
        │
        ▼
[2. Prompt A]  ── HTTP → LLM (Claude/OpenAI). System = prompt_A_inventario_asis.md
        │              Input = traza. Output = ficha + YAML de tareas.
        ▼
[3. Prompt B]  ── HTTP → LLM. System = prompt_B_diagnostico.md
        │              Input = YAML de A. Output = diagnóstico + YAML enriquecido.
        ▼
[4. Prompt C]  ── HTTP → LLM. System = prompt_C_ruteo_bateria.md
        │              Input = YAML de B. Output = roadmap + batería + caso de uso.
        ▼
[5. Persistir/Notificar]  ── escribe resultado (correo / Google Doc / Notion / tabla Supabase de P3)
```

## Pasos de implementación
1. **Elegir motor:** n8n (recomendado si quiero branching/lógica y manejo fino del YAML) o Make (más rápido para el MVP). *Documentar el porqué.*
2. **Trigger:** Schedule (semanal, p. ej. viernes 17:00).
3. **Nodo "Obtener traza":** para el MVP, leer el archivo sintético de `../10_P1_Sistema_Prompts/`; para real, leer el export de Viva/Graph subido a una carpeta/Sheet.
4. **3 nodos LLM encadenados (A→B→C):** cada uno con el contenido del prompt correspondiente de `../00_Motor/prompts/` como *system prompt*; pasar la salida YAML de uno como input del siguiente (respetar el contrato de `rubricas.md`).
5. **Nodo de salida:** formatear a Markdown y (a) enviar por correo y (b) escribir en la tabla de resultados de P3 (Supabase).
6. **Manejo de errores:** reintentos en los nodos HTTP; validar que el YAML de cada paso parsea antes de pasar al siguiente.

## Contrato de datos
- Entrada: traza (CSV/JSON) con duraciones por actividad. Salida intermedia: el "objeto tarea" YAML de `../00_Motor/metodos_tiempos/rubricas.md` (sección final).
- Salida final: Markdown con las 3 partes de C (roadmap, batería ≤5, caso de uso) + supuestos.

## Espejo a Power Automate (producción)
- Trigger "Recurrence" → acción "HTTP" o conector Azure OpenAI/Copilot por cada prompt → "Update row" Dataverse / "Send email".
- Misma secuencia y mismos prompts; reemplazar credenciales y conectores.

## Definition of Done
- [x] A→B→C encadenados sin pérdida (runner inyecta prompts+rúbricas+plantillas del motor; dry-run validado).
- [ ] El flujo corre de punta a punta sobre el ejemplo sintético y reproduce las salidas de P1 (≈40 h/mes) — **requiere `ANTHROPIC_API_KEY`**.
- [ ] Salida persistida y/o notificada automáticamente (runner escribe `salida.md`; falta wire a P3/correo).
- [ ] Video corto de la corrida (curso de Videos con IA).
- [x] Espejo a Power Automate documentado (`espejo_power_automate.md`).
- [ ] Link público + descripción del problema listos para publicar.

## Gaps / supuestos
- Sin task mining aún → la traza es Viva/Graph (o el CSV sintético en la demo).
- Costo de tokens del LLM: estimar por corrida; documentar.
