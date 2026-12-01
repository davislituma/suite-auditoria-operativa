# Pipeline Forense de Ajustes de Inventario

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![Excel](https://img.shields.io/badge/Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white) ![HTML-SVG](https://img.shields.io/badge/HTML--SVG-E34F26?style=flat-square&logo=html5&logoColor=white)

Detecta ajustes de inventario sospechosos combinando varias fuentes, 6 reglas de detección y un puntaje de riesgo de 0 a 100.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

Los ajustes de inventario son un punto clásico de pérdida o manipulación. Revisarlos uno por uno es imposible cuando hay miles al mes.

## La solución

- Integra varias fuentes (ajustes, ventas, inventarios, catálogo).
- Aplica **6 reglas de detección** independientes (ej.: montos atípicos, repetición del mismo producto, ajustes fuera de horario, concentración por usuario).
- Combina las reglas en un **puntaje de riesgo 0–100** por ajuste.
- Salidas: Excel con el detalle priorizado y dashboard HTML de resumen.

> Las reglas mostradas son ejemplos ilustrativos; ajústalas a tu proceso.


## Flujo

```mermaid
flowchart LR
    S1[Ajustes] --> M[Integración]
    S2[Ventas] --> M
    S3[Inventario] --> M
    M --> R[6 reglas]
    R --> SC[Score 0-100]
    SC --> XL[Excel priorizado]
    SC --> HT[Dashboard HTML]
```

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
