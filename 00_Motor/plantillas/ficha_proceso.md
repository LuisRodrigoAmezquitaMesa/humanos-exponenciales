# Plantilla — Ficha de proceso (salida del Prompt A)

> Formato **estándar** de documentación de procesos, aplicable a cualquier organización (y compatible
> con suites de gestión por procesos como Bizagi, Aris o similares, si tu empresa usa alguna).
> El **Prompt A** debe llenar todos los campos; si falta un dato, declararlo como **[SUPUESTO]**
> o **[FALTA]**, nunca inventarlo.

## Encabezado del proceso

| Campo | Valor | Estado |
|---|---|---|
| Organización / empresa | | |
| Área / equipo | | |
| Macroproceso (proceso mayor al que pertenece) | | [FALTA] |
| Nombre del proceso | | |
| Líder del proceso (nombre y cargo) | | |
| Versión y fecha | | |

**Objetivo (SMART — específico, medible, alcanzable, relevante y con plazo):** _Qué (verbo en infinitivo) + Para qué + Atributos (cualidades) + Marco de referencia (norma o lineamiento, si aplica)._
> …

**Alcance:** _Dónde inicia y termina; a qué área/negocio aplica; qué incluye y qué NO incluye._
> …

**Resultado relevante:** _La principal salida que cumple el propósito y genera valor al cliente del proceso (interno o externo): calidad, eficiencia, cumplimiento o satisfacción._
> …

## Entradas y salidas (con acuerdos de nivel de servicio)

| Entrada | Proveedor (quién la entrega) | Atributos de calidad | Tiempo de entrega | Estructura (estructurada / no estructurada) |
|---|---|---|---|---|
| | | | | |

| Salida | Cliente / interesado | Atributos de calidad | Tiempo esperado |
|---|---|---|---|
| | | | |

> Consejo: si una entrada viene de otro proceso, usa el mismo nombre que ese proceso le da a su salida —
> así los procesos "conectan" entre sí.

## Recursos

- **Recursos tecnológicos (aplicativos):** …
- **Recursos humanos (roles):** …

## Inventario de actividades (AS-IS, el estado actual)

Cada actividad con sus propiedades. Responsabilidades en **RACI**:
**R = Responsable de ejecutar · A = Aprobador (responde por el resultado final) · C = Consultado · I = Informado.**

| ID | Actividad (verbo en infinitivo) | Descripción | Ejecutante (R) | Aprobador (A) | Consultado (C) | Informado (I) | Aplicativo | Frecuencia | Entregable | Entrada→Salida |
|---|---|---|---|---|---|---|---|---|---|---|
| T-01 | | | | | | | | | | |

> Si tu organización está regulada, marca las actividades con impacto en información financiera o
> regulatoria (p. ej. `[REG]`), para que el diagnóstico las trate con cuidado.

## Diagrama de flujo AS-IS

En notación BPMN (notación estándar de modelado de procesos) o un diagrama de flujo simple. En Markdown
puede dibujarse con Mermaid:

```mermaid
flowchart TD
    A[Inicio] --> B[Actividad 1]
    B --> C{Decisión}
    C -->|Sí| D[Actividad 2]
    C -->|No| E[Actividad 3]
    D --> F[Fin]
    E --> F
```

## SIPOC (resumen de alto nivel: Proveedores–Entradas–Proceso–Salidas–Clientes)

| Suppliers (Proveedores) | Inputs (Entradas) | Process (Proceso) | Outputs (Salidas) | Customers (Clientes) |
|---|---|---|---|---|
| | | | | |

## Indicadores actuales del proceso (si existen)

| Nombre | Fórmula | Unidad | Frecuencia | Meta | Fuente | ¿Vigente? |
|---|---|---|---|---|---|---|
| | | | | | | |

> Los indicadores rediseñados/nuevos van en `bateria_indicadores.md` (salida del Prompt C).

## Campos pendientes / supuestos
- [FALTA] …
- [SUPUESTO] …
