# Automatización del Cierre de Inventario Cíclico

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![Excel](https://img.shields.io/badge/Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white)

Prototipo que automatiza las 5 fases del cierre de un inventario cíclico: desde el conteo hasta el cálculo de cobros y la validación de promociones.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

El cierre de cada inventario cíclico requería cruzar manualmente sobrantes y faltantes, aplicar reglas de cobro y validar promociones. Cada cierre tomaba horas y los criterios se aplicaban de forma distinta según quién lo hacía.

## La solución

- Procesa el cierre en **5 fases** encadenadas, con un archivo de salida por fase para trazabilidad.
- Aplica **reglas de cobro** configurables (umbrales de $10 y $3).
- **Cruce de sobrantes y faltantes:** detecta productos que se compensan entre sí, incluso cuando el código es distinto, usando **similitud por nombre comercial**.
- **Validación de promociones:** verifica si una diferencia se explica por una promoción vigente.
- Probado con datos reales de puntos de venta (julio 2026); este repositorio usa datos ficticios.

## Flujo

```mermaid
flowchart TD
    F1[1. Carga y limpieza del conteo] --> F2[2. Cálculo de diferencias]
    F2 --> F3[3. Cruce sobrantes/faltantes<br/>similitud por nombre comercial]
    F3 --> F4[4. Validación de promociones]
    F4 --> F5[5. Reglas de cobro y acta]
```

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
