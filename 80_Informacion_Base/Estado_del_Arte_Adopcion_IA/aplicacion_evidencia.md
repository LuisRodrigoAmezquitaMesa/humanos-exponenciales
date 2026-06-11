# De la evidencia a las decisiones — qué sustenta el diseño y cómo se aplica

> Cierra el círculo de la regla del proyecto ("toda estimación cuantificada, nunca 'creo que sí'"): cada
> decisión de diseño se ata a la evidencia de [`matriz_estudios.md`](matriz_estudios.md). Criterio de selección:
> **lo más práctico y mejor sustentado** (preferir RCT/causal y triangular con cautelas). IDs = filas de la matriz.

## Tabla maestra: decisión ← evidencia → aplicación

| # | Decisión de diseño | Evidencia (ID) | Argumento | Dónde se aplica |
|---|---|---|---|---|
| 1 | **Rango de % reducción para IA en texto/no estructurado ≈ 40–70%** | 002 (−40% tiempo), 005 (−55,8% en código) | Dos RCT dan recortes de tiempo de 40–56% en tareas de redacción/código. El rango por defecto del motor (40–70% IA) es **consistente y conservador**. | `00_Motor/.../rubricas.md` §4–§5 |
| 2 | **Automatización por reglas (alto volumen/estructurado) con % mayor (50–80%)** | 001 (+14% throughput), 006 (ahorro concentrado en comunicación) | El ahorro es mayor donde la tarea es repetitiva y estructurada; coherente con rangos altos para Power Automate/RPA. | `rubricas.md` §5 |
| 3 | **Aumentar, no reemplazar: lo de juicio va a Humano (potenciar)** | 001 (+34% novatos, ~0 expertos), 004 (expertos +19% más lentos) | La IA rinde en curva de aprendizaje y repetición; en trabajo experto puede **no aportar o estorbar**. Enviar criterio a Humano es lo defendible. | `rubricas.md` §5; ruteo de P1/C; IND-01 |
| 4 | **Salvaguarda + validación humana obligatoria en todo lo ruteado a IA** | 003 (−19 pp aciertos fuera de la frontera), 004 (brecha percepción) | La IA se equivoca con seguridad y la gente sobrestima su ayuda → control humano y medición real, no autopercepción. | `rubricas.md` §8 (salvaguarda); Prompt C |
| 5 | **Gate de bienestar: "no automatizar como primera respuesta" si la sobrecarga es organizacional** | 008 (tecnoestrés baja satisfacción), Upwork (77% más carga) | Automatizar para exigir más **empeora** el bienestar; primero rediseño/gestión. | `rubricas.md` §8; Prompt B (`continua_a_ruteo:false`) |
| 6 | **Medir el antes/después con datos (no por intuición)** | 004 (percepción ≠ realidad), 002/001 (efectos medidos) | La promesa del medidor de impacto se justifica porque la percepción engaña; hay que medir. | P3 dashboard; batería (línea base/meta) |
| 7 | **Empezar por correo/reuniones/búsqueda (deuda digital)** | 007 (64% sin tiempo, 68% sin foco, búsqueda>creación), 006 | El mayor desperdicio del trabajo de conocimiento está en comunicación y búsqueda → primer foco del piloto n=1. | Visión (problema); ancla n=1; caso T-01 |
| 8 | **Priorización por impacto × facilidad, dimensionada a capacidad** | 003 (uso efectivo requiere criterio), 008 (capacidad evita tecnoestrés) | El valor de la IA es desigual; priorizar y dimensionar a la capacidad digital real del equipo es lo práctico. | P5 priorizador; caso de uso y plan de adopción |
| 9 | **Automatización por reglas/RPA con % alto (50–80%) y ROI rápido** | 009 (payback <12m, 20% FTE, costo −32%, calidad 90%) | Donde la tarea es estructurada y de alto volumen, RPA paga rápido y mejora calidad/cumplimiento → respalda el rango alto de §5 y el caso T-08 (doble digitación). | `rubricas.md` §5; caso de uso (C) |
| 10 | **Invertir en gestión del cambio y patrocinio (no solo en la herramienta)** | 010 (excelente CM = 7× cumplir; 88% vs 13%; patrocinio 79% vs 27%) | El mayor predictor de que la adopción funcione no es la tecnología sino la gestión del cambio → reforzar E3 y el rol del líder. | Plan de adopción; guía de presentación (P5) |
| 11 | **En seguros, priorizar operación/servicio/siniestros y combinar IA tradicional + gen AI** | 011 (+20% productividad; 50% manual automatizable; 60–80% IA tradicional + 20–40% gen AI; complementar, no reemplazar) | El valor del sector se concentra en esos dominios y en el proceso end-to-end; no todo es LLM. Orienta dónde buscar casos de alto impacto en una aseguradora. | P5 priorización; plan de adopción (discurso de valor) |

## Lectura honesta (cómo se usan estas cifras)
- Las cifras de la literatura son **anclas de plausibilidad**, no promesas: los efectos varían por tarea, sector
  y madurez del modelo. Por eso el motor **estima por tarea** y la solución **mide el antes/después real**.
- Hay **contraevidencia legítima** (004 METR: expertos más lentos; 003: IA confiadamente errónea fuera de la
  frontera). Está incorporada como **cautela activa** (salvaguarda + ruteo a Humano), no ignorada.
- Las cifras del piloto n=1 (p. ej. ~40 h/mes) son **supuestos del piloto** que **caen dentro** de los rangos
  observados (002/005), pero deben validarse con los datos reales del usuario (Viva/Graph).

## Pendiente de evidencia (siguiente corte)
- ✅ **RPA/automatización por reglas** — cubierto con 009 (Deloitte). *Residual:* falta un estudio **causal** puro
  (Deloitte es encuesta de industria); buscar cuasi-experimentos de RPA.
- ✅ **ROI de gestión del cambio** — cubierto con 010 (Prosci). *Residual:* correlacional/autoreporte; complementar con un caso medido.
- ✅ **Sector seguros/financiero** — cubierto con 011 (McKinsey). *Residual:* falta evidencia **académica** y **LATAM/Colombia** del sector (la actual es consultora global).
- Nuevo: **medición longitudinal** del antes/después en el propio piloto interno (la mejor evidencia será la interna).
