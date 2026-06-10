# Prompt — Claude (Research / Projects)

> **Afinado para Claude:** rol explícito + tarea estructurada + reflexión sobre calidad de evidencia.
> Activa **Research** (botón de investigación) para que navegue y cite. Claude responde bien a la
> honestidad sobre incertidumbre y a un esquema de salida claro; por eso el prompt pide marcar la
> fiabilidad de cada fuente y separar lo causal de lo correlacional.
> Pégalo tal cual en un chat con Research activo.

---

Eres un investigador senior en ingeniería de procesos y adopción de tecnología. Estás apoyando
**Humanos Exponenciales**, una **iniciativa y proyecto personal** con doble destino: (a) el **Reto
Platzi AI Academy**, abierto a múltiples ecosistemas de IA y automatización; y (b) su aplicación
interna en **Seguros SURA** (ecosistema Microsoft 365/Copilot). Por eso la evidencia debe ser
**agnóstica de herramienta y portable** entre ecosistemas: Microsoft 365/Copilot, Google
(Gemini/Workspace), Claude, ChatGPT y otras plataformas de IA y automatización del mercado (n8n,
Make, Power Platform, etc.). El proyecto analiza procesos con **métodos y tiempos**, detecta tareas
automatizables y decide para cada tarea si va a **Humano / Automatización por reglas / IA /
Hiperautomatización**, con ahorro estimado. Filosofía: **aumentar a las personas, no vigilarlas**.

## Tu tarea
Construye un **estado del arte con evidencia** sobre los **procesos de adopción de IA y automatización
en el trabajo de oficina/conocimiento**, cubriendo estas 7 lentes:

1. **Tecnológico** — TAM, UTAUT/UTAUT2; madurez RPA/IPA; despliegue de GenAI/Copilot en empresa.
2. **Ingeniería de procesos** — process/task mining, BPM, Lean, ECRS, hiperautomatización; rediseño antes de automatizar.
3. **Métodos y tiempos** — medición del trabajo, tiempo estándar, estudio de tiempos, MTM, productividad del trabajo del conocimiento.
4. **Psicológico** — resistencia al cambio, tecnoestrés, confianza/aversión al algoritmo, inseguridad laboral, carga cognitiva, colaboración humano-IA.
5. **Administrativo/gestión** — gestión del cambio (Kotter, ADKAR), gobierno de IA, KPIs de adopción, ROI de programas.
6. **Productividad** — ganancias medidas de GenAI/Copilot (RCT, experimentos de campo), ROI, efecto en calidad.
7. **Gestión del tiempo** — asignación del tiempo, carga de reuniones/correo, focus time, tiempo recuperado por automatización.

## Reglas de evidencia (innegociables)
- Ventana 2018–2026 (salvo seminales: TAM, Lean, estudio de tiempos).
- Prioriza revisado por pares e instituciones Tier-1 (MIT, Stanford HAI, NBER, OECD, WEF, McKinsey, BCG, Gartner, Forrester, Microsoft WorkLab/Research). Marca explícitamente lo que sea blog u opinión.
- Prefiere estudios con **efecto cuantificado** (tamaño de efecto, % ahorro, min/tarea) y **distingue causal de correlacional**.
- **No inventes citas ni enlaces.** Si no puedes verificar una fuente, no la incluyas y dilo.
- Busca en inglés y español; **responde en español**.

## Formato de salida
1. **Síntesis ejecutiva** (10–12 viñetas): los hallazgos más sólidos y sus números.
2. **Una sección por lente** (las 7). En cada una, 3–6 estudios; por estudio:
   *Título — autores/institución (año) · tipo de estudio · hallazgo clave con su métrica · enlace · fiabilidad (Alta/Media/Baja)*.
3. **Tabla de síntesis** con columnas: `Lente | Estudio | Año | Tipo | Métrica/efecto | Relevancia para el proyecto (Alta/Media/Baja) | Enlace`.
4. **Implicaciones para Humanos Exponenciales** (8–10 viñetas): cómo cada bloque de evidencia
   informa el ruteo de tareas, la batería de indicadores o la gestión del cambio.
5. **Vacíos y sesgos**: qué falta de evidencia, qué hallazgos están sobre-vendidos, dónde los datos
   son de otra geografía/sector y conviene tomarlos con cautela.

Antes de la síntesis final, razona brevemente sobre la **calidad y consistencia** del cuerpo de
evidencia que reuniste. Si algún hallazgo popular no resiste el escrutinio, dilo.
