# Módulo de Auditoría en una plataforma corporativa (Django + Angular)

> Caso de estudio. El código pertenece a la empresa y **no se publica**. Este documento describe mi trabajo en el módulo de Auditoría Interna de una plataforma web multi-área, sin datos ni nombres reales.

## Contexto

La empresa tenía una plataforma interna con varias áreas (monolito modular en Django y Angular). Yo desarrollé el **módulo de Auditoría** de punta a punta: backend, frontend, integración con el ERP (Odoo) y correos automáticos. El resto de la plataforma (usuarios, permisos y otras áreas) lo desarrolló otro equipo.

## De prototipo a plataforma

Cada funcionalidad nació como prototipo (Python, Streamlit, Excel o HTML) para validar las reglas con los auditores. Después la porté a la plataforma:

| Prototipo | Pasó a ser | Qué cambió |
|---|---|---|
| App en Streamlit de actas de descargo (el auditor subía un Excel) | App **Actas de descargo** | Los ajustes se leen en vivo desde la API REST del ERP; el auditor solo selecciona referencias. Genera Word y PDF (LibreOffice en el servidor) |
| Script `alertas_cronograma.py` + Excel con Power Pivot | Apps **Dashboard de cronograma** y **Alertas de cronograma** | El cronograma se lee del ERP y no de una PC local. Los correos de avance, aviso cíclico y cierre se programan con Celery |
| Reglas de alertas en pandas | `reglas.py` sin pandas | Pruebas que comprueban que con los mismos datos se obtienen los mismos números que el panel de referencia |
| Control manual de plazos | **Supervisión de actas** y **Solicitudes de desbloqueo** | Plazo en días hábiles con feriados configurables, y flujo de aprobación con trazabilidad |
| Lista en Excel de auditores por PDV | **Asignación auditor ↔ PDV** | Importación y exportación en Excel, y la vista "Mis PDV" |
| Parámetros en `config.ini` | **Configuración del área** | Pantalla de configuración, con la contraseña del correo cifrada con Fernet |

## Arquitectura

```mermaid
flowchart LR
    subgraph Frontend [Angular 21 · módulos con lazy loading]
        H[Inicio de Auditoría] --- AD[Actas de descargo]
        AD --- SU[Supervisión]
        SU --- SO[Solicitudes]
        SO --- DB[Dashboard de cronograma]
        DB --- AL[Alertas]
        AL --- AS[Asignación de PDV]
        AS --- CF[Configuración]
    end
    Frontend -->|JWT en cookies HttpOnly| API[Django 6 + DRF<br/>7 apps · 48 endpoints]
    API --> PG[(PostgreSQL<br/>schema propio del área)]
    API --> ERP[API REST del ERP<br/>ajustes, cronogramas, sucursales]
    API --> CEL[Celery + Redis<br/>5 tareas programadas]
    CEL --> SMTP[Correo SMTP]
    API --> DOC[python-docx + LibreOffice<br/>actas Word/PDF]
```

## Lo que construí

**Backend: 7 apps, unas 10.000 líneas de Python y 16 modelos**
- **Actas de descargo:** listado de ajustes del ERP filtrados por motivos permitidos, generación de actas agrupadas en Word y PDF, responsables por PDV e historial con descarga. [Demo](actas-descargo/)
- **Supervisión de actas:** ajustes sin acta y fuera de plazo, vínculo de ajustes con su reverso y generación en nombre de otro auditor con permisos.
- **Solicitudes de desbloqueo:** única vía para generar un acta vencida o volver a generar una. Registra quién solicitó, el motivo, quién resolvió y si se usó.
- **Dashboard de cronograma:** cumplimiento por PDV leído del ERP, atraso, semáforo, rachas, histórico, selección entre cronogramas duplicados y correos automáticos a los PDV. [Demo](cronograma-inventarios/)
- **Alertas de cronograma:** niveles rojo, ámbar y verde con los últimos 3 meses cerrados, comparativos mes, trimestre y año, y notificaciones a coordinadores con registro. [Demo](cronograma-inventarios/)
- **Asignación de PDV:** auditor ↔ PDV con importación y exportación en Excel.
- **Configuración:** SMTP con contraseña cifrada, feriados, recordatorios y modo de envío (apagado, prueba o activo).

**Frontend: 7 módulos, 15 componentes y unas 12.500 líneas de Angular y TypeScript**, con gráficos en Chart.js y validaciones reutilizables.

**Calidad y operación**
- 21 pruebas automáticas en las reglas de alertas.
- Zona horaria de Ecuador fijada de forma explícita en el cálculo de plazos, sin depender del ajuste global de la plataforma.
- Limpieza automática de archivos generados y reintentos en los envíos de correo.
- Permisos por módulo y acción con los decoradores de la plataforma.

## Aprendizajes

- Validar las reglas primero en un prototipo rápido y portarlas después con pruebas que comparan los resultados.
- Leer en vivo del ERP en lugar de depender de archivos exportados a mano.
- Dejar trazabilidad en cada decisión: quién, cuándo y por qué.
