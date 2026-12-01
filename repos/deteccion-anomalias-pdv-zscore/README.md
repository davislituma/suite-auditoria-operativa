# Detección de Anomalías en Puntos de Venta (z-score)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![Excel](https://img.shields.io/badge/Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white) ![HTML-SVG](https://img.shields.io/badge/HTML--SVG-E34F26?style=flat-square&logo=html5&logoColor=white)

Análisis de un clúster de 21 puntos de venta durante seis meses, cruzando caja e inventario para detectar posibles ventas no registradas.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

Comparar sucursales entre sí con totales simples oculta los casos atípicos. Se necesitaba un método estadístico simple y explicable.

## La solución

- Integra 5 fuentes Excel (ventas, caja, inventario, ajustes y catálogo).
- Detecta anomalías con **z-score** por indicador y sucursal.
- **Alertas cruzadas caja–inventario:** faltantes de inventario sin su contraparte en caja.
- Entregables: dashboard HTML, informe Word de hallazgos y libro Excel con detalle por sucursal.

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
