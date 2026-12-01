# Sistema de Alertas de Cronograma de Inventarios

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![Excel](https://img.shields.io/badge/Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=white)

Controla si cada punto de venta cumple su cronograma de inventarios y envía alertas automáticas por correo a los responsables.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

El seguimiento del cronograma de inventarios de cientos de puntos de venta se hacía de forma manual en Excel: revisar quién cumplió, quién está atrasado y avisar uno por uno. Era lento, propenso a omisiones y sin historial.

## La solución

- Lee el cronograma y los registros de ejecución desde Excel y calcula el cumplimiento por PDV.
- **Modo piloto:** envía las alertas solo a un destinatario de prueba antes de activarlas para todos.
- **Reanudación:** si el proceso se corta, continúa desde el último envío exitoso sin duplicar correos.
- **Modo `aviso_ciclico`:** recordatorios para inventarios cíclicos próximos a vencer.
- **Reintentos:** los envíos fallidos se registran y se reintentan automáticamente.
- **Hoja SNAPSHOTS:** guarda una foto del cumplimiento en cada corrida para ver la evolución.

### Dashboard de cumplimiento (Power BI)

- Modelo estrella con tablas de hechos de ejecución y dimensiones de PDV, fecha y tipo de inventario.
- 6 consultas de Power Query para limpieza y carga.
- Librería DAX completa (cumplimiento %, atrasos, tendencia).
- 6 páginas en 1920×1080 con tema JSON personalizado.
- Decisión de diseño: `CUMPLIMIENTO_PCT` se guarda en escala 0–100 y se formatea con `0.00"%"`.


## Flujo

```mermaid
flowchart LR
    A[Cronograma.xlsx] --> C[Cálculo de cumplimiento]
    B[Ejecuciones.xlsx] --> C
    C --> D{¿Atrasado?}
    D -- Sí --> E[Correo de alerta]
    D -- No --> F[Sin acción]
    E --> G[(Log de envíos + reintentos)]
    C --> H[(SNAPSHOTS)]
    H --> I[Dashboard Power BI]
```

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)

## Demo interactiva

La versión actual de esta herramienta, ya integrada a la plataforma, tiene una demo con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/cronograma-inventarios/).
