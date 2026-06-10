# P3 — App web: la puerta de entrada y el medidor de impacto (entrega 17-jun-2026)

> **Capa 3 de la solución Humanos Exponenciales.** Es **la cara visible**: el lugar donde cualquier persona
> entra, cuenta sus actividades, carga las funciones de su cargo, recibe su ruta de adopción de IA y —lo más
> importante— **ve el antes y el después**. Convierte el motor en un producto que un humano puede usar.

## El problema que resuelve
El motor (P1) y la rutina (P2) son potentes pero "de ingeniero". Una persona cualquiera necesita **una
interfaz simple** para: contar qué hace, subir su perfil de cargo, y entender su diagnóstico sin leer YAML.
Y necesita **persistencia**: guardar su inventario, volver, y comparar su línea base contra el resultado.

## Qué entrego
Una **app web** (Lovable o v0, con Supabase) con cuatro momentos:
1. **Onboarding** — quién eres, tu rol.
2. **Captura (registro guiado)** — aportas la **estructura** (tareas, entregables, volumen) + las funciones del cargo; los **tiempos los estima Viva y tú los confirmas** (registro único ~15–20 min + **confirmación periódica ligera** ~5 min). No es un diario de tiempos. Plantilla: [`../00_Motor/plantillas/registro_actividad.md`](../00_Motor/plantillas/registro_actividad.md).
3. **Resultados** — inventario, diagnóstico y **ruta de soluciones** (Humano/Automatización/IA/Hiperautomatización) con ahorro estimado.
4. **Dashboard antes/después** — línea base vs. resultado: el **medidor de impacto** de la solución.

## Espejo M365 / Power Platform
| En el reto (prototipo) | En producción interna |
|---|---|
| Lovable / v0 (frontend no-code) | **Power Apps** (canvas app) |
| Supabase (Postgres + Auth + RLS) | **Dataverse** + row-level security |
| Edge function → LLM | Power Automate / Copilot Studio |
| Gráficas del dashboard | Power BI embebido |

## Privacidad (clave en esta capa)
- **RLS (Row-Level Security)** en Supabase: cada persona ve **solo sus datos** (dato individual = privado).
- La vista de equipo es **agregada y anonimizada** con **tamaño mínimo de grupo** (no mostrar n<k).
- Mensaje de producto explícito: **esto te aumenta, no te vigila**.

## Cómo se conecta con las otras capas
- **Usa** el motor (`../00_Motor/`): la app dispara la cadena A→B→C (vía la edge function o el flujo P2).
- **Persiste** el inventario que luego consume P4 (datos reales) y P5 (priorización).

## Artefactos de esta carpeta
| Archivo | Qué es |
|---|---|
| [`index.html`](index.html) | **Prototipo abrible en el navegador** (sin build): el recorrido completo — onboarding → captura → ruta de IA → **dashboard antes/después** — con datos sintéticos. |
| [`schema.sql`](schema.sql) | Esquema **Supabase/PostgreSQL** con las 6 tablas + **RLS** (cada quien ve lo suyo) + vista de equipo anonimizada (k≥5). |
| [`prompt_lovable_v0.md`](prompt_lovable_v0.md) | Brief **copia-pega** para generar la app en Lovable/v0 (reproducible). |
| [`espejo_power_platform.md`](espejo_power_platform.md) | Cómo se traduce a **Power Apps + Dataverse** para producción interna. |

### Probarlo en 10 segundos
Abre [`index.html`](index.html) en tu navegador (doble clic). Recorre los 4 pasos; "Analizar con IA" carga el
resultado del ejemplo n=1 y muestra el **medidor antes/después** (VA 28% → 45%, ~40 h/mes recuperables).

Plan de construcción detallado: [`spec.md`](spec.md).
