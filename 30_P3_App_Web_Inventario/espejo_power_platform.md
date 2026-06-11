# Espejo a Power Platform — la misma app, en producción corporativa (M365)

> El prototipo del reto corre en Lovable/v0 + Supabase. **En producción interna la misma app vive en
> Power Apps + Dataverse**, dentro del gobierno de M365. Mismo recorrido y modelo de datos; cambia el motor.

## Equivalencias

| Prototipo (reto) | Producción corporativa (M365) |
|---|---|
| Lovable / v0 (frontend) | **Power Apps** (canvas app) o **Power Pages** (si es portal) |
| Supabase (Postgres + Auth) | **Dataverse** + **Entra ID** (autenticación corporativa) |
| RLS por `user_id` | **Seguridad por filas de Dataverse** (owner = usuario) |
| Edge Function → LLM | **Power Automate** / **Copilot Studio** / Azure OpenAI |
| Gráficas del dashboard | **Power BI** embebido |
| Vista de equipo `team_value_summary` (k≥5) | Vista/rol de Dataverse + Power BI con **agregación y umbral mínimo de grupo** |

## Mapeo de tablas (Supabase → Dataverse)

| Tabla `schema.sql` | Tabla Dataverse | Notas |
|---|---|---|
| `profiles` | Contacto/Usuario extendido | `perfil_cargo_texto` = should-be |
| `processes` | `proceso` | propietario = usuario |
| `tasks` | `tarea` | refleja el objeto-tarea del motor |
| `indicators` | `indicador` | campo **Ejecuta** Persona/Agente (regla del método) |
| `measurements` | `medicion` | `momento` = antes/después (medidor de impacto) |
| `use_cases` | `caso_de_uso` | priorizado por P5 |

## Privacidad y gobierno
- **Seguridad por filas**: cada persona ve solo sus registros (dato individual privado).
- **Equipo**: solo agregados, **anonimizados**, con **tamaño mínimo de grupo** (k≥5) — nunca filas individuales.
- La solución vive en un **entorno gestionado** de Power Platform; aplican políticas DLP (prevención de pérdida de datos) de la organización.
- Principio: **aumentar a las personas, no vigilarlas.**

## Por qué dos stacks
- **Lovable/v0 + Supabase:** prototipo rápido y demo pública (datos sintéticos), sin fricción de licencias.
- **Power Apps + Dataverse:** producción en el ecosistema M365 corporativo, con identidad, gobierno y Power BI.
  El **recorrido y el modelo de datos son idénticos**; portar es recrear pantallas y tablas, no rediseñar.
