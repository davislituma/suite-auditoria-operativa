# Arqueo de valores

Registra en un solo flujo el arqueo de caja chica, fondo suelto, fondo NODO, depósito general, cajas registradoras y facturas manuales de un punto de venta. Calcula el cuadre en vivo, genera alertas de control y produce las actas listas para firmar.

> Demo con datos 100 % ficticios. En **Cargar ejemplo…** hay tres casos (E1, E2 y E3).

## Problema que resuelve

El arqueo se hacía en un libro de Excel con una hoja por formato. Las fechas con `HOY()` cambiaban al abrir el archivo, las hojas se copiaban de otro PDV y las fórmulas del resumen no eran iguales entre hojas.

## Flujo

```mermaid
flowchart LR
    A[Datos del arqueo<br/>PDV, rubros, fondos] --> B[Conteo por denominación<br/>por rubro]
    B --> C{Cuadre en vivo<br/>efectivo + documentos − base}
    C -->|≠ 0| D[Alertas de control]
    C --> E[Resumen general]
    D --> E
    E --> F[Finalizar: valores bloqueados]
    F --> G[Actas por rubro<br/>solo si hay diferencia]
    F --> H[JSON para integración]
```

## Regla de cuadre

`saldo = efectivo contado + documentos − base`

| Rubro | Base | Documentos |
|---|---|---|
| Caja chica | Fondo asignado | Comprobantes de gasto netos de retención |
| Fondo suelto / NODO | Fondo asignado | Distribuido en cajas de apertura |
| Depósito general | Consolidado + sobrantes − faltantes | Transferencias y depósitos |
| Caja registradora | Venta de la sesión + fondo de apertura | Tarjetas, transferencias, billetera digital, notas de crédito, avances |

## Alertas automáticas (ejemplos)

- Faltante o sobrante por rubro, con el custodio responsable.
- **Cruce de fondos:** un sobrante que compensa exactamente el faltante de otro rubro.
- Depósito sobre el máximo permitido.
- Gastos de caja chica sobre el límite sin autorización, o de meses anteriores.
- Comprobantes no registrados o duplicados en el sistema.
- Blocks de facturas vencidos o por vencer, o con secuencial distinto al del sistema.
- Reincidencia del custodio según el reporte de cierres de caja.

## Datos de salida

`payload()` arma el JSON que la plataforma recibiría al cerrar el arqueo: datos del PDV, conteos, saldos por rubro, novedades, valores a descontar por persona, actas a imprimir, horas por rubro y bitácora.

## Tecnología

HTML, CSS y JavaScript puros. Parser propio de montos (`1.000,50` o `1,000.50`), expresiones en el conteo (`29*20+15`), impresión A4 con CSS `@media print` y guardado en `localStorage`.
