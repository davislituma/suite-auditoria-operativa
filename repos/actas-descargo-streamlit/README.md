# Sistema de Actas de Descargo Administrativo

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

Aplicación web para registrar, generar y controlar actas de descargo administrativo con usuarios, permisos y bitácora.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

Las actas se redactaban a mano en Word, sin control de versiones ni registro de quién las generó o modificó.

## La solución

- 6 módulos (registro, generación, consulta, administración, bitácora, configuración).
- Autenticación con contraseñas cifradas (**bcrypt**) y panel de administración de usuarios.
- Generación del acta en **Word** a partir de plantilla.
- Conversión a **PDF** con dos métodos alternativos.
- **Bitácora de auditoría** de cada acción.
- *En desarrollo:* firma digital.

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)

## Demo interactiva

La versión actual de esta herramienta, ya integrada a la plataforma, tiene una demo con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/actas-descargo/).
