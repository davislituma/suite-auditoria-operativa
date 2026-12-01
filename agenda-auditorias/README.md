# Agenda de auditorías

Planifica y da seguimiento a las visitas de auditoría a los puntos de venta (PDV): quién va, cuándo, con qué equipo y en qué estado está cada auditoría, hasta su cierre.

> Demo con datos 100 % ficticios. Abre `index.html` en el navegador; los cambios se guardan en `localStorage`.

## Problema que resuelve

El cronograma semanal vivía en hojas de cálculo y los resultados llegaban por formularios separados. Así no se podía saber a tiempo qué visitas estaban atrasadas, si el auditor estuvo realmente en el PDV, si el expediente estaba completo ni si un hallazgo se repetía entre visitas.

## Roles

| Rol | Qué hace |
|---|---|
| Coordinador de Operaciones | Arma la semana, asigna equipos y líder, valida y cierra informes |
| Auditor (líder o integrante) | Inicia la auditoría, registra asistencia, llena checklist y resultados, entrega el informe |
| Líder de Auditoría | Ve el tablero y la validación en modo lectura |

## Flujo de estados

```mermaid
stateDiagram-v2
    [*] --> Programada
    Programada --> EnCurso: líder inicia (valida fecha y ubicación)
    Programada --> Reprogramada: coordinador
    Programada --> NoEjecutada: motivo obligatorio
    Programada --> Anulada: coordinador + comentario
    EnCurso --> Ejecutada: último día de campo
    Ejecutada --> AjusteRegistrado: referencia del ajuste en el ERP
    Ejecutada --> InformeEntregado
    AjusteRegistrado --> InformeEntregado: expediente completo
    InformeEntregado --> Validada: coordinador (no puede ser del equipo)
    InformeEntregado --> Ejecutada: devuelto con comentario
    Validada --> Cerrada: sin hallazgos abiertos
```

Las transiciones se validan en `validarTransicion()`: rol permitido, segregación de funciones (quien participó no valida), fechas, evidencias y expediente obligatorio.

## Datos

| Entidad | Campos principales | Origen en producción |
|---|---|---|
| Auditoría (`aud`) | id, pdv, tipo, líder, sublíder, modalidad, origen, estado, historial, hallazgos, evidencias | Base de datos de la plataforma |
| Jornada (`jor`) | auditoría, fecha, auditor, fase (conteo, liquidación, visita), llegada, salida, geolocalización | Registro del auditor en el PDV |
| Resultados | faltante, sobrante, ítems, costo, cobros, confiabilidad | Formulario de resultados |
| Checklist | 38 ítems en 4 rubros (Sí/No) y observaciones | Formulario del checklist |
| Catálogo de PDV | región, ciudad, marca, tipo, administrador | ERP |

## Reglas de planificación

- Máximo 6 jornadas por auditor y día.
- No se asignan jornadas en sitio en zonas distintas el mismo día.
- La auditoría parcial siempre es en sitio.
- Aviso por feriados y por el mismo PDV con la misma actividad en la semana.
- La asistencia se valida con un radio de 150 m desde el PDV.

## Indicadores del tablero

Cumplimiento de la semana, asistencia registrada, auditorías sin líder o atrasadas, reprogramación, informes por validar, expedientes incompletos, promedio del checklist, llegadas fuera del PDV, cierres con resultado, confiabilidad de costo y hallazgos abiertos. Cada indicador explica qué mide, cómo leerlo y qué riesgo controla.

## Tecnología

HTML, CSS y JavaScript puros en un solo archivo, sin dependencias. Íconos en SVG en línea, arrastrar y soltar nativo, firma en `<canvas>` y API de geolocalización del navegador.
