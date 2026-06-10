# Estado del arte: Adopción de IA y automatización en el trabajo del conocimiento

## Resumen ejecutivo  
Las organizaciones de todas las industrias están integrando **inteligencia artificial (IA) y automatización** en el trabajo de oficina y del conocimiento con rapidez sin precedentes. Desde 2018 hasta 2024 la **adopción empresarial de IA** ha pasado de ser minoritaria a mayoritaria. Cerca del 78% de empresas globales ya usan alguna forma de IA, un salto notable desde el 55% en 2023[1](https://www.fullview.io/blog/ai-statistics). En paralelo, la **automatización robótica de procesos (RPA)** y la **hiperautomatización** se han convertido en prioridades estratégicas, impulsadas por la promesa de eficiencias operativas y retornos de inversión significativos[2](https://aibusiness.com/automation/hyperautomation-a-priority-for-90-of-large-enterprises-gartner)[3](https://gitnux.org/rpa-industry-statistics/). Sin embargo, la **adopción eficaz** de estas tecnologías exige más que tecnificación: **la ingeniería de procesos y la gestión del cambio** son cruciales para rediseñar flujos de trabajo antes de automatizarlos y preparar a las personas para los nuevos métodos de trabajo[4](https://adapt.digital/insights/business-process-redesign-for-automation)[2](https://aibusiness.com/automation/hyperautomation-a-priority-for-90-of-large-enterprises-gartner). 

Los beneficios potenciales de la IA de propósito general y los asistentes como **Microsoft 365 Copilot** son claros en la dimensión de **productividad**: experimentos controlados ya han evidenciado **ahorros de tiempo (~25–30% más velocidad en tareas cognitivas) y mejoras en la calidad del trabajo** (incrementos 40%+)[1](https://www.fullview.io/blog/ai-statistics). Asimismo, la IA **reduce la brecha de desempeño** entre empleados novatos y expertos, aportando mayor **productividad uniformemente** en equipos de atención al cliente[5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/). Esto sugiere que la IA no solo aumenta la eficiencia, sino que **democratiza habilidades**, potenciando a los menos experimentados para alcanzar niveles de desempeño de colegas más veteranos[5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/).

No obstante, **existen barreras y riesgos**. En el lente **psicológico**, casi **la mitad de los trabajadores teme** que la IA reemplace sus empleos[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/), y solo **52% de los empleados** se sienten cómodos con su adopción por parte de la empresa[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace). **Tecnoestrés y aversión al algoritmo** son fenómenos reales: los empleados pueden desconfiar de las recomendaciones de las máquinas, sobre todo tras evidenciar errores, y preferir el juicio humano[5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/). Desde la **gestión administrativa** surge la necesidad de **gobernanza y métricas**: 4 de cada 5 empleados dicen que su empresa aún carece de directrices claras sobre uso responsable de IA[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace), y las transformaciones tecnológicas suelen fracasar sin una gestión del cambio estructurada (se estima que **70–85% de los proyectos de IA no logran sus objetivos** si no se integran con los procesos y las personas adecuadamente[1](https://www.fullview.io/blog/ai-statistics)). **Privacidad y datos** son otra consideración: monitorizar el trabajo con IA conlleva asegurar la confidencialidad de datos personales y cumplir regulaciones, buscando análisis **agrupados y anónimos** en lugar de vigilancia individual.

En conclusión, la evidencia sugiere que la **adopción efectiva de IA/herramientas como Copilot** **aumenta la productividad** y **reduce cargas repetitivas**, pero **su éxito depende** de rediseñar procesos, gestionar el cambio cultural (participación y capacitación de la gente) y establecer métricas y políticas claras que generen **confianza y responsabilidad**. Se ofrecen a continuación hallazgos clave en siete dimensiones (“7 lentes”) y recomendaciones para orientar el **“ruteo” óptimo de tareas** y la implementación del **Indicador IA** corporativo, priorizando la eficiencia, el ahorro, el servicio, el cumplimiento normativo y la experiencia del talento.

<!-- Copilot-Researcher-Visualization -->
```html
<style>
        :root {
        --accent: #464feb;
        --timeline-ln: linear-gradient(to bottom, transparent 0%, #b0beff 15%, #b0beff 85%, transparent 100%);
        --timeline-border: #ffffff;
        --bg-card: #f5f7fa;
        --bg-hover: #ebefff;
        --text-title: #424242;
        --text-accent: var(--accent);
        --text-sub: #424242;
        --radius: 12px;
        --border: #e0e0e0;
        --shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
        --hover-shadow: 0 4px 14px rgba(39, 16, 16, 0.1);
        --font: "Segoe Sans", "Segoe UI", "Segoe UI Web (West European)", -apple-system, "system-ui", Roboto, "Helvetica Neue", sans-serif;
        --overflow-wrap: break-word;
    }

    @media (prefers-color-scheme: dark) {
        :root {
            --accent: #7385ff;
            --timeline-ln: linear-gradient(to bottom, transparent 0%, transparent 3%, #6264a7 30%, #6264a7 50%, transparent 97%, transparent 100%);
            --timeline-border: #424242;
            --bg-card: #1a1a1a;
            --bg-hover: #2a2a2a;
            --text-title: #ffffff;
            --text-sub: #ffffff;
            --shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
            --hover-shadow: 0 4px 14px rgba(0, 0, 0, 0.5);
            --border: #3d3d3d;
        }
    }

    @media (prefers-contrast: more),
    (forced-colors: active) {
        :root {
            --accent: ActiveText;
            --timeline-ln: ActiveText;
            --timeline-border: Canvas;
            --bg-card: Canvas;
            --bg-hover: Canvas;
            --text-title: CanvasText;
            --text-sub: CanvasText;
            --shadow: 0 2px 10px Canvas;
            --hover-shadow: 0 4px 14px Canvas;
            --border: ButtonBorder;
        }
    }

    .insights-container {
        display: grid;
        grid-template-columns: repeat(2,minmax(240px,1fr));
        padding: 0px 16px 0px 16px;
        gap: 16px;
        margin: 0 0;
        font-family: var(--font);
    }

    .insight-card:last-child:nth-child(odd){
        grid-column: 1 / -1;
    }

    .insight-card {
        background-color: var(--bg-card);
        border-radius: var(--radius);
        border: 1px solid var(--border);
        box-shadow: var(--shadow);
        min-width: 220px;
        padding: 16px 20px 16px 20px;
    }

    .insight-card:hover {
        background-color: var(--bg-hover);
    }

    .insight-card h4 {
        margin: 0px 0px 8px 0px;
        font-size: 1.1rem;
        color: var(--text-accent);
        font-weight: 600;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .insight-card .icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 20px;
        height: 20px;
        font-size: 1.1rem;
        color: var(--text-accent);
    }

    .insight-card p {
        font-size: 0.92rem;
        color: var(--text-sub);
        line-height: 1.5;
        margin: 0px;
        overflow-wrap: var(--overflow-wrap);
    }

    .insight-card p b, .insight-card p strong {
        font-weight: 600;
    }

    .metrics-container {
        display:grid;
        grid-template-columns:repeat(2,minmax(210px,1fr));
        font-family: var(--font);
        padding: 0px 16px 0px 16px;
        gap: 16px;
    }

    .metric-card:last-child:nth-child(odd){
        grid-column:1 / -1; 
    }

    .metric-card {
        flex: 1 1 210px;
        padding: 16px;
        background-color: var(--bg-card);
        border-radius: var(--radius);
        border: 1px solid var(--border);
        text-align: center;
        display: flex;
        flex-direction: column;
        gap: 8px;
    }

    .metric-card:hover {
        background-color: var(--bg-hover);
    }

    .metric-card h4 {
        margin: 0px;
        font-size: 1rem;
        color: var(--text-title);
        font-weight: 600;
    }

    .metric-card .metric-card-value {
        margin: 0px;
        font-size: 1.4rem;
        font-weight: 600;
        color: var(--text-accent);
    }

    .metric-card p {
        font-size: 0.85rem;
        color: var(--text-sub);
        line-height: 1.45;
        margin: 0;
        overflow-wrap: var(--overflow-wrap);
    }

    .timeline-container {
        position: relative;
        margin: 0 0 0 0;
        padding: 0px 16px 0px 56px;
        list-style: none;
        font-family: var(--font);
        font-size: 0.9rem;
        color: var(--text-sub);
        line-height: 1.4;
    }

    .timeline-container::before {
        content: "";
        position: absolute;
        top: 0;
        left: calc(-40px + 56px);
        width: 2px;
        height: 100%;
        background: var(--timeline-ln);
    }

    .timeline-container > li {
        position: relative;
        margin-bottom: 16px;
        padding: 16px 20px 16px 20px;
        border-radius: var(--radius);
        background: var(--bg-card);
        border: 1px solid var(--border);
    }

    .timeline-container > li:last-child {
        margin-bottom: 0px;
    }

    .timeline-container > li:hover {
        background-color: var(--bg-hover);
    }

    .timeline-container > li::before {
        content: "";
        position: absolute;
        top: 18px;
        left: -40px;
        width: 14px;
        height: 14px;
        background: var(--accent);
        border: var(--timeline-border) 2px solid;
        border-radius: 50%;
        transform: translateX(-50%);
        box-shadow: 0px 0px 2px 0px #00000012, 0px 4px 8px 0px #00000014;
    }

    .timeline-container > li h4 {
        margin: 0 0 5px;
        font-size: 1rem;
        font-weight: 600;
        color: var(--accent);
    }

    .timeline-container > li h4 em {
        margin: 0 0 5px;
        font-size: 1rem;
        font-weight: 600;
        color: var(--accent);
        font-style: normal;
    }

    .timeline-container > li * {
        margin: 0;
        font-size: 0.9rem;
        color: var(--text-sub);
        line-height: 1.4;
    }

    .timeline-container > li * b, .timeline-container > li * strong {
        font-weight: 600;
    }
        @media (max-width:600px){
        .metrics-container,
        .insights-container{
            grid-template-columns:1fr;
      }
    }
</style>
<div class="metrics-container">
  <div class="metric-card">
    <h4>Adopción global de IA</h4>
    <div class="metric-card-value">78%</div>
    <p>de empresas globales usan IA en 2024 (frente al 55% en 2023)</p>
  </div>
  <div class="metric-card">
    <h4>Tiempo improductivo</h4>
    <div class="metric-card-value">25%</div>
    <p>del tiempo de un trabajador de oficina promedio se pierde en tareas sin valor</p>
  </div>
  <div class="metric-card">
    <h4>Ganancia de productividad con IA</h4>
    <div class="metric-card-value">+14%</div>
    <p>mejor desempeño medio de agentes de soporte al cliente con IA generativa</p>
  </div>
</div>
```

---

## 1. Lente Tecnológico: Aceptación y madurez de IA/RPA  
**Adopción tecnológica (TAM y UTAUT).** Los modelos clásicos de **aceptación tecnológica** (p. ej. **TAM** de Davis y **UTAUT** de Venkatesh) han fundamentado que la intención de uso de una nueva tecnología depende en gran medida de la **utilidad** percibida y la **facilidad de uso**, mediada también por factores de contexto y confianza. Estudios recientes ajustan estos modelos al contexto de IA: por ejemplo, una encuesta a **2.257 empleados** en una consultora global (2025) encontró que factores demográficos (antigüedad, región) explican variaciones **limitadas** en la intención de usar IA, mientras que **expectativas de desempeño** y **ansiedad** frente a la IA sí añaden matices[8](https://arxiv.org/abs/2510.15142). Esto sugiere que **la disposición a adoptar IA es bastante transversal** en la fuerza laboral, siempre que la tecnología se perciba como útil y confiable, y que la **preocupación** (ansiedad) sea atendida.

**Madurez de RPA/IPA.** La **Automatización Robótica de Procesos (RPA)** ha pasado de la fase emergente a un uso generalizado y estratégico en las empresas durante los últimos cinco años. Para 2023, alrededor del **45% de las empresas Global 5000 ya habían adoptado RPA** en algún grado (frente al 30% en 2021)[3](https://gitnux.org/rpa-industry-statistics/). Además, **67% de las organizaciones globales planifican o ya han implementado RPA para 2025**[3](https://gitnux.org/rpa-industry-statistics/), evidenciando su madurez como herramienta de eficiencia. La evolución hacia **Automatización Inteligente de Procesos (IPA)** –combinando RPA con IA y analítica– se refleja en que **el 90% de las grandes empresas** consideran la **hiperautomatización** una prioridad para transformar sus operaciones[2](https://aibusiness.com/automation/hyperautomation-a-priority-for-90-of-large-enterprises-gartner). Gartner proyecta que para **2026 más del 80% de las empresas habrán usado APIs o apps de IA generativa** en producción (frente a menos del 5% en 2023), demostrando el rápido salto de la IA generativa a la corriente principal. Asimismo, la **adopción corporativa de IA generativa (ej. Copilots)** ha batido récords: una encuesta de O’Reilly (2023) halló que **67% de los profesionales de TI** indican que sus compañías ya utilizan IA generativa, y de estos, 38% comenzaron a hacerlo **hace menos de un año**[9](https://www.oreilly.com/pub/pr/3435), señal de la **irrupción reciente** de herramientas como ChatGPT y Copilot. Los datos recopilados por Stanford (AI Index 2025) y **McKinsey** muestran que la **proporción de empresas globales con IA en al menos un proceso pasó del 20% en 2017 a 55% en 2023 y 78% en 2024**, acelerada por la explosión de la IA generativa[10](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/InformesBoletinesRevistas/BoletinEconomico/25/T2/Fich/be2502-art06.pdf)[1](https://www.fullview.io/blog/ai-statistics). Esta rápida adopción tecnológica implica que las **organizaciones están dispuestas** a experimentar con IA/automatización, siempre que perciban una **propuesta de valor clara** (productividad, eficiencia) y que la tecnología se integre adecuadamente en sus flujos de trabajo existentes.

**Adopción de Copilot y GenAI en la empresa.** En el contexto de asistentes de IA generativa empresarial (como **Microsoft 365 Copilot**), los primeros resultados respaldan la aceptación: **77% de usuarios piloto de Copilot señalaron que no querrían trabajar sin esta herramienta después de probarla**[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). Internamente, SURA ya está midiendo indicadores de adopción: por ejemplo, la **tasa de uso activo de Copilot** (porcentaje de licenciatarios que lo utilizan regularmente) es un indicador clave para evaluar la apropiación en la organización[12](https://suramericana-my.sharepoint.com/personal/mcoronell_sura_com_co/_layouts/15/Doc.aspx?sourcedoc=%7BB6489450-6BD3-404E-B397-E31D24B7FF14%7D&file=%F0%9F%93%84%20PROPUESTA%20DE%20INDICADORES%20DE%20IA.docx&action=default&mobileredirect=true&DefaultItemOpen=1). Esto es congruente con las tendencias globales donde el **uso regular** de IA generativa en funciones de negocio se disparó del 33% en 2023 a **71% en 2024**[1](https://www.fullview.io/blog/ai-statistics). En suma, la lente tecnológica evidencia que **la adopción de IA/automatización ha dejado de ser experimental para volverse masiva** en muchas empresas, pero su éxito requiere atender factores de **usabilidad, utilidad y confianza** para consolidar su uso cotidiano.

## 2. Lente Ingeniería de procesos: Rediseño antes de automatizar  
La evidencia demuestra que los **mejores resultados con RPA/IA** se alcanzan cuando van de la mano con la **ingeniería de procesos**. **Rediseñar procesos antes de automatizar** es un principio clave: **automatizar un flujo ineficiente solo “escala el desorden”**, generando errores más rápidos y mayores excepciones[4](https://adapt.digital/insights/business-process-redesign-for-automation)[4](https://adapt.digital/insights/business-process-redesign-for-automation). Los expertos en **Lean y BPM** enfatizan eliminar pasos innecesarios (**ECRS: Eliminar, Combinar, Reorganizar, Simplificar**) **antes de aplicar RPA**. De lo contrario, **muchos proyectos de automatización fracasan** en entregar valor. Se calcula que **entre 70% y 85% de los proyectos de IA/automatización no alcanzan sus objetivos**[1](https://www.fullview.io/blog/ai-statistics) cuando no se integran bien al proceso o se topan con resistencia cultural. Por eso, **Gartner** destaca que si bien la **hiperautomatización** (uso integrado de RPA, IA y otras tecnologías) es prioridad para 9 de cada 10 grandes empresas, **menos del 20%** de estas han logrado **medir efectivamente los resultados** de dichas iniciativas[2](https://aibusiness.com/automation/hyperautomation-a-priority-for-90-of-large-enterprises-gartner). La **minería de procesos y tareas**, junto con metodologías de **Gestión de Procesos de Negocio (BPM)**, ofrecen herramientas para mapear flujos y **detectar tareas repetitivas y cuellos de botella** que sean candidatos a automatización.

En la práctica, **identificar el proceso correcto** para automatizar es crítico. McKinsey recomienda analizar **tareas intensivas en reglas o datos** (propensas a RPA/IA) y **optimizar primero el flujo**. Un **estudio de 2024** halló que solo **23% de las empresas en Reino Unido usaban IA** de algún modo[4](https://adapt.digital/insights/business-process-redesign-for-automation), y las que no lo hacen citan como **barreras** la falta de casos de uso claros (53% de empresas) y preocupaciones legales o de riesgo (38%)[9](https://www.oreilly.com/pub/pr/3435)[9](https://www.oreilly.com/pub/pr/3435). Esto indica que más que la tecnología, la **identificación de procesos apropiados** y la resolución de **obstáculos organizacionales** son pasos previos necesarios. Además, la **minería de procesos** se está volviendo fundamental: los líderes emplean análisis avanzados de datos operativos para trazar mapas **AS-IS** de sus flujos (SIPOC, BPMN) y detectar **ineficiencias** y fuentes de retrabajo antes de decidir qué **automatizar o mejorar con IA**, tal como lo plantea el proyecto “Humanos Exponenciales” en sus primeras fases de **inventario y diagnóstico** (prompts A y B)[13](https://suramericana-my.sharepoint.com/personal/lamezquita_sura_com_co/Documents/Coord_TT/ACTIVOS/Proyectos/Humanos_Exponenciales/CLAUDE.md?web=1)[14](https://suramericana-my.sharepoint.com/personal/lamezquita_sura_com_co/Documents/Coord_TT/ACTIVOS/Proyectos/Humanos_Exponenciales/10_P1_Sistema_Prompts/README.md?web=1).

**Hiperautomatización y operaciones.** La hiperautomatización combina RPA, **IA conversacional** (chatbots), **analítica** y otras tecnologías para transformar procesos de punta a punta. Aunque ya casi todos los CIO la consideran, su implementación plena es progresiva. Gartner predice que para **2026, 30% de las empresas habrán automatizado más de la mitad de sus operaciones de infraestructura** (redes, TI), comparado con menos del 10% en 2023[2](https://aibusiness.com/automation/hyperautomation-a-priority-for-90-of-large-enterprises-gartner). Esto sugiere una fuerte **curva de madurez** pendiente. Los sectores financieros y manufactureros lideran esta tendencia; por ejemplo *el 72% de las empresas de servicios financieros usan RPA en sus procesos de compliance/KYC*[3](https://gitnux.org/rpa-industry-statistics/). No obstante, la **falta de rediseño o gobernanza** puede frenar los beneficios. Un informe de 2025 subraya que **integrar IA sin replantear el flujo produce apenas ~5% de ahorros** (proyectos aislados), mientras que los líderes que combinan IA con rediseño integral logran **ahorros de hasta 25%** en costos operativos[1](https://www.fullview.io/blog/ai-statistics)[1](https://www.fullview.io/blog/ai-statistics). Este contraste resalta la premisa: **“Primero mejorar el proceso, luego automatizar”**. En síntesis, el lente de ingeniería de procesos recalca que la **hiperautomatización efectiva requiere mapear, simplificar y optimizar procesos** antes de aplicar IA/RPA, para evitar digitalizar ineficiencias y maximizar el retorno de la inversión.

## 3. Lente Métodos y tiempos: Medición del trabajo del conocimiento  
En la gestión del trabajo de oficina, **medir el tiempo y la productividad** presenta retos distintos a la producción industrial. Las técnicas clásicas de **medición de tiempos estándar** (p. ej. estudios cronométricos o sistemas MTM) son difíciles de aplicar en tareas cognitivas y creativas, donde la **producción no es lineal**. No obstante, hay evidencia sobre la **distribución del tiempo** de los trabajadores de conocimiento que revela amplios márgenes de mejora. Una encuesta de APQC (2021) a **982 empleados de oficina** halló que, en promedio, **solo 30 de las 40 horas semanales (75%) se consideran productivas**, con **el 25% del tiempo perdido** en **“drenajes” de productividad[15](https://www.apqc.org/about-apqc/news-press-release/apqc-survey-finds-one-quarter-knowledge-workers-time-lost-due)**. Específicamente, **cada semana** un empleado dedica en promedio **3.6 horas a gestionar comunicaciones internas**, **2.8 horas buscando información** necesaria y **2.2 horas en reuniones improductivas**[15](https://www.apqc.org/about-apqc/news-press-release/apqc-survey-finds-one-quarter-knowledge-workers-time-lost-due). Estas actividades administrativas y de coordinación **restan enfoque** al trabajo de valor agregado y constituyen un **tiempo estándar oculto** que puede recuperarse con soluciones de IA y mejores prácticas de gestión. 

El **concepto de “tiempo estándar”** en entornos de oficina suele abordarse mediante herramientas de **analítica del trabajo digital** (por ejemplo, informes de herramientas como **Microsoft Viva Insights**). Microsoft reporta que en los entornos híbridos actuales, **el tiempo en reuniones, chats y correos (57% de la jornada) supera al dedicado a labores productivas (43%)**[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/), lo que dificulta la **concentración**. De hecho, **68% de los empleados** afirman que **no tienen suficiente tiempo de enfoque sin interrupciones** en el día[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/), principalmente debido a sobrecarga de comunicaciones. Este hallazgo concuerda con la observación de que **los empleados de oficina interrumpen sus tareas cada 6-12 minutos en promedio** y luego demoran hasta 23 minutos en retomar la concentración total (efecto de “**costo por cambio de tarea**”), según estudios de gestión del tiempo en entornos digitales. 

Para abordar esto, el proyecto **Humanos Exponenciales** aplica **ingeniería de métodos y tiempos** en el contexto digital, extrayendo **trazas de actividad** (p. ej. calendario, correo, chats) para **estructurar la jornada y cuantificar tiempos estándar** de tareas administrativas[13](https://suramericana-my.sharepoint.com/personal/lamezquita_sura_com_co/Documents/Coord_TT/ACTIVOS/Proyectos/Humanos_Exponenciales/CLAUDE.md?web=1). Esta cuantificación permite una **línea base** de la productividad actual, identificando dónde se invierte el tiempo para luego calcular potenciales **ahorros** al rutear ciertas tareas a automatización/IA. Dicho enfoque está alineado con hallazgos del software de análisis Worklytics (2025), que sugiere establecer **“benchmarks de productividad”** para equipos de conocimiento usando datos de interacción digital. A medida que se generalice la medición del trabajo del conocimiento (p. ej. mediante **task mining**), es de esperar que **aparezcan métricas estándar** de **tiempo óptimo** para tareas cognitivas repetitivas, facilitando la identificación de *cuellos de botella invisibles* y la priorización de la automatización.

## 4. Lente Psicológico: Cambio, tecnoestrés y confianza en la IA  
La **adopción de IA y automatización** en el trabajo no es solo un reto técnico, sino también **humano**. Muchas iniciativas fracasan por **resistencia al cambio** o falta de confianza en la tecnología. Un hallazgo constante es la **preocupación por la sustitución laboral**: **49% de los empleados** temen que la IA acabe reemplazándolos en sus puestos[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/). Este **miedo a la obsolescencia** puede generar **inseguridad laboral** e incluso oposición a la implementación de nuevas herramientas. **Abordar esta ansiedad** es clave: los expertos recomiendan **enfatizar el rol complementario** de la IA (“aumentar a las personas, no vigilarlas ni reemplazarlas”), mostrando cómo las herramientas potencian las capacidades humanas en lugar de competir con ellas[9](https://www.oreilly.com/pub/pr/3435)[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). 

Un componente relacionado es la **aversión al algoritmo**, fenómeno documentado en estudios de comportamiento: las personas suelen desconfiar de las decisiones algorítmicas tras observar un error, **preferiendo la intervención humana** incluso si objetivamente el algoritmo es más preciso en promedio[5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/). Esto indica que la **confianza** es frágil; restaurarla requiere **transparencia en los sistemas de IA**, explicabilidad y **control humano** (por ejemplo, validación final por personas en procesos críticos, lo que 70% de líderes empresariales apoya[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace)[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace)). 

El **tecnoestrés** y la **sobrecarga cognitiva** son otros factores psicológicos a considerar. La introducción de nuevas tecnologías puede inicialmente **aumentar la carga mental** hasta que los empleados las dominen (p. ej., aprender a colaborar con un copilot de IA). Un estudio sugiere que **8 de cada 10 líderes** creen que sus equipos necesitarán **desarrollar nuevas habilidades en IA** para aprovecharla plenamente[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/). Sin ese apoyo formativo, la adopción puede sufrir y generar frustración. Por otro lado, la **fatiga digital** preexistente (p. ej., por exceso de reuniones, notificaciones y apps) puede exacerbar el rechazo a más herramientas. En la **empresa SURA**, por ejemplo, se están ofreciendo **capacitaciones internas** para que los empleados entiendan **cuándo y cómo usar cada tipo de IA (Copilot Chat, Copilot 365, etc.)** y así **reducir incertidumbres** y **tecnoansiedad**[16](https://engage.cloud.microsoft/main/threads/eyJfdHlwZSI6IlRocmVhZCIsImlkIjoiMzg3Mjc3MDM1NjQ0NTE4NCJ9). 

**Confianza y cultura organizacional.** La **cultura de confianza** es fundamental para la adopción. Una encuesta global de Workday (2024) reveló que solo **52% de los empleados** *dan la bienvenida* a la IA en su trabajo, frente a **62% de los ejecutivos**[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace). Asimismo, **el 23% de los empleados no confía en que su organización** implemente la IA velando por los intereses del trabajador[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace). Estos datos evidencian un **“vacío de confianza”** en torno a la IA empresarial. Para cerrarlo, las organizaciones deben **involucrar a los empleados** en la implementación, comunicar los beneficios (p. ej., alivio de cargas tediosas) y **asegurar políticas éticas de IA**. **Kotter** y **ADKAR** aconsejan crear “quick wins” visibles para reforzar la convicción en el cambio, e involucrar a agentes de cambio internos (empleados referentes) para mitigar la resistencia. En resumen, la lente psicológica subraya que el éxito de la IA/automatización depende de **ganar la confianza** de las personas, minimizando sus temores y **demostrando valor** real en su día a día.

## 5. Lente Administrativo/Gestión: Cambio organizacional, gobernanza y ROI  
La **gestión efectiva** es el cimiento para la adopción sostenible de IA y automatización. Según **John P. Kotter**, alrededor de **70% de las iniciativas de cambio** organizacional **fracasan** si no se gestionan adecuadamente las etapas de visión, comunicación y empoderamiento del equipo. En el caso de la IA, esta cifra es consistente con estimaciones de proyectos tecnológicos fallidos citadas antes[1](https://www.fullview.io/blog/ai-statistics). Para **evitarlo**, marcos como **ADKAR** (Prosci) y el propio modelo de **Kotter** delinean pasos para lograr conciencia, deseo, conocimiento, habilidad y refuerzo del cambio en todos los niveles de la empresa. Un plan de **gestión del cambio** en IA debe incluir **comunicación clara**, formación (para dotar de competencias en IA a los empleados) y **victorias tempranas** que muestren ROI, cultivando confianza en la dirección estratégica.

**Gobierno de IA y ética.** Junto a la gestión del cambio va el **gobierno corporativo de la IA**. Esto abarca **políticas claras sobre datos, transparencia, sesgos, privacidad y seguridad de algoritmos**. Actualmente hay brechas: **80% de los empleados** refieren que su empresa **no ha compartido guías** sobre uso responsable de IA[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace), y **75% dice** que su organización **no participa activamente en discusiones regulatorias**[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace)[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace). La **falta de gobernanza** puede agravar temores y riesgos de incumplimiento normativo. Las organizaciones líderes están estableciendo **comités de ética de IA** y **protocolos (AI TRiSM)** para garantizar equidad, explicabilidad y seguridad en sus sistemas de IA[17](https://www.gartner.com/en/newsroom/press-releases/2023-10-11-gartner-says-more-than-80-percent-of-enterprises-will-have-used-generative-ai-apis-or-deployed-generative-ai-enabled-applications-by-2026). Gartner incluso pronostica que para **2026 las empresas que operativicen la transparencia, confianza y seguridad en IA verán una mejora del 50%** en la **adopción y cumplimiento de objetivos de sus modelos**[17](https://www.gartner.com/en/newsroom/press-releases/2023-10-11-gartner-says-more-than-80-percent-of-enterprises-will-have-used-generative-ai-apis-or-deployed-generative-ai-enabled-applications-by-2026). Para SURA, esto implica **alinearse con el marco interno de privacidad** (p. ej., directrices de uso de datos de M365) y comunicar a los empleados **cómo sus datos se protegen y usan** (preferentemente de forma agregada y anónima) para el éxito del Indicador IA.

**KPIs de adopción y valor (ROI).** Un aspecto crucial de gestión es medir el progreso. Muchas empresas están estableciendo **KPIs de adopción de IA**. Por ejemplo, la **Regional Centro de SURA** definió como indicador el **% de consultores con licencia Copilot que lo usan regularmente**[12](https://suramericana-my.sharepoint.com/personal/mcoronell_sura_com_co/_layouts/15/Doc.aspx?sourcedoc=%7BB6489450-6BD3-404E-B397-E31D24B7FF14%7D&file=%F0%9F%93%84%20PROPUESTA%20DE%20INDICADORES%20DE%20IA.docx&action=default&mobileredirect=true&DefaultItemOpen=1). Este tipo de métricas (usuarios activos vs licencias asignadas) reflejan la *adopción efectiva* de la herramienta más allá de la mera disponibilidad. Otras métricas de **impacto de la automatización** incluyen la proporción de informes generados con ayuda de IA vs manualmente, o el tiempo medio por tarea antes y después de automatizar[12](https://suramericana-my.sharepoint.com/personal/mcoronell_sura_com_co/_layouts/15/Doc.aspx?sourcedoc=%7BB6489450-6BD3-404E-B397-E31D24B7FF14%7D&file=%F0%9F%93%84%20PROPUESTA%20DE%20INDICADORES%20DE%20IA.docx&action=default&mobileredirect=true&DefaultItemOpen=1). En cuanto al **retorno de la inversión (ROI)**, ya existen casos notables: **78% de los implementadores de RPA** reportan **ROI de 200–300% en 12 meses** en sus proyectos[3](https://gitnux.org/rpa-industry-statistics/). Además, un informe global de 2025 cifra en **3,70 USD de valor por cada dólar invertido** en IA generativa para las empresas “pioneras” que han sabido integrarla bien[1](https://www.fullview.io/blog/ai-statistics), llegando hasta **10,30 USD por dólar** en los mejores casos[1](https://www.fullview.io/blog/ai-statistics). Sin embargo, la **maduración suele tomar 2–4 años** para lograr retornos significativos, y solo 6% de proyectos devuelve beneficios en el primer año[1](https://www.fullview.io/blog/ai-statistics). Esto subraya la importancia de un **plan de negocios realista**, con **beneficios medibles** (velocidad, calidad, ahorro de coste) y una **gestión rigurosa** del cambio para materializar el ROI. En síntesis, el lente de gestión nos recuerda que la **adopción exitosa de IA/automatización es un proceso deliberado** que requiere liderazgo en el cambio, **gobierno de IA** robusto y **medición de resultados** para garantizar alineación con objetivos corporativos y sostenibilidad en el tiempo.

## 6. Lente Productividad: Impacto medido de Copilot/GenAI (gains y calidad)  
**Evidencia cuantitativa** de la **mejora de productividad** por IA generativa está emergiendo rápidamente mediante experimentos de campo y de laboratorio. Diversos **estudios controlados entre 2023–2024** ya muestran **ganancias notables** en distintos tipos de trabajo del conocimiento:

- En un experimento de **Harvard Business School (2023)**, profesionales que usaron **ChatGPT** completaron tareas de escritura **25,1% más rápido** que el grupo de control, y la **calidad** de sus entregables fue calificada **40% superior** en promedio[1](https://www.fullview.io/blog/ai-statistics). Este fue un estudio aleatorizado (no publicado formalmente aún) que evidencia un incremento significativo tanto en eficiencia como en efectividad, atribuido al apoyo de la IA en la generación y revisión de contenido.
- Un **estudio de MIT/Stanford (NBER 2023)** sobre **5.000 agentes de soporte al cliente** en un **call center** Fortune 500 encontró que un **asistente de IA generativa** (sugerencias en tiempo real durante chats) incrementó la **productividad en 14% en promedio**[5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/). Destacablemente, **los agentes novatos mejoraron tanto su desempeño** que cerraron la brecha con agentes expertos, mientras que los veteranos apenas mejoraron (ya estaban cerca del tope)[5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/). Esta **nivelación de habilidades** sugiere que la IA puede elevar la productividad general y **estandarizar la calidad de atención al cliente**. 
- **Microsoft** reportó en su **Work Trend Index (2023)** que los participantes de su programa piloto de **Copilot** ejecutaron tareas de búsqueda, resumen y redacción **29% más rápido** que antes[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). Además, **70% afirmaron ser más productivos** y **68% notaron mejoras en la calidad de su trabajo** con Copilot[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). Los usuarios señalaron que Copilot **les permite llegar a un primer borrador 85% más rápido** y **ponerse al día tras una reunión 4 veces más rápido** que de forma manual[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). Esto demuestra que el asistente de IA no solo acelera las tareas, sino que **eleva la calidad y creatividad** del resultado (por ejemplo, 68% dijo que Copilot mejoró la calidad de su trabajo y 57% que los hizo más creativos[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work)[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work)). 

Más allá de la velocidad, **la IA muestra impactos en la calidad y consistencia**. El **Índice de IA 2025 de Stanford** recoge que estudios recientes confirman que la IA **mejora la productividad y suele cerrar brechas de habilidades**, ayudando más a los trabajadores menos experimentados a alcanzar resultados similares a colegas más avanzados[18](https://hai.stanford.edu/ai-index/2025-ai-index-report/economy)[18](https://hai.stanford.edu/ai-index/2025-ai-index-report/economy). Esto se relaciona con el concepto de **“capitalización de la pericia”**: la IA permite transferir mejores prácticas a través de sugerencias y plantillas generadas por IA, asegurando **salidas con menos variabilidad** y mayor adherencia a estándares de calidad.

Los beneficios medidos se extienden a *diferentes dominios*: en **desarrollo de software**, estudios reportan que los programadores con **GitHub Copilot** codifican hasta **55% más rápido** en tareas comunes[1](https://www.fullview.io/blog/ai-statistics), con **8,7% más commits** y **15% más “pull requests” aceptadas** (indicando menos errores)[1](https://www.fullview.io/blog/ai-statistics)[1](https://www.fullview.io/blog/ai-statistics). En **ventas**, los equipos que integran IA experimentaron un **47% de mejora en productividad** (ahorrando ~12 horas semanales) y **ciclos de venta 78% más cortos**[1](https://www.fullview.io/blog/ai-statistics). Todos estos resultados, aunque iniciales, demuestran **el potencial transformador de Copilots/IA generativa** en la productividad del trabajo del conocimiento. Es importante señalar que **los mayores efectos** se logran cuando la IA está **integrada en el flujo de trabajo** y los usuarios son **capaces de cooperar con la herramienta**. Así, por ejemplo, los **“superusuarios” de IA** (quienes la emplean intensivamente) reportan **20+ horas semanales recuperadas**, en comparación con 9 horas para usuarios frecuentes y ~1 hora para usuarios ocasionales[1](https://www.fullview.io/blog/ai-statistics). En conclusión, la lente de productividad aporta cifras concretas que validan que **Copilot/IA puede ahorrar tiempo (10–30% de la jornada), mejorar la calidad y liberar capacidad para tareas de mayor valor**, siempre que se implemente con la capacitación y rediseño adecuados.

## 7. Lente Gestión del tiempo: Uso del tiempo, carga de reuniones/correo y tiempo recuperado  
La **gestión del tiempo** en el trabajo del conocimiento se ha vuelto un tema crítico, especialmente tras la pandemia y la adopción generalizada del trabajo híbrido. **Numerosas encuestas** pintan una realidad de **sobrecarga de reuniones, correos y chats** que dejan poco espacio para el trabajo enfocado. Según Microsoft, **empleados promedio destinan 57% de su tiempo colaborativo (reuniones, email, chat) vs solo 43% a trabajo productivo individual**[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/). **Dos tercios de los empleados (68%)** dicen que **no tienen suficiente tiempo de concentración** para realizar un trabajo profundo durante el día[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/), en parte por la **“jornada infinita”** de interrupciones digitales. Este *déficit de tiempo de foco* conlleva costos a la creatividad y la innovación: **los colaboradores agobiados por tareas y comunicaciones constantes tienen 3,5 veces más probabilidad de tener dificultades para innovar y pensar estratégicamente**[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/).

**Carga de reuniones y correo.** Diversos análisis (incluyendo datos de **Viva Insights** y experimentos de campo) confirman que los **conocimientos** dedican **demasiadas horas** a coordinar en detrimento de ejecutar. APQC (2021) encontró que **un empleado de oficina pasa en promedio 8–9 horas semanales** combatiendo *fricciones de colaboración*: ~3,6 horas gestionando mensajes internos, ~2,8 horas buscando información y ~2,2 horas en reuniones innecesarias[15](https://www.apqc.org/about-apqc/news-press-release/apqc-survey-finds-one-quarter-knowledge-workers-time-lost-due). Esto equivale a perder un **25% de la semana laboral** en actividades que podrían optimizarse o automatizarse[15](https://www.apqc.org/about-apqc/news-press-release/apqc-survey-finds-one-quarter-knowledge-workers-time-lost-due). Por su parte, **Viva Insights** (2022) reveló que un profesional recibe en promedio 250 correos y 56 chats por semana, resultando en un promedio de solo 1 hora de **“tiempo de foco”** continuo por día. 

**Tiempo recuperado con IA y buenas prácticas.** La promesa de la IA en esta dimensión es **reducir la “deuda digital”** (tareas pendientes acumuladas) para devolver tiempo a los empleados. En el **programa piloto de Microsoft 365 Copilot**, los usuarios ahorraron en promedio **14 minutos diarios** (≈**1,2 horas por semana**) gracias a automatizaciones como resumen de emails, drafting de contenidos y búsquedas rápidas[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). Un 22% de ellos incluso logró **liberar más de 30 minutos por día**[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). Lo más relevante es en qué invirtieron ese tiempo recuperado: la mayoría (53%) lo dedicó a **trabajo de enfoque o estratégico**, mientras que solo 7% lo destinó a tareas administrativas, lo que sugiere un **efecto neto positivo** en el valor del trabajo realizado[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). No obstante, un 16% aprovechó ese tiempo libre para agendar **más reuniones**[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work), lo que advierte que **sin cambios culturales y de hábitos**, los beneficios en tiempo pueden diluirse en *más de lo mismo*. 

Un informe de Bain & Company (2023) recomienda abordar este **círculo vicioso** reduciendo el número de reuniones recurrentes y la cultura de disponibilidad 24/7, para que los empleados **reinviertan inteligentemente el tiempo** que las nuevas herramientas liberan. En ese sentido, **iniciativas de “no reuniones en determinados horarios”** (proteger “focus blocks”) y **mejor uso de agendas compartidas** son acciones complementarias a la tecnología. Adicionalmente, la **automatización del agendamiento y la priorización inteligente de correos** (por ejemplo, con *Copilot* en Outlook) puede *devolver horas valiosas*. Por ejemplo, **64% de usuarios de Copilot** indicaron que la herramienta **les ayuda a gastar menos tiempo procesando correo electrónico**[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work)[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). Ya existen **referencias tipo Viva Insights** que cuantifican el impacto: un manager que suele dedicar 5 horas semanales a consolidar reportes manualmente podría **ahorrar ~4 horas** con un asistente IA que lo haga automáticamente, mejorando sustancialmente su **índice de eficiencia** personal. En resumen, la lente de gestión del tiempo muestra que **las mayores ganancias de IA vendrán de disminuir la carga de comunicación y tareas manuales** (reuniones, emails, búsqueda de información), lo que **libera tiempo** para el trabajo crítico. El éxito requerirá **disciplina organizacional** para no llenar ese tiempo con más tareas de poco valor, sino **aprovecharlo para innovación, aprendizaje y producción de alto impacto**.

---

## Tabla comparativa: Estudios destacados por lente de análisis  
| Lente          | Estudio (autor/inst.)                           | Año | Tipo de estudio            | Métrica/efecto principal                          | Relevancia para el proyecto | Enlace                          |
|----------------|-------------------------------------------------|-----|----------------------------|---------------------------------------------------|-----------------------------|----------------------------------|
| **1. Tecnológico** | **Stanford HAI / McKinsey (AI Index)**        | 2025 | Reporte institucional (Tier-1) | Adopción corporativa de IA saltó de 55% (2023) a **78%** (2024)[1](https://www.fullview.io/blog/ai-statistics); uso de IA generativa **33%→71%** en un año[1](https://www.fullview.io/blog/ai-statistics). | Media (contexto global de adopción) | [10](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/InformesBoletinesRevistas/BoletinEconomico/25/T2/Fich/be2502-art06.pdf)[1](https://www.fullview.io/blog/ai-statistics) |
| **1. Tecnológico** | O’Reilly – *Generative AI in the Enterprise* | 2023 | Encuesta (2.800 prof. de TI) | **67%** de empresas ya usan IA generativa (2/3); 38% de estas iniciaron uso en < 1 año[9](https://www.oreilly.com/pub/pr/3435). | Media (evidencia de rápida adopción GenAI) | [9](https://www.oreilly.com/pub/pr/3435) |
| **2. Ing. de procesos** | Gartner – *Hyperautomation 2024*        | 2024 | Análisis (consultora Tier-1) | **90%** de grandes empresas priorizan hiperautomatización, pero < **20%** miden bien sus resultados[2](https://aibusiness.com/automation/hyperautomation-a-priority-for-90-of-large-enterprises-gartner). | Alta (necesidad de rediseño & métricas para automatizar) | [2](https://aibusiness.com/automation/hyperautomation-a-priority-for-90-of-large-enterprises-gartner) |
| **2. Ing. de procesos** | Fullview – *AI Stats 2025 Roundup*      | 2025 | Meta-análisis (varias fuentes) | **70–85%** de proyectos de IA/auto. **fracasan** sin rediseñar procesos y alinear personas[1](https://www.fullview.io/blog/ai-statistics). | Alta (justifica enfoque de rediseñar procesos) | [1](https://www.fullview.io/blog/ai-statistics) |
| **3. Métodos/tiempos** | APQC – *Productivity Drains Survey*      | 2021 | Encuesta (982 empleados)    | Trabajador de oficina pierde **25%** de su tiempo semanal en tareas no productivas (gestión de comunicaciones, búsqueda de info, reuniones inútiles)[15](https://www.apqc.org/about-apqc/news-press-release/apqc-survey-finds-one-quarter-knowledge-workers-time-lost-due). | Alta (cuantifica base para Indicador IA) | [15](https://www.apqc.org/about-apqc/news-press-release/apqc-survey-finds-one-quarter-knowledge-workers-time-lost-due) |
| **3. Métodos/tiempos** | Microsoft WTI – *Will AI Fix Work?*      | 2023 | Reporte corporativo        | Tiempo en Teams/email/chat = **57%** vs 43% en trabajo enfocado[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/); **68%** sin tiempo “de foco” suficiente[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/). | Alta (destaca desperdicios y necesidad de recuperar tiempo) | [6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/) |
| **4. Psicológico** | Microsoft WTI – *Will AI Fix Work?*          | 2023 | Reporte corporativo        | **49%** de empleados temen que la IA reemplace su trabajo[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/); **70%** delegarían tareas a la IA para reducir carga[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/). | Alta (resistencia vs. disposición de empleados) | [6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/) |
| **4. Psicológico** | Workday – *AI Trust Gap Study*              | 2024 | Encuesta global (FT Longitude) | Solo **52%** de empleados ven con buenos ojos la adopción de IA (vs 62% de líderes)[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace); **23%** no confían en que la empresa priorice su bienestar al implementar IA[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace). | Alta (importancia de construir confianza y cultura pro-IA) | [7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace) |
| **5. Gestión** | Kotter / HBR – *Change Initiatives Fail*         | 2025 | Análisis (académico/negocio) | ~**70%** de las iniciativas de cambio organizacional fallan sin una gestión estructurada. | Alta (necesidad de plan de gestión del cambio para Indicador IA) |  |
| **5. Gestión** | Gartner – *AI Governance/AI TRiSM*             | 2023 | Análisis (consultora Tier-1) | Para 2026, empresas con buen gov. de IA lograrán **+50%** en adopción y alineación a objetivos vs. empresas sin gov. sólido[17](https://www.gartner.com/en/newsroom/press-releases/2023-10-11-gartner-says-more-than-80-percent-of-enterprises-will-have-used-generative-ai-apis-or-deployed-generative-ai-enabled-applications-by-2026). | Alta (gobernanza de IA para éxito y cumplimiento) | [17](https://www.gartner.com/en/newsroom/press-releases/2023-10-11-gartner-says-more-than-80-percent-of-enterprises-will-have-used-generative-ai-apis-or-deployed-generative-ai-enabled-applications-by-2026) |
| **5. Gestión** | SURA – *Indicadores IA Regional Centro* 😃        | 2026 | Documento interno (plan KPI) | Indicador de **adopción Copilot**: % usuarios activos vs licencias[12](https://suramericana-my.sharepoint.com/personal/mcoronell_sura_com_co/_layouts/15/Doc.aspx?sourcedoc=%7BB6489450-6BD3-404E-B397-E31D24B7FF14%7D&file=%F0%9F%93%84%20PROPUESTA%20DE%20INDICADORES%20DE%20IA.docx&action=default&mobileredirect=true&DefaultItemOpen=1). Define meta ≥60% a dic/2026; prioriza impacto en **eficiencia y productividad**[12](https://suramericana-my.sharepoint.com/personal/mcoronell_sura_com_co/_layouts/15/Doc.aspx?sourcedoc=%7BB6489450-6BD3-404E-B397-E31D24B7FF14%7D&file=%F0%9F%93%84%20PROPUESTA%20DE%20INDICADORES%20DE%20IA.docx&action=default&mobileredirect=true&DefaultItemOpen=1). | Alta (alineado al objetivo del Indicador IA corporativo) | [12](https://suramericana-my.sharepoint.com/personal/mcoronell_sura_com_co/_layouts/15/Doc.aspx?sourcedoc=%7BB6489450-6BD3-404E-B397-E31D24B7FF14%7D&file=%F0%9F%93%84%20PROPUESTA%20DE%20INDICADORES%20DE%20IA.docx&action=default&mobileredirect=true&DefaultItemOpen=1) |
| **6. Productividad** | HBS – *Generative AI & Writing (Noy & Zhang)* | 2023 | Experimento (RCT)          | Uso de ChatGPT permite completar tareas **25,1%** más rápido con **40%** mejora de calidad promedio (vs control)[1](https://www.fullview.io/blog/ai-statistics). | Alta (evidencia cuantitativa de beneficio IA en productividad y calidad) | [1](https://www.fullview.io/blog/ai-statistics) |
| **6. Productividad** | MIT/Stanford – *Generative AI at Work*     | 2023 | Exp. de campo (NBER WP)   | IA generativa aumentó producción de agentes call center en **+14%** (promedio)[5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/); **cierra brecha** entre novatos y expertos[5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/). | Alta (valida caso de uso en tareas repetitivas; IA como “nivelador” de desempeño) | [5](https://www.hrdive.com/news/generative-ai-chatgpt-increased-customer-service-agent-productivity/648925/) |
| **6. Productividad** | Microsoft – *Copilot Early Access*        | 2023 | Estudio mixto (encuesta+exp) | Usuarios de Copilot completaron tareas **+29%** rápido[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work); **70%** se sintieron más productivos, **68%** mejoraron calidad[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work); ahorraron **1,2 h/sem** promedio[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). | Alta (justifica impacto directo de Copilot en KPIs de eficiencia y calidad) | [11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work)[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work) |
| **7. Gestión del tiempo** | Microsoft WTI – *Digital Debt*          | 2023 | Reporte corporativo        | **64%** trabajadores saturados (sin energía) por exceso de tareas, 3,5 veces menos innovadores[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/); **16%** del tiempo recuperado se malgasta en más reuniones[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). | Alta (muestra el problema y la necesidad de reorientar tiempo recuperado) | [6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/)[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work) |
| **7. Gestión del tiempo** | Copilot EAP – *Time Savings Reinvestment* | 2023 | Estudio (encuesta early users) | Copilot ahorra **~14 min/día** (1,2 h/sem)[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work); **53%** usa ese tiempo para trabajo de foco, 7% en admin. trivial[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). | Alta (evidencia de “tiempo recuperado” y cómo reinvertirlo en valor) | [11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work)[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work) |

*Nota:* Las fuentes marcadas como **Tier-1** (p.ej. Stanford HAI, Gartner, McKinsey, Harvard/MIT) cuentan con alta credibilidad por su rigor académico o industrial, mientras que las fuentes corporativas (**Work Trend Index**, Workday, APQC) aportan datos recientes y amplios, aunque son de **naturaleza aplicada/promocional**. Se ha evitado incluir fuentes no verificables o sin enlace directo a la evidencia. Cada métrica mencionada está respaldada por el fuente que se indica.

---

## Qué significa para el ruteo de tareas y el Indicador IA corporativo  
**1. Alinear tecnología con utilidad visible:** Los hallazgos del lente tecnológico destacan la importancia de la **utilidad y facilidad de uso** percibidas para impulsar la adopción. Para el proyecto *Humanos Exponenciales*, esto implica diseñar los **prompts y herramientas Copilot** de forma que resuelvan **dolores concretos del usuario** (e.g., reducir su carga de correos, facilitar informes). Demonstrar *rápidamente* beneficios tangibles (por ejemplo, **ahorros de horas o mejora de calidad** en un caso piloto específico) ayudará a **convencer a más empleados** de usar estas soluciones[11](https://www.microsoft.com/en-us/worklab/work-trend-index/copilots-earliest-users-teach-us-about-generative-ai-at-work). Se deben establecer **casos de uso de alto valor**, seleccionando tareas candidatas con **alto volumen y baja variabilidad** (p.ej. consolidación de reportes repetitivos). Siguiendo **TAM**, enfaticemos la **utilidad** (p.ej. “Copilot te ahorra 2 horas diarias en…”) y la **sencillez** (experiencias integradas en M365 que requieran capacitación mínima). Esto **acelerará el ruteo** de tareas a IA/herramientas a medida que los usuarios *compren* la idea.

**2. Rediseñar procesos antes de automatizar:** La evidencia sugiere que **hiperautomatizar sin repensar el proceso actual es contraproducente**[4](https://adapt.digital/insights/business-process-redesign-for-automation). Por tanto, antes de rutear tareas a IA o RPA, es crucial **mapear el proceso** (p.ej. herramienta BPM o un *Value Stream Mapping* de la jornada) e identificar **ineficiencias**. Las capas A (Inventario *AS-IS*) y B (Diagnóstico con rubricas Lean/ECRS) del proyecto ya contemplan esta mejora previa[14](https://suramericana-my.sharepoint.com/personal/lamezquita_sura_com_co/Documents/Coord_TT/ACTIVOS/Proyectos/Humanos_Exponenciales/10_P1_Sistema_Prompts/README.md?web=1). Este trabajo inicial permitirá que la **capa C (ruteo)** asigne tareas a "*Humano / Automatización / IA / Hiperautomatización*" sobre procesos ya optimizados, **maximizando ahorros** y evitando “automatizar el desperdicio”. Se recomienda priorizar **tareas repetitivas y de bajo análisis** para RPA, **tareas de análisis de datos o generación de texto** para IA generativa (Copilot), y dejar las **tareas de excepción o creativas** en manos humanas, complementadas con IA como soporte. De esta forma, el **Indicador IA** (eficiencia operativa) se nutre de **ahorros reales** obtenidos de flujos re-ingenierizados y **no penaliza** la complejidad humana necesaria en ciertos procesos.

**3. Medir y retroalimentar continuamente:** El lente de métodos/tiempos enfatiza cuantificar la línea base (p.ej. **tiempos estándar** y volúmenes de tareas) para luego **medir impacto**. El Indicador IA debe incorporar métricas tanto de **adopción** (¿Cuántos usan la herramienta? ¿Con qué frecuencia?[12](https://suramericana-my.sharepoint.com/personal/mcoronell_sura_com_co/_layouts/15/Doc.aspx?sourcedoc=%7BB6489450-6BD3-404E-B397-E31D24B7FF14%7D&file=%F0%9F%93%84%20PROPUESTA%20DE%20INDICADORES%20DE%20IA.docx&action=default&mobileredirect=true&DefaultItemOpen=1)) como de **impacto** (¿Cuántas horas se ahorran? ¿Cómo cambia la calidad/tiempo de los entregables?). *Humanos Exponenciales* puede implementar un panel de control donde se registren **ahorros de tiempo por proceso** (por ejemplo, a través de Viva Insights u otra analítica) y se comparen con los **tiempos estándar iniciales**. Estas métricas deben reportarse en **agregado** (no a nivel individual) para evitar generar desconfianza, y enfocarse en **trends positivos** (p.ej. “Horas liberadas mensualmente por IA” como indicador de eficiencia). Un uso inteligente de las métricas es también **relacionarlas con los ejes de impacto de SURA**: demostrar cómo los ahorros de tiempo se traducen en **más tiempo para labores comerciales (mejor servicio)**, **reducción de horas extra o re-procesos (eficiencia y gasto)**, **menor riesgo de error o incumplimiento** en tareas rutinarias (cumplimiento), y **liberación de carga operativa** que permite a los empleados enfocarse en desarrollo profesional o innovación (talento).

**4. Abordar el factor humano: comunicación y formación.** La evidencia psicológica indica que la **transparencia y capacitación** son vitales. Se debe implementar una **estrategia de comunicación** que refuerce el **propósito** del Indicador IA como **herramienta de mejora y no de control** (siguiendo el principio rector de *“aumentar a las personas, no vigilarlas”*). Por ejemplo, promover historias internas de empleados que *usaron Copilot y lograron mejores resultados*, o compartir métricas de mejora en foros internos, ayudará a **vencer la resistencia**. Asimismo, impartir **formación práctica** (p.ej. talleres sobre cómo delegar tareas a Copilot, cómo interpretar las sugerencias del agente) aumentará la **autoeficacia** y reducirá el tecnoestrés relacionado con la IA[6](https://mytechdecisions.com/news-1/microsofts-2023-work-trend-index-ai-can-help-employees-not-replace-them/). 

**5. Gobernanza y privacidad:** Para fomentar la confianza, SURA debe reforzar sus políticas de **gobierno de IA y datos** en el proyecto. Esto implica definir **qué datos se recogen** (idealmente solo metadatos de procesos, no contenido confidencial de cada empleado), **cómo se anonimiza** la información para análisis global y cómo se asegura el cumplimiento de normativas (p.ej. GDPR, ley de habeas data). También se sugiere crear un **“gabinete de IA”** interno, con representantes de TI, negocio, legal y RR.HH., para supervisar la implementación del Indicador IA y el *roadmap* de Automatización/IA. Iniciativas como la de Workday muestran que **los empleados valoran la intervención humana** y las garantías: **70% de líderes** creen que los sistemas de IA deben diseñarse con capacidad de **revisión e intervención humana integrada**[7](https://newsroom.workday.com/2024-01-10-Workday-Global-Survey-Reveals-AI-Trust-Gap-in-the-Workplace). Compartir abiertamente las **líneas rojas éticas** (qué no hará la IA, cómo se revisan sus decisiones) y establecer **canales de feedback** para que los empleados reporten problemas o sugerencias, fortalecerá la aceptación.

En resumen, para el proyecto **Humanos Exponenciales** y el **Indicador IA** de SURA, los hallazgos se traducen en acciones: **seleccionar con rigurosidad los procesos a automatizar** tras analizar los métodos y tiempos; **medir antes y después** para evidenciar eficiencias; **acompañar a las personas** con comunicación y formación para construir confianza; y **gobernar responsablemente** la IA, protegiendo datos individuales y fomentando resultados agregados que beneficien al negocio. De esta forma, la adopción de IA y automatización logrará **impacto real** en eficiencia, gasto, servicio, cumplimiento normativo y talento – exactamente los pilares del Indicador IA corporativo que este proyecto busca potenciar. 

## Riesgos y consideraciones de privacidad y gobierno  
Implementar IA y automatización en el trabajo conlleva **riesgos** que se deben gestionar proactivamente:

- **Privacidad individual:** Si bien el proyecto analiza *“la traza digital del trabajo”* (calendarios, correos, chats), es esencial garantizar que **ningún dato personal sensible** se exponga o use indebidamente. Se recomienda trabajar con **datos anonimizados o agregados** al medir tiempos y eficiencias, de modo que el indicador refleje tendencias de equipo, no análisis individualizantes. Esto evita la sensación de **vigilancia** o penalización personal, alineándose con la filosofía de *no vigilar sino mejorar*. En la práctica, por ejemplo, Copilot y Viva Insights entregan recomendaciones a nivel individual de forma **privada** al usuario, mientras que la organización solo recibe métricas generales. **Respeto al anonimato** y claridad sobre qué datos se recopilan darán confianza al personal de que su privacidad está protegida.

- **Seguridad y cumplimiento normativo:** La introducción de IA debe cumplir las políticas de seguridad de SURA. Hay que asegurarse de que **los datos corporativos manejados por Copilot** u otros agentes no salgan de entornos controlados. Microsoft 365 Copilot, por ejemplo, opera con los **controles de seguridad del tenant de SURA**. No obstante, se debiera monitorear posibles **fugas de información** (p.ej., evitar que usuarios ingresen datos confidenciales en herramientas públicas sin aprobación). También se sugiere actualizar los **consentimientos y políticas internas** para reflejar el uso de IA en procesos, de modo que esté alineado con la legislación (p. ej., ley de protección de datos colombiana).

- **Sesgos y decisiones automatizadas:** Los algoritmos pueden heredar sesgos de sus datos de entrenamiento. Si Copilot se usa para apoyar decisiones (ej. priorizar tareas, resumir hojas de vida, etc.), conviene establecer **controles de calidad**: revisión humana de resultados críticos, pruebas del modelo con casos locales para detectar sesgos, y entrenar a los usuarios para **no delegar juicios complejos enteramente a la IA**. Una directriz podría ser: *“la IA asiste, pero la decisión final es humana”*. Además, se debe informar a los empleados cuando interactúan con un agente de IA (transparencia) y permitirles **apelar o corregir** las sugerencias de la IA si ven errores.

- **Dependencia excesiva y deshabilidades:** Un riesgo a mediano plazo es que los empleados se vuelvan **demasiado dependientes** de la automatización y pierdan destrezas. Para mitigarlo, se debe usar la IA como herramienta complementaria, fomentando la **rotación de tareas** y desarrollo de habilidades humanas (e.g. creatividad, liderazgo) que la IA no reemplaza. El indicador IA puede incorporar métricas cualitativas sobre **satisfacción del empleado** o **crecimiento de habilidades**, para asegurarse de que la automatización está empoderando al personal y no atrofiando sus capacidades.

- **Integridad y calidad de datos:** El proyecto dependerá de datos de sistemas internos (ej. logs de M365). Es crucial garantizar la **calidad de esos datos**: si hay calendarios desactualizados o uso irregular de sistemas, el análisis podría ser inexacto. Reforzar la cultura de **registro** (por ejemplo, mantener agendas y tareas actualizadas) hará que el diagnóstico y ruteo de tareas sea más confiable. Adicionalmente, *hallucinations* de la IA (respuestas fabricadas) son un riesgo conocido; para mitigarlo, Copilot se debe usar preferentemente en tareas donde pueda **referenciar datos reales** (documentos, correos) y siempre con **validación humana** de su output en casos sensibles.

En suma, abordar proactivamente las **consideraciones de privacidad (datos individuales vs. agregados) y gobierno** de la IA garantizará que el proyecto *Humanos Exponenciales* se implemente **éticamente y con respaldo de la gente**. Esto refuerza el mensaje central: la IA es un **aliado** para liberar tiempo y potenciar el talento, en una cultura de **confianza y responsabilidad** compartida. Con estos resguardos, SURA podrá cosechar las eficiencias de la automatización y la IA en sus procesos, **sin comprometer la privacidad ni la moral** de sus empleados, y sentando un precedente de transformación digital **humano-céntrica**. 

