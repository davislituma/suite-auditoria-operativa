# Backend Multi-Área con Django + DRF

![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white) ![DRF](https://img.shields.io/badge/DRF-A30000?style=flat-square&logo=django&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white) ![Celery](https://img.shields.io/badge/Celery-37814A?style=flat-square&logo=celery&logoColor=white)

Plantilla de backend modular para una plataforma interna donde varias áreas de la empresa comparten autenticación, menú y permisos, pero cada una tiene sus propios datos.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

Cada área necesitaba sus propias herramientas internas, pero crear un sistema separado por área duplicaba autenticación, permisos y mantenimiento.

## La solución

- **Monolito modular** (no microservicios): una app Django por área en `areas/<area>/<app>/`.
- **Multi-tenancy por área:** la configuración de plataforma (áreas, menú, perfiles, permisos) vive en un schema común; los datos de negocio de cada área, en su propio schema de PostgreSQL.
- **Identidad desde el ERP:** el usuario se autentica contra Odoo; la plataforma no guarda contraseñas.
- **JWT en cookies** HttpOnly con rotación de refresh token y lista negra, más protección CSRF por cookie.
- Decoradores de permisos por módulo y por acción.
- Redis para caché y Celery para tareas en segundo plano.

## Flujo

```mermaid
flowchart TB
    U[Usuario] -->|login| AUTH[auth/ · valida contra ERP]
    AUTH --> JWT[JWT en cookies]
    JWT --> API[DRF API]
    API --> CFG[(schema configuración<br/>áreas · menú · permisos)]
    API --> A1[(schema área A)]
    API --> A2[(schema área B)]
    API --> Q[Celery + Redis]
```

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
