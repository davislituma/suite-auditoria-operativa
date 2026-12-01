# Checklist de control del efectivo

Formulario digital para evaluar el manejo del efectivo en un punto de venta: 38 puntos en 4 secciones (caja registradora, depósito general, caja chica y fondo de sueltos), con firmas en pantalla y un acta con gráficos.

> Demo con datos 100 % ficticios. Cambia el **Perfil** arriba a la derecha para ver la vista de cada rol.

## Flujo

```mermaid
flowchart LR
    A[Auditor crea el checklist] --> B[Responde Sí / No por punto]
    B -->|No| C[Hallazgo obligatorio]
    B --> D[Firmas: auditor y administrador]
    C --> D
    D --> E{Validación}
    E -->|faltan datos| B
    E --> F[Cerrar: solo lectura]
    F --> G[Acta con resumen, gráficos y hallazgos]
    H[Coordinadora o líder] --> I[Edita la plantilla]
    I --> J[Nueva versión con motivo]
```

## Reglas

- **Cumplimiento = puntos que cumplen ÷ puntos revisados**, por sección y total.
- Los puntos **críticos** incumplidos se listan aparte en el acta.
- Cada checklist guarda una copia de la plantilla con la que se creó. Así, editar la plantilla no altera los checklists anteriores.
- Solo el auditor llena el checklist; la coordinadora y el líder editan la plantilla.

## Datos

| Objeto | Campos |
|---|---|
| Plantilla | código, nombre, versión, fecha de emisión, secciones → puntos (texto, crítico, activo), historial de cambios |
| Checklist | cabecera (PDV, marca, fecha, auditor, administrador), respuestas por punto, hallazgos, observaciones, firmas en PNG, estado |

**Ver datos para integración** muestra el JSON que recibiría el sistema de asignación de auditorías.

## Tecnología

HTML, CSS y JavaScript puros. Gráficos SVG generados a mano y exportables a PNG, firmas en `<canvas>` con Pointer Events, tema claro y oscuro.
