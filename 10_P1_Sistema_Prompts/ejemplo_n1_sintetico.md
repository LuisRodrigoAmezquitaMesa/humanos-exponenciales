# Ejemplo n=1 (sintético) — la cadena A → B → C de punta a punta

> ⚠️ **Datos sintéticos.** Jornada inventada de un "coordinador" para **demostrar** que la cadena produce
> salidas coherentes y cuantificadas. No contiene información personal real. Para tu caso real,
> repite con tu propia traza digital (ver `../00_Motor/GUIA_DE_INSUMOS.md`). Supuestos globales: **FV = 1.0**, **suplementos = 15%**,
> **costo hora = [SUPUESTO: $40.000 COP/h]**, mes = 22 días hábiles.

---

## ▶ PROMPT A — Inventario AS-IS (salida)

**Proceso:** Jornada de coordinación (n=1) · **Alcance:** n=1 personal · **Fuente:** export Viva/Graph (sintético).

**Objetivo (SMART):** Coordinar la operación y los compromisos del equipo para asegurar entregas a tiempo,
con calidad y trazabilidad, conforme a la directriz de gestión del área.

**Inventario de tareas (Parte 2, YAML):**
```yaml
proceso: "Jornada de coordinación (n=1)"
alcance: "n=1"
fuente_traza: "Viva/Graph (sintético)"
tareas:
  - { id: T-01, nombre: "Depurar bandeja de correo", entrada: {que: correos, proveedor: varios, estructura: no_estructurada}, salida: {que: correos atendidos, cliente: equipo}, aplicativo: Outlook, frecuencia: diaria, volumen_mes: 22, tiempo_observado_min: 60 }
  - { id: T-02, nombre: "Consolidar reporte semanal de avance", entrada: {que: datos de 4 fuentes, proveedor: equipo, estructura: estructurada}, salida: {que: reporte, cliente: gerencia}, aplicativo: Excel, frecuencia: semanal, volumen_mes: 4, tiempo_observado_min: 120 }
  - { id: T-03, nombre: "Agendar y reagendar reuniones", entrada: {que: solicitudes, proveedor: equipo, estructura: estructurada}, salida: {que: agenda, cliente: equipo}, aplicativo: Outlook, frecuencia: diaria, volumen_mes: 22, tiempo_observado_min: 25 }
  - { id: T-04, nombre: "Hacer seguimiento a compromisos de actas", entrada: {que: actas, proveedor: reuniones, estructura: no_estructurada}, salida: {que: tareas con responsable, cliente: equipo}, aplicativo: OneNote, frecuencia: semanal, volumen_mes: 4, tiempo_observado_min: 90 }
  - { id: T-05, nombre: "Preparar presentación de estado", entrada: {que: reporte, proveedor: propio, estructura: estructurada}, salida: {que: presentación, cliente: comité}, aplicativo: PowerPoint, frecuencia: mensual, volumen_mes: 1, tiempo_observado_min: 180 }
  - { id: T-06, nombre: "Responder consultas de criterio del equipo", entrada: {que: preguntas, proveedor: equipo, estructura: no_estructurada}, salida: {que: decisiones, cliente: equipo}, aplicativo: Teams, frecuencia: diaria, volumen_mes: 22, tiempo_observado_min: 40 }
  - { id: T-07, nombre: "Conducir 1:1 de liderazgo", entrada: {que: contexto persona, proveedor: equipo, estructura: no_estructurada}, salida: {que: acuerdos de desarrollo, cliente: colaborador}, aplicativo: Teams, frecuencia: semanal, volumen_mes: 8, tiempo_observado_min: 45 }
  - { id: T-08, nombre: "Re-digitar datos entre Excel y sistema", entrada: {que: datos, proveedor: Excel, estructura: estructurada}, salida: {que: registros en sistema, cliente: sistema}, aplicativo: Excel+Sistema, frecuencia: semanal, volumen_mes: 4, tiempo_observado_min: 50 }
  - { id: T-09, nombre: "Generar reporte de control que nadie consume", entrada: {que: datos, proveedor: sistema, estructura: estructurada}, salida: {que: reporte, cliente: "[nadie]"}, aplicativo: Excel, frecuencia: semanal, volumen_mes: 4, tiempo_observado_min: 40 }
supuestos: ["volúmenes estimados de la traza", "perfil del cargo no disponible → should-be supuesto en B"]
faltantes: ["perfil del cargo / descripción de funciones"]
```

---

## ▶ PROMPT B — Diagnóstico (salida)

**Anatomía del tiempo (TE × volumen):** total ≈ **86 h/mes**.

| Categoría | Horas/mes | % |
|---|---|---|
| **VA** (valor / criterio) | 23.8 | **28%** |
| **NVA-N** (necesaria, no valor) | 59.2 | **69%** |
| **NVA** (desperdicio puro) | 3.1 | **4%** |

> **Lectura:** solo ~28% del tiempo es trabajo de criterio/liderazgo (lo que de verdad agrega valor).
> El 69% es coordinación necesaria pero **altamente automatizable**. Ahí está la palanca.

**Top desperdicios:** sobreprocesamiento (#4, re-digitación T-08), movimiento (#6, triage T-01),
sobreproducción (#1, reporte T-09). **Cuello de botella:** T-01 (25.3 h/mes).

**ECRS — Eliminar:** **T-09** (reporte que nadie consume) → **se elimina**. Libera **3.1 h/mes**. *No pasa a ruteo.*

**Análisis de variación** (should-be del perfil = `[SUPUESTO]`):

| Categoría | %real | %should-be | variación |
|---|---|---|---|
| VA | 28% | 50% | **−22 pp** |
| NVA-N | 69% | 45% | +24 pp |
| NVA | 4% | 5% | −1 pp |

> El coordinador está **22 pp por debajo** del tiempo esperado en trabajo de valor. Recuperar la coordinación
> automatizable reinvierte ese tiempo en liderazgo.

**Tiempo estándar por tarea** (TE = TO × 1.0 × 1.15):

| Tarea | TO min | TE min | vol/mes | valor | nivel 0–4 | ECRS |
|---|---|---|---|---|---|---|
| T-01 | 60 | 69 | 22 | NVA-N | 1 | Simplificar |
| T-02 | 120 | 138 | 4 | NVA-N | 1 | Combinar |
| T-03 | 25 | 28.75 | 22 | NVA-N | 1 | Mantener |
| T-04 | 90 | 103.5 | 4 | NVA-N | 1 | Simplificar |
| T-05 | 180 | 207 | 1 | NVA-N | 1 | Mantener |
| T-06 | 40 | 46 | 22 | VA | 0 | Mantener |
| T-07 | 45 | 51.75 | 8 | VA | 0 | Mantener |
| T-08 | 50 | 57.5 | 4 | NVA-N | 1 | Simplificar |
| T-09 | 40 | 46 | 4 | NVA | 1 | **Eliminar** |

**Pertinencia psicosocial (§8) — bienestar:**
- **Candidatura Alta:** T-01 (correo) y T-02 (reporte) — alto volumen repetitivo con sobretiempo/ritmo; automatizar **descarga**.
- **Candidatura Media:** T-03, T-04, T-08.
- **Candidatura Baja → potenciar persona:** T-06 (consultas de criterio), T-07 (1:1 de liderazgo).
- **No automatizar como primera respuesta:** ninguna en este n=1; si el sobretiempo viniera de falta de personal o metas mal dimensionadas, se elevaría como **gestión**, no como tecnología.

**Contrato realizado (objeto-tarea enriquecido, §8):**
```yaml
- id: T-01   # candidato fuerte: se automatiza para DESCARGAR
  carga_psicosocial: { ritmo_acelerado: true, pausas_limitadas: false, sobretiempo: true }
  candidatura_bienestar: "Alta"
  salvaguarda: "validación humana del triage antes de actuar; medir reducción de carga, no velocidad"
- id: T-06   # criterio/liderazgo: NO se automatiza, se potencia
  carga_psicosocial: { ritmo_acelerado: false, pausas_limitadas: false, sobretiempo: false }
  candidatura_bienestar: "Baja"
  salvaguarda: "n/a (queda en la persona; IA solo de apoyo)"
```

---

## ▶ PROMPT C — Ruteo + batería + caso de uso (salida)

### Parte 1 — Roadmap de ruteo (ordenado por ahorro)

| Tarea | Ruteo | Herramienta candidata | %red. | **Ahorro h/mes** | Ahorro $/mes |
|---|---|---|---|---|---|
| T-01 Depurar correo | **IA** | Copilot (clasificar/priorizar/borradores) | 50% | **12.65** | $506.000 |
| T-03 Agendar reuniones | **Automatización** | Power Automate + Bookings | 65% | **6.85** | $274.000 |
| T-02 Reporte semanal | **Hiperautomatización** | Power Automate + Copilot | 70% | **6.44** | $257.600 |
| T-04 Seguimiento actas | **IA** | Copilot (extraer compromisos) | 60% | **4.14** | $165.600 |
| T-08 Re-digitar datos | **Automatización** | Power Automate / RPA | 80% | **3.07** | $122.800 |
| T-05 Presentación | **IA** | Copilot en PowerPoint | 50% | **1.73** | $69.200 |
| T-06 Consultas criterio | **Humano** (potenciar) | Copilot solo como apoyo | 10% | 1.69 | $67.600 |
| T-07 1:1 liderazgo | **Humano** (potenciar) | Copilot prepara notas | 5% | 0.35 | $14.000 |

**Totales (ruteo):** **≈ 36.9 h/mes** y **≈ $1.477.000 COP/mes**. + Eliminación T-09: **3.1 h/mes** ($122.800).
**Total recuperable ≈ 40 h/mes (~46% de la jornada) ≈ $1.6M COP/mes.** *Supuestos: costo hora y volúmenes arriba.*

> Reinversión: las ~40 h/mes liberadas suben el trabajo de valor (VA) del 28% hacia la meta de 45–50%.

**Salvaguardas (§8) por tarea ruteada:** validación humana del triage de correo (T-01) antes de actuar;
revisión del reporte autogenerado (T-02); el criterio y el liderazgo (T-06, T-07) quedan en la persona, con
la IA solo de apoyo. Ninguna tarea aumenta el ritmo exigido — la meta es **menos sobretiempo y más foco**.

> **Triangulación con evidencia:** el −50% del triage de correo (T-01) y el −70% del reporte (T-02) caen dentro
> de los rangos observados en RCT (Noy-Zhang 2023: −40% en redacción; Peng 2023: −56% en código). Son
> **supuestos del piloto** a validar con el antes/después real (la percepción engaña — METR 2025). Detalle:
> [`../80_Informacion_Base/Estado_del_Arte_Adopcion_IA/aplicacion_evidencia.md`](../80_Informacion_Base/Estado_del_Arte_Adopcion_IA/aplicacion_evidencia.md).

### Parte 2 — Batería de indicadores (≤5, etiquetada persona/agente)

| ID | Nombre | Fórmula | Unidad | Frec. | Línea base | Meta | Fuente | **Ejecuta** | Tipo |
|---|---|---|---|---|---|---|---|---|---|
| IND-01 | % tiempo en trabajo de valor | h VA / h totales | % | Mensual | 28% | 45% | Viva | **Persona** | Impacto |
| IND-02 | Horas liberadas por IA/automatización | Σ ahorro_h_mes | h/mes | Mensual | 0 | 30 | Roadmap+Viva | **Agente** | Impacto |
| IND-03 | % correos priorizados por IA | correos IA / total | % | Mensual | 0% | 70% | Copilot/flujo | **Agente** | Gestión |
| IND-04 | Tiempo de ciclo del reporte semanal | min por reporte | min | Semanal | 138 | 45 | Flujo | **Agente** | Gestión |
| IND-05 | % compromisos de actas con seguimiento auto | auto / total | % | Mensual | 0% | 80% | Flujo | **Agente** | Gestión |

**Lectura persona vs. agente:** IND-01 mide trabajo **humano** (criterio/liderazgo) → ahí NO se aplica IA, se
**potencia**. IND-02..05 miden lo ejecutado por **agente/tecnología** → ahí sí aplica IA/automatización.

### Parte 3 — Caso de uso (plantilla estándar) — el de mayor impacto

| Campo | Valor |
|---|---|
| Nombre | Asistente de IA para triage y respuesta de correo |
| Proceso de origen (análisis A→B→C) | Jornada de coordinación (n=1) |
| Tarea que ataca | T-01 (cuello de botella, 25.3 h/mes) |
| Ruteo | IA · **Herramienta:** Copilot 365 (Outlook) |

**Problema (cuantificado):** depurar la bandeja consume **25.3 h/mes** (la mayor tarea individual); es trabajo
repetitivo de bajo juicio sobre texto no estructurado.

**Solución:** Copilot clasifica y prioriza el correo, sugiere borradores y agrupa lo accionable; el coordinador
solo valida y decide.

**Prerrequisito (ECRS):** primero **simplificar** con reglas de bandeja; luego aplicar IA.

**Impacto esperado (compromiso):**

| Dimensión de negocio | Impacto | Indicador |
|---|---|---|
| Eficiencia operativa | **12.65 h/mes** liberadas (50% de 25.3 h) | IND-02 |
| Talento (experiencia/productividad) | menos carga repetitiva; +tiempo de liderazgo | IND-01 |

**Cálculo:** `TE 69 min × 22 × 50% ÷ 60 = 12.65 h/mes` → `× $40.000 = $506.000 COP/mes`. Supuestos arriba.
**Prioridad:** impacto **Alto**, facilidad **Fácil** (Copilot ya licenciado) → cuadrante quick-win. *(P5 automatizará esta puntuación.)*

---

## ✅ Verificación del DoD de P1
- [x] 3 prompts encadenados por contrato YAML (A→B→C) sin pérdida de información.
- [x] Salidas en esquema estándar (ficha, batería, caso de uso).
- [x] ≥1 indicador **persona** (IND-01) y ≥1 **agente** (IND-02..05).
- [x] Ahorro **cuantificado** con supuestos explícitos (≈40 h/mes).
- [x] ECRS aplicado antes de rutear (T-09 eliminado, no automatizado).
- [x] Pertinencia psicosocial evaluada (§8): candidatura de bienestar por tarea + salvaguardas; gate "no automatizar" considerado.
- [x] Estimaciones trianguladas contra evidencia (rangos de RCT) y marcadas como supuestos a validar.
- [ ] Repetir con la **traza digital real** del usuario (paso privado, fuera de la demo pública).
