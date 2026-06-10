# P3 — Spec de construcción (Lovable / v0 + Supabase)

> **Estado (construido):** `index.html` (prototipo abrible, 4 pantallas + dashboard, HTML validado) ✅ ·
> `schema.sql` (6 tablas + RLS + vista de equipo k≥5) ✅ · `prompt_lovable_v0.md` (brief reproducible) ✅ ·
> `espejo_power_platform.md` ✅. **Pendiente:** generar en Lovable/v0, conectar Supabase real y desplegar link público.

## Objetivo
App web donde una persona captura sus actividades y el perfil del cargo, recibe su ruta de adopción de IA, y
visualiza el impacto antes/después. Persiste todo con privacidad por diseño.

## Modelo de datos (Supabase / Postgres)
```
profiles        (id, user_id, nombre, rol, equipo, perfil_cargo_texto)
processes       (id, user_id, nombre, alcance, fuente_traza, created_at)
tasks           (id, process_id, nombre, entrada, salida, aplicativo, frecuencia,
                 volumen_mes, tiempo_observado_min, tiempo_estandar_min, valor, desperdicios,
                 nivel_evolucion, ecrs, continua_a_ruteo, ruteo, pct_reduccion, ahorro_h_mes,
                 herramienta_candidata, indicador_asociado)
indicators      (id, process_id, nombre, formula, unidad, frecuencia, linea_base, meta,
                 fuente, ejecuta_persona_o_agente, tipo)
measurements    (id, indicator_id, fecha, valor, momento)   -- momento ∈ {antes, despues}
use_cases       (id, process_id, nombre, problema, solucion, dimension_impacto, ahorro_h_mes, ahorro_cop_mes)
```
> El esquema de `tasks` refleja el "objeto tarea" de `../00_Motor/metodos_tiempos/rubricas.md` (contrato con A→B→C).

## Pantallas
1. **Onboarding** — auth (Supabase Auth) + `profiles`.
2. **Captura (registro guiado)** — formulario: la persona aporta la **estructura** (tareas, entregables, volumen, juicio) + el **perfil del cargo**. Los **tiempos los precarga el sistema desde Viva** y la persona los **confirma/ajusta** (no escribe un diario). Mapea a `00_Motor/plantillas/registro_actividad.md`. Botón "Analizar" → llama al motor.
   - **Confirmación periódica ligera:** vista recurrente (~5 min) donde se valida/corrige el `tiempo_estandar_min` estimado por tarea (escribe en `tasks`); lo no validado queda como supuesto.
3. **Resultados** — render del inventario + diagnóstico (anatomía del tiempo VA/NVA), y la **tabla de ruteo** con ahorro h/mes por tarea.
4. **Dashboard antes/después** — gráfica por indicador (`measurements`: antes vs. después) + total de horas recuperables.

## Integración con el motor
- **Opción A (MVP):** Edge Function de Supabase que ejecuta A→B→C contra la API del LLM y escribe `tasks`/`indicators`.
- **Opción B:** la app dispara el flujo de P2 (webhook) y este escribe en Supabase. (P3 y P2 comparten la base.)
- **Opción C:** consume la priorización de P5 para ordenar los `use_cases`.

## Privacidad (RLS)
- Política `tasks`/`processes`/`measurements`/`indicators`/`use_cases`: dueño = usuario (cada quien ve lo suyo).
- Vista de equipo: **función `team_value_summary(min_group)` `security definer`** (no una VIEW, que puentearía el RLS)
  que agrega cruzando usuarios pero **solo devuelve grupos con ≥ k personas** (k-anon); `execute` solo a `authenticated`.
- `tasks` incluye los campos §8 (`candidatura_bienestar`, `salvaguarda`) — el contrato del motor y la persistencia van sincronizados.

## Espejo a Power Platform (producción)
- Pantallas → Power Apps (canvas). Datos → Dataverse con seguridad por filas. Gráficas → Power BI. Lógica → Power Automate / Copilot Studio.

## Definition of Done
- [x] Flujo completo (prototipo): onboarding → captura → resultados → dashboard antes/después (`index.html`).
- [x] Esquema con **RLS** definido (`schema.sql`); falta aplicarlo en un Supabase real y verificar aislamiento.
- [x] Dashboard muestra línea base vs. meta (VA 28%→45%, ~40 h/mes).
- [ ] Persistencia real en Supabase con RLS verificada (un usuario no ve datos de otro).
- [ ] Identidad visual con imágenes generadas por IA (curso de Generación de Imágenes).
- [ ] Link público desplegado + descripción del problema.

## Gaps / supuestos
- Perfil del cargo: si no está, la app permite texto libre y marca el should-be como supuesto.
- Datos de la demo pública: sintéticos/anonimizados.
