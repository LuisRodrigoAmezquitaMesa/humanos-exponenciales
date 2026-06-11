# Guía de presentación — llevar la solución a tu empresa

> El último día del reto pide una **guía para presentar el proyecto dentro de la empresa**. Esta es esa
> guía: el mismo trabajo se presenta como un **plan de adopción de IA con método**, en el lenguaje del
> negocio (sin jerga del reto). Adáptala al formato/objetivo de adopción que tenga tu organización.

## El pitch en una frase
> "Convertí la pregunta *'¿por dónde empiezo con IA?'* en un método repetible que, sobre mi propia jornada,
> identifica **~40 h/mes recuperables (~46%)** y las prioriza por impacto, listo para implementar."

## Estructura sugerida (10–12 min)
1. **El problema (1 min).** Todos quieren adoptar IA pero no saben dónde empieza el valor; el riesgo es
   "automatizar el desperdicio" o vigilar a las personas.
2. **El método (2 min).** Ingeniería de métodos y tiempos + ECRS (Eliminar-Combinar-Reordenar-Simplificar)
   antes de automatizar. Cadena A→B→C (inventario → diagnóstico → ruteo) sobre el rastro digital.
   *Mostrar el motor `00_Motor/`.*
3. **El recorrido (2 min).** Demo de la app (P3): la persona cuenta sus actividades → ve su ruta de IA →
   ve el **antes/después**. *Abrir `30_P3.../index.html`.*
4. **El resultado, cuantificado (3 min).** Anatomía del tiempo (28% en valor), top casos de uso y la
   **priorización** (P5): T-01 *triage de correo* como **quick-win** (impacto 74 / facilidad 100).
   *Mostrar la tabla del priorizador.*
5. **Personas, no vigilancia (1 min).** Lo que es criterio/liderazgo se **potencia**, no se reemplaza;
   privacidad por diseño; la lente de bienestar (rúbricas §8) evita automatizar para exigir más.
6. **El plan (2 min).** Análisis + batería de indicadores y caso de uso listos para decidir; priorización
   por impacto × facilidad; escalar n=1 → equipo.

## Qué entregas a la organización
| Entregable | Qué muestro | Dónde está |
|---|---|---|
| **Análisis del proceso + batería de indicadores** | ≤5 indicadores SMART, etiquetados Persona vs. Agente | salida del motor / `00_Motor/plantillas/bateria_indicadores.md` |
| **Caso(s) de uso priorizados** | El de mayor impacto, con compromiso cuantificado | priorizador (#1) + `caso_de_uso.md` |
| **Plan de adopción** | Dimensionado a la capacidad digital real del equipo | roadmap de ruteo + cápsulas de adopción |

## Mensajes clave (para que quede)
- **Empezar por el piloto n=1** (mi jornada) baja el riesgo y demuestra el método antes de escalar.
- **Todo cuantificado** (h/mes, $/mes) con supuestos — nunca "creo que sí".
- **Portable al ecosistema de tu empresa**: lo que se prototipa con herramientas abiertas corre en
  Copilot / Power Platform (u homólogos) con el mismo motor.
- **El foso es el gobierno**: dato individual privado, equipo agregado y anonimizado.

## Cierre (la pregunta que respondo)
> *"¿Por dónde empiezo con IA?"* → **Por aquí**: mide tu jornada, prioriza por impacto × facilidad, implementa
> el quick-win, y mide el antes/después. La solución deja sentadas las bases para una adopción adecuada de IA.
