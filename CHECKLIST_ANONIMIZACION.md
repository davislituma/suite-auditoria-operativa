# Checklist de anonimización (revisar antes de cada `git push`)

- [ ] No hay nombres de clientes, colaboradores, proveedores ni usuarios del sistema.
- [ ] No hay códigos reales de sucursales, bodegas ni rutas.
- [ ] No hay cifras internas (ventas, montos de ajustes, inventarios) salvo las ya publicadas en el CV.
- [ ] No hay direcciones IP, puertos, servidores ni URLs internas.
- [ ] No hay contraseñas, tokens ni archivos `.env` (solo `.env.example`).
- [ ] No hay archivos Excel, CSV o PDF con datos reales (revisar también el historial de git).
- [ ] Las capturas usan solo datos ficticios.
- [ ] No aparecen logos ni la marca de la empresa.
- [ ] El README incluye la nota de confidencialidad.

Si subiste algo por error, no basta con borrarlo en un nuevo commit: queda en el historial. Elimina el repositorio y vuelve a crearlo limpio.
