# Noticias del mundo IA: datos

Esta rama guarda solo los datos del diario **Noticias del mundo IA**. No comparte historia con `main`.
La página (`noticias-ia/`, en el sitio DojoLabs) los lee desde aquí, así que una edición nueva aparece sin volver a publicar el sitio.

- `ediciones/AAAA-MM-DD.json`: una edición por día. No se borran.
- `indice.json`: lista de ediciones, la más nueva primero. Lo escribe `validar.py`.
- `validar.py`: revisa la edición y actualiza el índice. `python3 validar.py AAAA-MM-DD`

## Formato de una edición
```json
{"fecha": "2026-12-30", "actualizado": "2026-12-30T07:20:00-03:00", "noticias": [
  {"lugar": "principal", "seccion": "seguridad", "titulo": "Sin punto final",
   "resumen": "Con palabras propias, 40 a 480 letras.", "cuando": "29 de diciembre",
   "fuentes": [{"nombre": "Medio", "url": "https://..."}]}
]}
```
- `lugar`: `principal` (la primera, solo una), `portada` (4 a 8) o se omite.
- `seccion`: empresas, chips, seguridad, gobiernos, modelos, ciencia, robots, sociedad o latam.
- `cuando`: opcional, si el hecho no es del día.
- Entre 15 y 50 noticias, sin repetir las de los últimos 14 días.
