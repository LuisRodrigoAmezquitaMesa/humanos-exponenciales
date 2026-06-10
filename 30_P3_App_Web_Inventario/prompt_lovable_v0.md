# Brief reproducible — generar la app en Lovable / v0

> Pega este prompt en **Lovable** (o **v0**) para generar la app web. El `index.html` de esta carpeta
> es el prototipo de referencia (mismo recorrido y datos). Para persistencia real, conecta **Supabase**
> con `schema.sql`. Prompt Engineering: el brief es específico, con pantallas, datos y estados.

---

## Prompt (copia-pega)

```
Construye una app web llamada "Humanos Exponenciales — Mi adopción de IA". Tema oscuro, moderno,
sobrio (azul/verde de acento), responsive, en español. Una sola página con un stepper de 4 pasos:

1) "Quién eres": formulario (nombre, rol, equipo).
2) "Tus actividades": dos textareas — (a) qué haces en una semana típica, (b) funciones y
   responsabilidades del cargo. Botón "Analizar con IA".
3) "Tu ruta de IA": tabla con una fila por tarea y columnas: Tarea, Ruteo (badge de color:
   Humano=morado, Automatización=verde, IA=azul, Hiperautomatización=ámbar), Herramienta,
   % reducción, Ahorro h/mes.
4) "Antes / después": tres KPIs (horas recuperables/mes, % tiempo de valor antes→meta, ahorro COP/mes),
   dos barras comparando "% tiempo en trabajo de valor" antes (28%) vs meta (45%), y una tabla de
   batería de indicadores con columna "Ejecuta: Persona / Agente".

Reglas:
- Banner permanente: "Prototipo con datos sintéticos. Dato individual privado; equipo agregado y
  anonimizado." 
- "Analizar con IA" carga un resultado precalculado (datos de ejemplo abajo) y pasa al paso 3.
- Prepara (pero no exijas) integración con Supabase: tablas profiles, processes, tasks, indicators,
  measurements, use_cases (ver schema.sql), con RLS por user_id.

Datos de ejemplo para el paso 3 (Tarea | Ruteo | Herramienta | %red | ahorro h/mes):
  T-01 Depurar correo | IA | Copilot | 50% | 12.65
  T-03 Agendar reuniones | Automatización | Power Automate+Bookings | 65% | 6.85
  T-02 Reporte semanal | Hiperautomatización | Power Automate+Copilot | 70% | 6.44
  T-04 Seguimiento de actas | IA | Copilot | 60% | 4.14
  T-08 Re-digitar datos | Automatización | Power Automate/RPA | 80% | 3.07
  T-05 Presentación | IA | Copilot en PowerPoint | 50% | 1.73
  T-06 Consultas de criterio | Humano | Copilot apoyo | 10% | 1.69
  T-07 1:1 liderazgo | Humano | Copilot notas | 5% | 0.35
Total recuperable ≈ 40 h/mes (~46% de la jornada) ≈ $1.6M COP/mes (supuesto $40k/h).

Indicadores (ID | Nombre | Ejecuta | Antes | Meta | Tipo):
  IND-01 % tiempo en trabajo de valor | Persona | 28% | 45% | Impacto
  IND-02 Horas liberadas por IA/automatización | Agente | 0 | 30 h/mes | Impacto
  IND-03 % correos priorizados por IA | Agente | 0% | 70% | Gestión
  IND-04 Tiempo de ciclo del reporte semanal | Agente | 138 min | 45 min | Gestión
  IND-05 % compromisos de actas con seguimiento auto | Agente | 0% | 80% | Gestión
```

---

## Después de generar
1. **Conectar Supabase:** crea el proyecto, corre `schema.sql`, activa Auth. La app escribe en `processes`
   /`tasks`/`indicators`/`measurements` (con RLS, cada usuario ve solo lo suyo).
2. **Conectar el análisis real:** reemplaza el resultado precalculado por una llamada a la rutina P2
   (webhook n8n / Edge Function) o a la API (P5) para ordenar los casos de uso.
3. **Identidad visual:** genera el logo/ilustraciones con el curso de *Generación de Imágenes con IA*.
4. **Publicar:** despliega y comparte el link público (entregable del reto).

> Espejo de producción interna: la misma app en **Power Apps + Dataverse** — ver `espejo_power_platform.md`.
