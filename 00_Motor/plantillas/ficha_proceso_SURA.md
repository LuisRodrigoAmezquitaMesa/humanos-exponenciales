# Plantilla — Ficha de proceso SURA (salida del Prompt A)

> Reconstruida 1:1 desde `60_Indicador_IA/Prompts_para_la_revision_de_los_elementos_de_los_procesos.md`.
> Es el formato que exige el gobierno de procesos SURA (Bizagi/Workiva). El **Prompt A** debe llenar
> todos los campos; si falta un dato, declararlo como **[SUPUESTO]** o **[FALTA]**, nunca inventarlo.
> Insumo directo del **Entregable 1 (8%)** del Indicador IA.

## Encabezado del proceso

| Campo | Valor | Estado |
|---|---|---|
| País | Colombia | |
| Compañía | Suramericana / Seguros SURA | |
| Macroproceso / Proceso del Sistema de Valor | | [FALTA] |
| Nombre del proceso | | |
| Líder del proceso (nombre y cargo) | | |
| Versión | | |

**Objetivo (SMART):** _Qué (verbo infinitivo) + Para qué + Atributos (cualidades) + Marco de referencia (norma/lineamiento)._
> …

**Alcance:** _Dónde inicia y termina; a qué negocio/área/compañía aplica; qué incluye y qué NO incluye._
> …

**Resultado relevante:** _Principal salida que cumple el propósito y genera valor al cliente (calidad/eficiencia/cumplimiento/satisfacción)._
> …

## Entradas y salidas (con ANS)

| Entrada | Proveedor | Atributos de calidad | Tiempo de entrega | Estructura (estructurada / no estructurada) |
|---|---|---|---|---|
| | | | | |

| Salida | Cliente / interesado | Atributos de calidad | Tiempo esperado |
|---|---|---|---|
| | | | |

> Nota SURA: el nombre de entradas/salidas que conectan procesos debe coincidir con el proceso de origen.

## Recursos

- **Recursos tecnológicos (aplicativos):** …
- **Recursos humanos (roles):** …

## Inventario de actividades (AS-IS)

Cada actividad con propiedades básicas + extendidas (formato Bizagi). RACI mapeado a Bizagi:
**Ejecutante = R**, **Responsable (final/aprobador) = A**, **Consultado = C**, **Informado = I**.

| ID | Actividad (verbo infinitivo) | Descripción | Ejecutante (R) | Aprobador (A) | Consultado (C) | Informado (I) | Aplicativo | Frecuencia | Entregable | Entrada→Salida |
|---|---|---|---|---|---|---|---|---|---|---|
| T-01 | | | | | | | | | | |

> Marcar en verde (anotar `[SOX]`) las actividades con impacto en información financiera, si aplica.

## Diagrama BPMN AS-IS

```mermaid
flowchart TD
    A[Inicio] --> B[Actividad 1]
    B --> C{Decisión}
    C -->|Sí| D[Actividad 2]
    C -->|No| E[Actividad 3]
    D --> F[Fin]
    E --> F
```

## SIPOC (resumen de alto nivel)

| Suppliers (Proveedores) | Inputs (Entradas) | Process (Proceso) | Outputs (Salidas) | Customers (Clientes) |
|---|---|---|---|---|
| | | | | |

## Indicadores actuales del proceso (si existen)

| Nombre | Fórmula | Unidad | Frecuencia | Meta | Fuente | ¿Vigente? |
|---|---|---|---|---|---|---|
| | | | | | | |

> Los indicadores rediseñados/nuevos van en `bateria_indicadores_SURA.md` (salida del Prompt C).

## Campos pendientes / supuestos
- [FALTA] …
- [SUPUESTO] …
