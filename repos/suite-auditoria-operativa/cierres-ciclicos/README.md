# Cierres de inventario cíclico

Analiza los ajustes de inventario exportados del ERP (Odoo) y propone el cierre mensual de cada punto de venta: qué ingresar o egresar, qué pasa a bonificación del proveedor y cuánto se cobra a cada persona. Además revisa el cierre que hizo el auditor.

> Demo con datos 100 % ficticios. Pulsa **Cargar datos de ejemplo** y elige un PDV de la lista. Los mismos datos están en Excel en `datos-ejemplo/`.

## Entradas (exportaciones del ERP)

| Archivo | Columnas clave | Para qué sirve |
|---|---|---|
| Ajustes de inventario | referencia, fecha, ubicación, motivo, creado por, puesto, estado, producto, Ajuste (U), Ajuste (F), costo | Base del cierre |
| Productos | código, principio activo, marca, UdM de compra (caja N), costo, PVP, psicotrópico | Conversión cajas ↔ fracciones, cruces, PVP |
| Promociones | tabla (PRA o PRB), producto, vigencia, estado | Excluir productos con promoción vigente |
| Personal | nombre, puesto, sucursal | Administrador, auditores y coordinadores |
| Facturación del POS | orden, fecha, punto de venta, cajero | Días trabajados para repartir el cobro |

## Flujo

```mermaid
flowchart TD
    A[Subir Excel del ERP] --> B[Detección automática del tipo de archivo<br/>y validación de columnas]
    B --> C[Diagnóstico de todos los PDV del mes<br/>Encerado, con ajustes posteriores, pendiente]
    C --> D[Cierre de un PDV]
    D --> E[Inventario total detectado<br/>varios auditores en días seguidos]
    D --> F[Cruces por principio activo, nombre o marca]
    D --> G[Sobrantes no justificados → Bonificación]
    D --> H[Selección exacta de productos<br/>mochila 0/1 en centavos]
    H --> I[Qué ajustar en el ERP, paso a paso]
    H --> J[Reparto del cobro por días trabajados<br/>o en partes iguales]
    D --> K[Revisión del cierre del auditor]
    I & J & K --> L[Excel del cierre, acta y correo]
```

## Algoritmos destacados

- **Selección exacta (`seleccionar`)**: mochila 0/1 sobre centavos con descomposición binaria de cantidades. Busca la combinación de productos faltantes que suma exactamente el valor a cobrar, con la tolerancia definida y el menor número de líneas.
- **Unión de grupos (`unir/raiz`)**: agrupa productos por principio activo, nombre comercial o marca para detectar cruces entre faltantes y sobrantes.
- **Reparto equitativo (`repartoIgual`)**: asigna las piezas de mayor a menor valor y después hace intercambios entre la persona que más paga y la que menos, hasta que la diferencia queda bajo $0,10.
- **Decisiones que se aprenden**: lo que marca el auditor ("no es cruce", "sobrante justificado") se guarda y se aplica en los cierres siguientes.

## Salidas

Excel por PDV (qué ajustar, resumen, reparto, guía del ERP, alertas, revisión del auditor), un análisis general de todos los PDV o un ZIP con un archivo por PDV, además del acta y el correo listos para copiar.

## Tecnología

JavaScript puro con SheetJS (lectura y escritura de Excel) y JSZip. Todo se procesa en el navegador; los datos no salen del equipo.
