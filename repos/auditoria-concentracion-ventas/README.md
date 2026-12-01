# Auditoría Forense de Ventas por Usuario y Cliente

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=white)

Técnicas para detectar concentración anómala de ventas, autofacturación y patrones sospechosos entre usuarios del punto de venta y clientes.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

Los riesgos de fraude interno (autofacturación, facturación a familiares, un usuario que concentra las compras de un cliente) quedan ocultos en millones de transacciones.

## La solución

- Ranking de concentración usuario–cliente. Ejemplo de alerta: un usuario que registra casi todas las compras de un mismo cliente (riesgo de segregación de funciones).
- Detección de autofacturación y de patrones de probable facturación a familiares.
- Cruce de diferencias en formas de pago y en uso de promociones.
- Top de clientes y ranking de riesgo de usuarios por marca en Power BI.
- Informes limitados a hallazgos respaldados por datos.

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
