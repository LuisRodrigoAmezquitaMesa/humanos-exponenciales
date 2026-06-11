# Plantilla — Caso de uso de IA / automatización (salida del Prompt C)

> Un **caso de uso** es el planteamiento concreto de una mejora con IA o automatización sobre un proceso
> **ya analizado y mejorado** (nunca sobre desperdicio sin depurar — primero ECRS: Eliminar, Combinar,
> Reordenar, Simplificar). Es un **compromiso en términos de resultados e impactos**, no una idea suelta.
> Si tu organización tiene un formato propio de casos de uso, esta plantilla se traslada fácil.

## Principios
- Se construye **sobre el análisis previo** (proceso documentado, diagnosticado y mejorado con la cadena A→B→C).
- Gana prioridad si el impacto es tangible en alguna de las **5 dimensiones de negocio**:
  **eficiencia operativa · reducción del gasto · servicio/experiencia del cliente · cumplimiento normativo · talento (experiencia y productividad de las personas).**
- Dimensiónalo a las **capacidades digitales reales del equipo** (no propongas por encima ni por debajo de lo que el equipo puede adoptar).

---

## Ficha del caso de uso

| Campo | Valor |
|---|---|
| Nombre del caso de uso | |
| Proceso de origen (análisis A→B→C) | |
| Tarea(s) del inventario que ataca | T-… |
| Ruteo (de la matriz) | Humano / Automatización / IA / Hiperautomatización |
| Tecnología candidata | la ya disponible en tu organización (p. ej. Power Automate / Copilot / API de un LLM / …) |
| Dueño / responsable | |

**Problema (cuantificado):** _qué duele hoy, con número (volumen, horas, % error/cancelación, etc.)._
> …

**Solución propuesta (qué hace la IA/automatización):**
> …

**Prerrequisito de mejora (ECRS aplicado antes):** _qué se eliminó/combinó/reordenó/simplificó primero._
> …

## Impacto esperado (compromiso cuantificado)

| Dimensión de negocio | ¿Aplica? | Impacto estimado | Cómo se mide (indicador) | Supuestos |
|---|---|---|---|---|
| Eficiencia operativa | | … h/mes ahorradas | IND-… | |
| Reducción del gasto | | $ … /mes | IND-… | |
| Servicio / experiencia del cliente | | … | IND-… | |
| Cumplimiento normativo | | … | IND-… | |
| Talento (experiencia/productividad) | | … | IND-… | |

**Cálculo del ahorro** (de `metodos_tiempos/rubricas.md` §4):
`Ahorro h/mes = TE × Volumen mes × %reducción` → **… h/mes**; `× costo hora` → **$ …/mes**. Supuestos: …

## Viabilidad y capacidades
- **Nivel de evolución actual → objetivo** (escala 0–4 de rúbricas §6): … → …
- **Capacidad digital del equipo:** …
- **Complejidad / esfuerzo:** Bajo / Medio / Alto.
- **Datos/gobierno:** ¿dato individual privado? ¿equipo agregado/anonimizado? ¿riesgo de exposición?
- **Bienestar:** ¿cómo reduce carga/presión/sobretiempo (no solo velocidad)? Salvaguarda: …

## Priorización (impacto × facilidad)
- **Impacto:** Alto / Bajo · **Facilidad de implementación:** Fácil / Complejo → **cuadrante: …**
- (Esta puntuación la automatiza **P5 — LLM vía API** contra las 5 dimensiones de negocio.)
