# Indicadores de faltantes y sobrantes de caja

Tablero para controlar las diferencias de caja de una red de puntos de venta y de sus cajeros: metas, semáforos, reincidencia, patrones sospechosos y recuperación del faltante.

> Demo con datos 100 % ficticios: 79 PDV, unos 400 usuarios y 47 meses (ene-2023 a nov-2026).

## Flujo

```mermaid
flowchart LR
    A[Excel de faltantes y sobrantes<br/>usuario, estación, sucursal, tipo, monto, descuento, fecha] --> B[Normalización<br/>código de PDV, tipo de caja]
    B --> C[Agregado usuario × PDV × mes]
    C --> D[(IndexedDB del navegador)]
    D --> E[Resumen y tendencias]
    D --> F[Alertas priorizadas]
    D --> G[Fichas por PDV y por usuario]
    D --> H[Recuperación del faltante]
```

Los meses que trae un archivo nuevo **reemplazan** esos mismos meses en la base. Así se puede volver a cargar un mes parcial sin duplicar datos.

## Modelo de datos compacto

| Tabla | Fila | Uso |
|---|---|---|
| `um` | [usuario, pdv, mes, faltante, n° faltantes, sobrante, n° sobrantes, descontado, no descontado] | Todos los indicadores |
| `cj` | [pdv, mes, tipo de caja, faltante] | Faltante por tipo de caja |
| `ev` | [usuario, pdv, fecha, monto, caja, descontado] | Faltantes individuales altos |

Los usuarios, PDV y meses se guardan como índices. Por eso varios años de histórico caben en un solo HTML y se calculan con `TypedArray` en milisegundos.

## Indicadores y alertas

| Indicador | Regla |
|---|---|
| Faltante promedio por PDV y por usuario | Contra la meta; por encima de meta × 1,5 es crítico |
| % fuera de meta | Muestra qué tan extendido está el problema |
| Reincidencia | 3 o más meses fuera de meta en los últimos 6 |
| Direccionalidad | 70 % o más de los registros son faltantes (con 30 registros o más): patrón no aleatorio |
| Proyección | En un mes parcial: acumulado × días del mes ÷ días transcurridos |
| Recuperación | Descontado ÷ faltante total, con meta de 95 % |

Todas las metas y umbrales se pueden editar en **Carga y configuración**.

## Tecnología

JavaScript puro, gráficos SVG propios (líneas, barras y sparklines con tooltip), SheetJS para importar y exportar Excel, e IndexedDB para guardar la base en el navegador.
