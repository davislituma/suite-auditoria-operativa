# Migración Masiva de Unidad de Medida en Odoo v17

![Odoo v17](https://img.shields.io/badge/Odoo%20v17-714B67?style=flat-square&logo=odoo&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Excel](https://img.shields.io/badge/Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white)

Metodología y plantillas de importación para reconvertir stock registrado en unidades a cajas + fracciones en Odoo v17, sin perder trazabilidad.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

Productos que se venden por fracción tenían el stock registrado en la unidad equivocada. Corregirlo producto por producto y PDV por PDV era inviable y riesgoso.

## La solución

- Creación de productos nuevos con UdM Fracción y compra por caja; el producto anterior se marca para no salir en el punto de venta.
- Lotes asociados a los productos nuevos.
- **Piloto en un solo punto de venta** antes de escalar.
- Transferencias masivas por importación hacia una bodega central, ajuste y conversión allí, y retorno de la misma cantidad ya convertida a cada PDV.
- **Reglas de exclusión** permanentes: solo se procesan los productos marcados para cambio.
- Plan de **reversión controlada** para productos que debían volver a su código anterior.

## Flujo

```mermaid
flowchart LR
    L[Lista de productos a cambiar] --> N[Crear productos nuevos + lotes]
    N --> P[Piloto 1 PDV]
    P --> T[Transferencias masivas a bodega central]
    T --> A[Ajuste y conversión]
    A --> R[Retorno convertido a cada PDV]
```

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
