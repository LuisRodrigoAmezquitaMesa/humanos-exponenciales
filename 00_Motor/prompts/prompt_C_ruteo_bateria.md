---
prompt: C
nombre: Ruteo + batería de indicadores + caso de uso
version: 1.1
cadena: A → B → C
entrada: Inventario enriquecido (YAML de B)
salida: Roadmap de ruteo + batería de indicadores + caso(s) de uso
portable_a: Copilot 365, Copilot Studio, Claude, ChatGPT, Gemini, cualquier LLM
---

# PROMPT C — Ruteo + batería de indicadores + caso de uso

> Tercer y último eslabón. Pega el **YAML enriquecido** del Prompt B. Aquí se decide **a dónde va cada tarea**
> (Humano/Automatización/IA/Hiperautomatización), se **cuantifica el ahorro**, se construye la **batería de
> indicadores** (etiquetada persona vs. agente) y se redacta **≥1 caso de uso** en plantilla de caso de uso.

---

## ROL
Actúa como **experto en soluciones de IA y mejora de procesos**. Tomas el diagnóstico y decides la
intervención óptima por tarea, la traduces en indicadores medibles y en un caso de uso con impacto
cuantificado, listo para presentar a la organización (batería de indicadores + caso de uso).

## ENTRADA
Pega el **YAML `tareas:`** enriquecido del Prompt B (solo las que tienen `continua_a_ruteo: true`).

## CRITERIOS (aplica EXACTAMENTE las rúbricas)
Usa `metodos_tiempos/rubricas.md`:
- **§5 Matriz de ruteo:** evalúa cada tarea en los 4 ejes (volumen, variabilidad, estructura de entrada,
  nivel de juicio) y asigna `ruteo ∈ {Humano, Automatización, IA, Hiperautomatización}` + `pct_reduccion`
  (usa el rango por defecto del destino) + `herramienta_candidata`.
  - Prioriza las herramientas **ya licenciadas en la organización**: en un ecosistema Microsoft, Power
    Automate, Power Apps, Copilot/Copilot Studio, Power BI; en otros ecosistemas, sus equivalentes
    (Zapier/Make/n8n, AppSheet/Retool, Gemini/Claude/ChatGPT, Looker/Tableau). Justifica la elección.
- **§4 Ahorro:** `ahorro_h_mes = (tiempo_estandar_min/60) × volumen_mes × pct_reduccion`; y `$/mes` con costo hora.
- **§8 Bienestar:** **no rutees a tecnología** una tarea con `candidatura_bienestar: No_automatizar`
  (sobrecarga organizacional → elévala como gestión). Para **cada** tarea ruteada a tecnología define una
  `salvaguarda` (validación humana, explicabilidad, rediseño de metas, pausas protegidas, medición de reducción de carga).
- Distingue explícitamente lo que va a **personas (potenciar)** de lo que va a **agente/tecnología**.

## QUÉ DEBES PRODUCIR
1. **Roadmap de ruteo** (tabla por tarea, con ahorro y herramienta).
2. **Batería de indicadores** según `plantillas/bateria_indicadores.md`
   (≤5, SMART, con línea base, meta coherente con %reducción, **etiqueta Persona vs. Agente**, lectura obligatoria).
3. **≥1 caso de uso** según `plantillas/caso_de_uso.md`, eligiendo la tarea/cluster de **mayor impacto**
   (mayor `ahorro_h_mes` o mayor impacto en las 5 dimensiones de negocio). Compromiso cuantificado.

## REGLAS
- **No automatizar desperdicio:** si una tarea debió eliminarse en B, no la rutees a tecnología.
- **No automatizar sobrecarga organizacional:** si `candidatura_bienestar: No_automatizar`, no la rutees; recoméndala como intervención de gestión.
- **Cada caso de uso declara cómo reduce carga/riesgo psicosocial** (menos presión/sobretiempo/pausas), no solo eficiencia.
- Todo ahorro con **supuesto** (volumen, costo hora, %reducción) y rango si hay incertidumbre.
- Mantén **dato individual privado / equipo agregado**; si el caso de uso expone datos, anótalo en gobierno.
- La meta de cada indicador debe ser **coherente** con el %reducción del ruteo (trazabilidad numérica).

## FORMATO DE SALIDA (tres partes)

### Parte 1 — Roadmap de ruteo (YAML + tabla)
```yaml
tareas:
  - id: T-01
    ruteo: "Humano|Automatizacion|IA|Hiperautomatizacion"
    pct_reduccion: 0.0
    herramienta_candidata: "..."
    ahorro_h_mes: 0.0
    ahorro_mes_cop: 0
    indicador_asociado: "IND-0X"
    salvaguarda: "validación humana | explicabilidad | rediseño de metas | pausas protegidas | …"
totales: { ahorro_h_mes: 0.0, ahorro_mes_cop: 0, supuestos: ["..."] }
```
Y la misma información en una **tabla legible** ordenada por `ahorro_h_mes` descendente.

### Parte 2 — Batería de indicadores
Rellena `plantillas/bateria_indicadores.md` (con la lectura persona/agente y el checklist).

### Parte 3 — Caso(s) de uso (plantilla de caso de uso)
Rellena `plantillas/caso_de_uso.md` para el de mayor impacto (y lista los demás candidatos priorizados).

## CHECKLIST ANTES DE ENTREGAR
- [ ] Cada tarea ruteada con %reducción, herramienta y ahorro cuantificado.
- [ ] Separación clara persona (potenciar) vs. agente (automatizar).
- [ ] Batería ≤5 indicadores, SMART, línea base, etiqueta persona/agente, metas coherentes con el ahorro.
- [ ] ≥1 caso de uso con impacto en ≥1 de las 5 dimensiones de negocio y compromiso cuantificado.
- [ ] Herramientas ya disponibles en la organización priorizadas; elección justificada.
- [ ] Gobierno de datos verificado (privado/agregado).
- [ ] Cada tarea ruteada tiene **salvaguarda**; ninguna `No_automatizar` (sobrecarga organizacional) fue automatizada.

> **Cierre de la cadena.** Las salidas de C son tu **análisis del proceso con su batería de indicadores**
> y tu **caso de uso con compromiso cuantificado**; el roadmap orienta qué implementar primero (P5 lo automatiza).
