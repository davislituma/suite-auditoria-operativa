# Suite de Auditoría Operativa · Demo

Siete aplicaciones web que digitalizan la auditoría operativa de una cadena retail de farmacias. Son prototipos funcionales que validé con el equipo de auditoría antes de llevarlos a una plataforma Django + Angular ([caso de estudio](PLATAFORMA-AUDITORIA.md)).

> Todos los datos son **ficticios**: los puntos de venta, las personas, los montos y los resultados son inventados. No contiene información de ninguna empresa real.

[![Jugar Misión Auditoría](https://img.shields.io/badge/%E2%96%B6%20JUGAR-Misi%C3%B3n%20Auditor%C3%ADa-3DF5A6?style=for-the-badge&labelColor=0B1020)](https://davislituma.github.io/suite-auditoria-operativa/)

**Demo en vivo:** https://davislituma.github.io/suite-auditoria-operativa/ — la portada incluye *Conteo relámpago*, un minijuego de inventario, y un mapa de niveles que suma XP por cada app que abres.

| App | Qué resuelve | Documentación |
|---|---|---|
| [Agenda de auditorías](agenda-auditorias/) | Planificación semanal, equipos, flujo de estados, asistencia, expediente y tablero | [README](agenda-auditorias/README.md) |
| [Arqueo de valores](arqueo-valores/) | Conteo por denominación, cuadre en vivo, alertas de control y actas | [README](arqueo-valores/README.md) |
| [Checklist de efectivo](checklist-efectivo/) | Formulario versionado con firmas y acta con gráficos | [README](checklist-efectivo/README.md) |
| [Cierres cíclicos](cierres-ciclicos/) | Propuesta exacta del ajuste de inventario y reparto del cobro | [README](cierres-ciclicos/README.md) |
| [Cronograma de inventarios](cronograma-inventarios/) | Avance del conteo cíclico, semáforo, rachas, duplicados y alertas de reincidencia | [README](cronograma-inventarios/README.md) |
| [Actas de descargo](actas-descargo/) | Plazos en días hábiles, bloqueo y desbloqueo, agrupación y acta para firmar | [README](actas-descargo/README.md) |
| [Faltantes y sobrantes de caja](faltantes-sobrantes-caja/) | Indicadores, reincidencia, direccionalidad y recuperación | [README](faltantes-sobrantes-caja/README.md) |

## Cómo se conectan

```mermaid
flowchart LR
    A[Agenda<br/>planifica la visita] --> B[Checklist + arqueo<br/>en el punto de venta]
    B --> C[Hallazgos y expediente]
    A --> D[Cierre cíclico<br/>del inventario]
    C2[Cronograma de inventarios<br/>alertas de reincidencia] --> D
    C2 -->|PDV en rojo| F
    D --> AC[Ajustes] --> AD[Actas de descargo]
    E[Indicadores de caja] -->|PDV con riesgo| F[Sugeridos de la agenda]
    F --> A
```

## Cómo probar

No hay nada que instalar: abre `index.html` o publica la carpeta en GitHub Pages (Settings → Pages → rama `main`, carpeta raíz). Cada app guarda los cambios solo en tu navegador.

## Tecnología

HTML, CSS y JavaScript puros (sin frameworks), gráficos SVG propios, SheetJS para Excel, `localStorage` e IndexedDB para guardar datos, Pointer Events para firmas y la API de geolocalización.

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
