# CLAUDE.md del sitio av-gomez.github.io

Sitio personal de Amanda Gomez Flores (Economía PUCP, IPA Perú). Es HTML y CSS propios, sin template. Se publica desde `docs/`.

## Dónde va cada cosa (estructura desde dic. 2026)
- Todo el contenido está en `sitio.py`, en inglés. Después de editar: `python sitio.py`. No edites a mano los `index.html` de `docs/`.
- Páginas: portada corta (`/`), `/research/`, `/experience/`, `/data/`, `/contact/` y el CV en `docs/files/CV_Amanda_Gomez_Flores.pdf`.
- Estilo: `docs/estilos.css`, sobrio y académico. El enlace al CSS lleva `?v=` con un hash para evitar caché.
- Foto: `docs/images/foto-academica.jpg`.
- Data & code muestra como máximo 5 proyectos. El resto queda en GitHub.

## Cómo escribir una tarjeta de proyecto
1. Título que diga qué se hizo.
2. Pregunta en una línea.
3. Una cifra verificable, grande.
4. Imagen que se entienda sin leer el texto.
5. Links: código, demo, PDF.

## Reglas
- Español, literal y directo. Sin metáforas. Sin guiones largos.
- No inventar datos, cifras ni links.
- Nunca publicar: teléfono, código de alumna, DNI, números de constancia, resultados o bases de IPA, microdatos no redistribuibles (LIS), datos de otras personas, claves o .env. Tampoco las imágenes de la rifa de 180DC, que muestran datos de pago.
- Videos solo embebidos desde YouTube. Ningún archivo de más de 50 MB.
- Antes de cada push: buscar claves y datos personales.
- Después de cada push: esperar el check verde en Actions y revisar el sitio a 390 px de ancho.
