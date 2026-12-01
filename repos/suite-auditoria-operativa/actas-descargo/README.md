# Actas de descargo administrativo

Genera las actas de descargo de los ajustes de inventario (productos vencidos, averiados o retirados) con un plazo de entrega controlado: cada ajuste debe tener su acta antes de la hora límite del siguiente día hábil. Si el plazo vence, el ajuste se bloquea y solo un supervisor puede liberarlo.

> Demo con datos 100 % ficticios. El botón **+1 día** adelanta el reloj para ver cómo se bloquean los ajustes. **Restablecer demo** vuelve al estado inicial.

## Problema que resuelve

Antes el auditor descargaba los ajustes del ERP a Excel, los subía a una app local y armaba el acta a mano. No había control de plazos: las actas se hacían días o semanas después del ajuste, y nadie sabía cuántas faltaban.

## Flujo

```mermaid
flowchart LR
    A[Ajustes del ERP<br/>solo motivos habilitados] --> B{¿Dentro del plazo?<br/>17:00 del siguiente día hábil}
    B -->|Sí| C[Pendientes:<br/>el auditor selecciona]
    B -->|No| D[Bloqueados]
    D --> E[Solicitud de desbloqueo<br/>con motivo]
    E -->|Aprueba| C
    E -->|Rechaza| D
    C --> F[Agrupar: por PDV o<br/>PDV + referencia + motivo]
    F --> G[Acta con resumen de ajustes<br/>y detalle de productos]
    G --> H[Firma electrónica opcional<br/>o firma manual]
    C -->|Error de registro| R[Reverso con motivo]
```

## Reglas

| Regla | Cómo funciona |
|---|---|
| Plazo | Hora límite (configurable) del siguiente día hábil. No cuentan sábados, domingos ni los feriados cargados en Configuración |
| Estados | `pendiente` → `generado`; o `pendiente` → `bloqueado` → solicitud `pendiente / aprobada / rechazada`. Si la rechazan, se puede pedir otra vez |
| Agrupación | Una acta por PDV con todas sus referencias, o una por cada combinación PDV + referencia + motivo |
| Número de acta | `PDV-MES-AÑO`; si ya existe se agrega `-2`, `-3`… |
| Fecha del acta | La del ajuste más reciente del grupo |
| Responsable | **Administrador**: queda guardado para el PDV. **Encargado**: vale solo para la próxima acta. Sin responsable no se puede generar |
| Documento | Disponible 1 día; después solo queda el registro |

## Datos del acta

- **Resumen de ajustes:** fecha, centro de costo, número de ajuste, motivo y valor total.
- **Detalle de productos:** centro de costo, código, descripción, unidad, cantidad, fracción y costo.
- Firmas del auditor y del responsable del PDV.

## Configuración

- Motivos que generan acta (lista con búsqueda; los cambios quedan en borrador hasta guardar).
- Hora límite y feriados, con un ejemplo del plazo calculado.
- Destinatarios de la alerta de desbloqueo (varios correos separados por `;`, validados).
- Recordatorio diario de pendientes: hora y plantilla con `{Auditor}` y `{Ajustes}`, con vista previa.

## Supervisión

Indicadores de pendientes, bloqueados y % bloqueado; bandeja de solicitudes para aprobar o rechazar; y pendientes por auditor con el monto en riesgo.

## En producción

La versión real lee los ajustes en vivo desde la API del ERP, genera el acta en Word y PDF en el servidor, firma el PDF con el certificado del auditor (no se guarda) y envía los correos con tareas programadas. Esta demo reproduce la lógica en el navegador.

## Tecnología

HTML, CSS y JavaScript sin frameworks, `localStorage` para el estado, vista de impresión para exportar el acta a PDF.
