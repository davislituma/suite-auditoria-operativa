# Gestor de Adjuntos PDF de Auditoría

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![CustomTkinter](https://img.shields.io/badge/CustomTkinter-1F6AA5?style=flat-square) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)

Aplicación de escritorio que extrae los PDF de auditoría recibidos por correo, los clasifica, identifica el punto de venta y controla su estado.

> **Nota de confidencialidad.** Este proyecto nació en un entorno corporativo real. El código y los datos publicados aquí son una versión **anonimizada** con **datos ficticios**: no contiene información de clientes, colaboradores, sucursales ni cifras internas.

## El problema

Los puntos de venta envían actas y documentos firmados por correo. Descargarlos, renombrarlos, saber de qué PDV son y si están firmados se hacía a mano, archivo por archivo.

## La solución

- Extrae los adjuntos PDF desde Outlook.
- **Clasificación por palabras clave** según el tipo de documento.
- **Aprendizaje:** las correcciones del usuario se guardan en SQLite y mejoran la clasificación siguiente.
- **Coincidencia difusa** para reconocer el PDV aunque el nombre venga mal escrito.
- **Detección de firma** en el documento.
- **Semáforo de 4 estados** para ver de un vistazo qué falta.
- Interfaz gráfica con CustomTkinter; 13 módulos.

## Flujo

```mermaid
flowchart LR
    O[Outlook] --> X[Extracción de PDF]
    X --> K[Clasificador por palabras clave]
    K --> P[Coincidencia difusa de PDV]
    P --> S[Detección de firma]
    S --> T[Semáforo de estado]
    K <--> DB[(SQLite: aprendizaje)]
```

## Sobre este repositorio

Este repositorio documenta el proyecto: el problema, la solución, el flujo y la tecnología. El código original se desarrolló dentro de una empresa y no se publica. Puedes ver demos funcionales con datos ficticios en la [Suite de Auditoría Operativa](https://davislituma.github.io/suite-auditoria-operativa/).

## Autor

**Davis Lituma Alvarado** · Analista de Operaciones y Cumplimiento · [LinkedIn](https://www.linkedin.com/in/davislituma/) · [GitHub](https://github.com/davislituma)
