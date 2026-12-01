# Analítica de Programa de Lealtad en Power BI

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)

Modelo estrella para analizar acumulación y canje de puntos de un programa de lealtad, cruzado con la facturación.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

Los datos del programa de lealtad y de facturación estaban en tablas sin relación clara y con archivos CSV dañados.

## La solución

- Reparación de un CSV con defecto estructural mediante **expresiones regulares**.
- Carga en PostgreSQL y modelo estrella con dimensión de cliente conformada.
- Métricas de puntos acumulados, crédito generado y canjeado.
- **Hallazgo:** el crédito generado se registraba, pero su consumo no aparecía en las tablas analizadas (pasivo potencial); se identificó el reporte de origen que permite medirlo.

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
