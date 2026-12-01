# Cronograma de inventarios

Tablero de seguimiento del conteo cíclico: cada punto de venta (PDV) tiene un cronograma mensual con días de conteo asignados. La app mide en vivo cuánto lleva cada PDV, quién va atrasado, quién registra fuera de plazo y quién reincide, y prioriza a qué PDV visitar.

> Demo con 96 PDV ficticios. Mueve el **día simulado del mes** para ver el avance; después del día límite el mes se cierra y cambia la ventana de alertas.

## Problema que resuelve

El seguimiento se hacía con un script local y un Excel con Power Pivot que una sola persona actualizaba. Los PDV marcaban días como hechos después del cierre y eso no se detectaba, había cronogramas duplicados en el ERP y no había forma de ver la reincidencia.

## Flujo

```mermaid
flowchart LR
    A[Cronogramas y líneas<br/>diarias del ERP] --> B[Elegir cronograma vigente<br/>si hay duplicados]
    B --> C[Métricas por PDV<br/>realizados, esperados, atraso]
    C --> D[Semáforo del mes]
    C --> E[Resumen, regiones,<br/>coordinadores, hitos]
    F[Historia de meses cerrados] --> G[Alertas: últimos 3 meses]
    D --> G
    G --> H[Rojo: visitar<br/>Ámbar: seguimiento<br/>Verde: notificar]
    H --> I[Notificación al coordinador<br/>con registro]
    C --> J[Correos a PDV:<br/>avance, aviso de cíclico, cierre]
```

## Cálculos principales

| Indicador | Fórmula |
|---|---|
| Días esperados | Días transcurridos desde el inicio (hoy no cuenta), con tope en el total; si la ventana cerró, el total |
| Atraso | `esperados − realizados` (mínimo 0; 0 si ya completó) |
| Adelanto | `realizados − esperados` |
| Fuera de plazo | Días marcados después del día límite. **No cuentan** para el cumplimiento |
| Cumplimiento | `realizados dentro del plazo / días totales` |
| Al corte | Cumplimiento con lo hecho hasta el último día de seguimiento |
| Medición | Aceptable ≥ 80 % · Moderado 36–79 % · Inestable 11–35 % · Crítico ≤ 10 % |

**Semáforo:** fuera de plazo → completado → al día (atraso 0) → atraso leve (hasta la tolerancia) → retrasado.

## Alertas (reincidencia)

- Si el mes sigue abierto, se evalúan los **3 meses cerrados anteriores** y el mes actual solo es referencia. Si ya pasó el día límite, el mes actual entra a la evaluación.
- **Rojo** si: atraso en 3 de 3 meses, o atraso promedio ≥ umbral rojo, o abandono en 2 meses.
- **Ámbar** si: atraso en 2 meses, o atraso promedio ≥ umbral ámbar, o días saltados, o abandono en 1 mes.
- **Verde** si: atraso en 1 mes, o adelanto alto (posible registro masivo sin conteo).
- Umbrales **fijos** o **automáticos** (ámbar = promedio, rojo = promedio + 1 desviación).
- Promedios mayores a 25 días se marcan como dato a revisar y no entran al cálculo.
- Zonas en rojo o ámbar según cuántos PDV tienen alerta.

## Pestañas

Resumen ejecutivo (KPI, comparativos mes, año y trimestre, tendencia de 13 meses, estados, medición, adelantados y atraso crítico) · Por región y ciudad · Coordinadores · Hitos (rachas de meses ≥ umbral, en riesgo o interrumpidas) · Detalle por PDV con línea de tiempo · Duplicados · Alertas · Configuración.

## Configuración

Tolerancia, día límite, umbral de racha; modo de envío de correos (apagado, prueba con una muestra o activo), días de avance, día del cíclico y del cierre, hora, correos de prueba y copia; todos los parámetros de alertas; calendario de envíos del mes y vista previa de cada correo.

## En producción

La versión real consulta el ERP por API, guarda la configuración en PostgreSQL y envía los correos con tareas programadas (Celery). Esta demo genera los datos y hace todos los cálculos en el navegador.

## Tecnología

HTML, CSS y JavaScript sin frameworks, gráficos SVG propios con tooltips, exportación CSV y `localStorage`.
