# Guía de publicación del portafolio en GitHub

Este kit contiene todo lo necesario para armar el portafolio de **Davbell** en GitHub.

## Contenido

| Carpeta / archivo | Para qué sirve |
|---|---|
| `perfil/README.md` | README de perfil (se muestra en tu página principal de GitHub) |
| `repos/suite-auditoria-operativa/` | Repositorio completo y listo para subir: 7 apps con datos ficticios, landing page y documentación de flujo y datos |
| `repos/<nombre>/README.md` | README listo para cada uno de los otros 12 repositorios |
| `herramientas/generar_datos_ficticios.py` | Crea datos de inventario falsos para las demos y capturas |
| `herramientas/.gitignore` | Evita subir por error archivos Excel, CSV o `.env` reales |
| `CHECKLIST_ANONIMIZACION.md` | Revisión obligatoria antes de cada publicación |

## Paso a paso

1. **Crear la cuenta** en github.com con un usuario profesional (ej. `nombre-apellido`).
2. **README de perfil:** crea un repositorio con el **mismo nombre que tu usuario**, márcalo como público y sube `perfil/README.md` como `README.md`.
3. **Repositorios de proyectos:** para cada carpeta de `repos/`, crea un repositorio con ese nombre y sube su `README.md`.
4. **Código:** copia solo el código, nunca los datos. Reemplaza rutas, correos, IP, usuarios y contraseñas por variables de entorno (`.env.example`).
5. **Datos de ejemplo:** ejecuta `python herramientas/generar_datos_ficticios.py` y usa ese archivo en las demos.
6. **Capturas:** toma capturas de los dashboards usando solo los datos ficticios y guárdalas en `docs/capturas/`.
7. **Reemplaza los marcadores** `davislituma`, `[Nombre]`, `[LinkedIn]`, `[Workana]`.
8. **Fija (pin)** en tu perfil los 6 mejores repositorios. Sugerencia:
   1. suite-auditoria-operativa (con GitHub Pages activado: es la demo en vivo)
   2. alertas-cronograma-inventarios
   3. pipeline-forense-ajustes-inventario
   4. cierre-inventario-ciclico
   5. django-backend-multiarea
   6. gestor-adjuntos-pdf-auditoria
9. Agrega el enlace del perfil de GitHub en tu CV, LinkedIn y Workana.

## Sobre la cuenta de GitHub

No uses la organización de la empresa para el portafolio. Crea una cuenta personal y sube ahí solo las versiones de demostración. Los repositorios originales de la plataforma son de la empresa: descríbelos como caso de estudio (`PLATAFORMA-AUDITORIA.md`), sin copiar su código.

## Importante: permiso de la empresa

Estos desarrollos se hicieron en el trabajo. Antes de publicar **código fuente**, confirma con tu jefatura que puedes hacerlo
(muchas empresas consideran el código interno como propiedad suya). Si no hay autorización, publica solo el README,
diagramas y capturas con datos ficticios: igual demuestran tu capacidad.
