# Rúbricas de Métodos y Tiempos — el núcleo de ingeniería del motor

> Fuente de verdad de los criterios de análisis. Las usan los **Prompts A, B y C** (`../prompts/`).
> No negociables: son los fundamentos de ingeniería del método. Versionar cambios aquí, no en los prompts.
> Idioma de trabajo: español. Toda estimación de impacto debe quedar **cuantificada** (tiempo/ahorro).

Índice:
1. Clasificación de valor (VA / NVA-necesaria / NVA-puro)
2. Los 7+1 desperdicios Lean
3. ECRS (antes de automatizar)
4. Tiempo estándar (estimación desde la traza digital)
5. Matriz de ruteo de intervención (Humano / Automatización / IA / Hiperautomatización)
6. Nivel de evolución tecnológica (0–4)
7. Análisis de variación (real vs. should-be)
8. Pertinencia psicosocial (bienestar) — filtro antes del ruteo

---

## 1. Clasificación de valor

Cada tarea atómica se clasifica en **una** categoría. Criterio: la perspectiva del cliente del proceso (interno o externo).

| Categoría | Definición | Pregunta de prueba | Acción por defecto |
|---|---|---|---|
| **VA** — Valor agregado | Transforma la entrada hacia el resultado relevante; el cliente lo pagaría/valoraría. | ¿El cliente notaría su ausencia y la rechazaría? | Conservar y **optimizar**. |
| **NVA-N** — No agrega valor pero es necesaria | No transforma, pero es exigida por norma, control, riesgo o habilitador. | ¿La elimino sin incumplir norma/control? Si **no** → NVA-N. | **Simplificar / automatizar** (tras ECRS). |
| **NVA** — No agrega valor (desperdicio puro) | No transforma y no es necesaria; es muda. | ¿Desaparece sin consecuencia para cliente ni cumplimiento? Si **sí** → NVA. | **Eliminar** (ECRS-E primero). |

**Regla de oro:** nunca se rutea a automatización/IA una tarea **NVA** sin antes intentar eliminarla. Automatizar desperdicio = desperdicio más rápido.

Salida esperada por tarea: `valor ∈ {VA, NVA-N, NVA}` + justificación de 1 línea.

---

## 2. Los 7+1 desperdicios Lean

Etiquetar cada hallazgo con uno o más desperdicios. El **+1** conecta con el objetivo de "crecer a las personas".

| # | Desperdicio | Señal típica en trabajo de oficina / conocimiento |
|---|---|---|
| 1 | **Sobreproducción** | Reportes que nadie lee; informes "por si acaso". |
| 2 | **Espera** | Esperar aprobaciones, datos, respuestas de otra área. |
| 3 | **Transporte** | Reenviar información entre sistemas/personas; copiar-pegar entre apps. |
| 4 | **Sobreprocesamiento** | Re-digitar lo mismo en 2 sistemas; formatear manualmente; doble validación redundante. |
| 5 | **Inventario** | Bandejas/colas de solicitudes acumuladas; backlog de correos. |
| 6 | **Movimiento** | Buscar archivos, navegar entre pantallas, cambiar de aplicación. |
| 7 | **Defectos / reprocesos** | Errores de registro, devoluciones, cancelaciones, correcciones. |
| **+1** | **Talento subutilizado** | Persona experta haciendo tareas repetitivas de bajo juicio. |

Salida esperada por hallazgo: `desperdicios ⊆ {1..7,+1}` + evidencia (cita/dato). En el YAML/BD el **+1** se codifica como `8`.

---

## 3. ECRS — antes de automatizar

Orden obligatorio. Aplicar **en secuencia**; solo lo que sobrevive pasa al ruteo (sección 5).

| Paso | Pregunta | Resultado |
|---|---|---|
| **E — Eliminar** | ¿La tarea es necesaria? ¿Aporta valor? | Si no → eliminar. No avanza. |
| **C — Combinar** | ¿Puede unirse con otra tarea/rol/sistema para evitar transporte/espera? | Fusionar; reduce handoffs. |
| **R — Reordenar** | ¿Cambiar la secuencia reduce esperas o reprocesos? | Re-secuenciar. |
| **S — Simplificar** | ¿Puede estandarizarse/reducirse pasos antes de cualquier tecnología? | Estandarizar; deja la tarea "legible" para IA/automatización. |

Salida esperada por tarea: `ecrs ∈ {Eliminar, Combinar, Reordenar, Simplificar, Mantener}` + cómo.

---

## 4. Tiempo estándar (estimación desde la traza digital)

Objetivo: convertir duraciones observadas en un **tiempo estándar por tarea** para cuantificar el ahorro.

**Fórmula:**

```
Tiempo estándar (TE) = Tiempo normal (TN) × (1 + Suplementos)
Tiempo normal (TN)   = Tiempo observado promedio (TO) × Factor de valoración (FV)
```

- **TO (tiempo observado):** promedio de la duración por tarea en la traza.
  - *Traza digital (medición):* duración de reuniones (calendario), tiempo en correo, chats. En Microsoft 365 sale de Viva Insights/Graph; en Google Workspace, de Time Insights/Takeout; en cualquier ecosistema, de apps de registro de tiempo (ver `../GUIA_DE_INSUMOS.md`).
  - *Registro guiado (estructura + confirmación):* la persona aporta tareas y entregables; los **tiempos los propone el sistema desde la traza** y la persona los **confirma/ajusta**. Lo que venga de autoreporte se marca `[SUPUESTO]` y se **triangula** con la traza (la percepción engaña — METR 2025).
  - *Fuente futura:* task mining (captura automática a nivel de clic), cuando esté disponible.
- **FV (factor de valoración):** ajuste por ritmo. Por defecto **1.0** (traza digital ≈ ritmo real). Documentar si se cambia.
- **Suplementos:** holguras por interrupción/fatiga/cambio de contexto. Por defecto **15%** (trabajo de conocimiento con multitarea). Documentar la base.

**Ahorro por caso:**

```
Ahorro (h/mes) = TE × Volumen mensual × % reducción esperado (según ruteo, sección 5)
Ahorro ($/mes) = Ahorro (h/mes) × costo hora del rol
```

Reglas: indicar **siempre supuestos** (FV, suplementos, costo hora, volumen). Si falta un dato, declararlo como supuesto explícito y marcar la sensibilidad. Nunca "creo que sí" — siempre número + supuesto.

> **Sustento empírico:** los recortes de tiempo son anclas de plausibilidad, no promesas. Validar con el
> antes/después real (la percepción engaña — METR 2025). Ver `80_Informacion_Base/Estado_del_Arte_Adopcion_IA/aplicacion_evidencia.md`.

---

## 5. Matriz de ruteo de intervención

Cada tarea sobreviviente de ECRS se rutea a **un** destino según 4 ejes. Evaluar cada eje Alto/Bajo.

| Eje | Bajo | Alto |
|---|---|---|
| **Volumen** | pocas repeticiones/mes | muchas repeticiones/mes |
| **Variabilidad** | siempre igual | muchos casos/excepciones |
| **Estructura de la entrada** | dato estructurado/legible | texto libre / no estructurado |
| **Nivel de juicio** | regla clara, sin criterio | requiere criterio/decisión experta |

**Reglas de decisión (en orden):**

| Destino | Condición | % reducción esperado (rango por defecto) |
|---|---|---|
| **Humano (potenciar persona)** | Nivel de juicio **Alto** y Volumen Bajo → es trabajo de criterio. | 0–10% (apoyo, no reemplazo) |
| **Automatización por reglas** (Power Automate / RPA) | Variabilidad **Baja** + Entrada **estructurada** + Juicio **Bajo** + Volumen Alto. | 50–80% |
| **IA** (clasificación/NLP/generación) | Entrada **no estructurada** (texto libre) **o** variabilidad media, con juicio Bajo-Medio. | 40–70% |
| **Hiperautomatización** (IA + automatización orquestadas) | Volumen Alto + Entrada no estructurada + varios sistemas + juicio Bajo-Medio. | 60–85% |

Salida esperada por tarea: `ruteo ∈ {Humano, Automatización, IA, Hiperautomatización}` + `%reducción` + herramienta candidata (priorizar lo ya licenciado en tu organización: en Microsoft 365, Power Automate, Power Apps, Copilot/Copilot Studio, Power BI; en otros ecosistemas, sus equivalentes como Zapier/Make/n8n, AppSheet o Looker).

> **Copilot no es la única herramienta.** Elegir según el caso; documentar el porqué.

> **Sustento empírico (rangos):** IA en texto/no estructurado ~40–56% de ahorro de tiempo (Noy-Zhang 2023;
> Peng 2023). El mayor efecto es en personas en curva de aprendizaje y tareas repetitivas; en trabajo experto
> la IA puede no aportar (Brynjolfsson 2025; METR 2025) → ese juicio va a **Humano (potenciar)**. Detalle:
> `Estado_del_Arte_Adopcion_IA/aplicacion_evidencia.md` (decisiones 1–4).

---

## 6. Nivel de evolución tecnológica (0–4)

Diagnóstico del estado actual de cada actividad/proceso (qué tan lista está para IA).

| Nivel | Nombre | Descripción |
|---|---|---|
| 0 | **Manual** | Todo a mano; sin sistema. |
| 1 | **Digital básica** | Office/correo, sin flujo. |
| 2 | **Sistematizado** | Sistema transaccional, pasos manuales entre sistemas. |
| 3 | **Automatizado** | Flujos/RPA ejecutan pasos sin persona. |
| 4 | **Inteligencia aumentada** | IA decide/clasifica/genera; persona supervisa. |

Salida esperada por actividad: `nivel ∈ {0,1,2,3,4}`. El salto de nivel objetivo orienta el ruteo.

---

## 7. Análisis de variación (real vs. should-be)

Comparar la actividad **real** (Viva/Graph/Excel) contra el **valor esperado del perfil del cargo** (should-be).

```
Variación = % tiempo real en categoría − % tiempo should-be en categoría
```

- Categorías sugeridas: VA, NVA-N, NVA (sección 1) y/o tipos de actividad propios del rol.
- Lectura: una variación positiva grande en NVA/NVA-N señala la mayor palanca de productividad.
- **Gap habitual:** si no hay perfil del cargo documentado, redáctalo (funciones del rol y % de tiempo esperado por categoría) o declara el should-be como supuesto y márcalo.

Salida esperada: tabla `categoría | %real | %should-be | variación` + lectura de 2–3 líneas.

---

## 8. Pertinencia psicosocial (bienestar) — filtro antes del ruteo

Fuente: la dimensión de **demandas cuantitativas** de los instrumentos estándar de riesgo psicosocial
(¿el volumen de trabajo cabe en el tiempo disponible?). Principio: **no se automatiza para exigir más; se automatiza
para descargar y reducir riesgo.** Conecta con el +1 de Lean (talento subutilizado) y con "crecer a las personas".

Por cada tarea con sobrecarga, leer las **demandas cuantitativas** (ritmo acelerado, pausas limitadas,
sobretiempo) y clasificar la candidatura:

| Nivel | Criterio |
|---|---|
| **Alta** | 2–3 condiciones, recurrente, con componentes repetitivos y medibles. Buen candidato si la solución **descarga**. |
| **Media** | 1 condición clara; analizar datos/variabilidad/juicio antes de automatizar. |
| **Baja** | No explica la sobrecarga; depende de criterio experto, relación humana, cuidado o liderazgo → **potenciar persona**. |
| **No automatizar (1ª respuesta)** | La sobrecarga viene de falta de personal, metas mal dimensionadas, prioridades contradictorias o cultura → **intervención organizacional**, no tecnología. |

**Reglas:**
- Una tarea **No automatizar** NO pasa a ruteo tecnológico (igual que ECRS-Eliminar): se eleva como gestión.
- Toda tarea ruteada a tecnología lleva una **salvaguarda** (validación humana, explicabilidad, rediseño de
  metas, pausas protegidas, medición de reducción de carga). Evitar: más ritmo, vigilancia, pérdida de autonomía.
- **Señal de éxito** del caso: menos tiempo bajo presión / menos sobretiempo / pausas reales — no solo velocidad.

Salida esperada por tarea: `candidatura_bienestar ∈ {Alta, Media, Baja, No_automatizar}` + `salvaguarda`.

> **Sustento empírico:** automatizar para exigir más empeora el bienestar (tecnoestrés baja la satisfacción —
> JD-R 2025; 77% reporta más carga — Upwork 2024). La IA además puede equivocarse con seguridad (Dell'Acqua
> 2023: −19 pp fuera de la frontera) → por eso el gate "No automatizar" y la salvaguarda con validación humana.

---

## Esquema de datos por tarea (contrato entre prompts)

Para que A → B → C encadenen sin pérdida, cada tarea viaja con este registro (el "objeto tarea"):

```yaml
id: T-01
nombre: "Verbo en infinitivo + objeto"        # A
descripcion: "..."                              # A
rol_ejecutante: "..."                           # A (RACI: Ejecutante=R)
entrada: { que: "...", proveedor: "...", estructura: "estructurada|no_estructurada" }  # A
salida:  { que: "...", cliente: "..." }         # A
aplicativo: "Sistema|Outlook|Excel|..."          # A
frecuencia: "diaria|semanal|mensual"            # A
volumen_mes: 0                                   # A/B
tiempo_observado_min: 0                          # A (desde la traza); B lo valida (sección 4)
tiempo_estandar_min: 0                           # B (sección 4)
valor: "VA|NVA-N|NVA"                            # B (sección 1)
valor_just: "..."                                # B (sección 1, justificación de 1 línea)
desperdicios: [1,4,6]                            # B (sección 2; el +1 talento = 8)
nivel_evolucion: 0                               # B (sección 6)
ecrs: "Eliminar|Combinar|Reordenar|Simplificar|Mantener"  # B (sección 3)
ecrs_como: "..."                                 # B (sección 3, cómo aplicarlo)
ruteo: "Humano|Automatizacion|IA|Hiperautomatizacion"     # C (sección 5)
pct_reduccion: 0.0                               # C (sección 5)
ahorro_h_mes: 0.0                                # C (sección 4)
herramienta_candidata: "Power Automate|Copilot|..."       # C
indicador_asociado: "ID indicador en la batería"          # C
# --- Pertinencia psicosocial / bienestar (sección 8) ---
carga_psicosocial: { ritmo_acelerado: false, pausas_limitadas: false, sobretiempo: false }  # B
candidatura_bienestar: "Alta|Media|Baja|No_automatizar"   # B (sección 8)
continua_a_ruteo: true                           # B: false si ecrs = Eliminar O candidatura_bienestar = No_automatizar
salvaguarda: "validación humana | explicabilidad | rediseño de metas | pausas protegidas | …"  # C
```
