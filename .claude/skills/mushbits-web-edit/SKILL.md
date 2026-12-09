---
name: mushbits-web-edit
description: Edita, corrige bugs o añade funcionalidad a los archivos HTML de la web de Mushbits (index.html, las páginas legales). Actívala siempre que el usuario pida cambiar algo de "la web", "la tienda", "el checkout", "el carrito", "el buscador de tiendas", pegue o adjunte una versión actualizada de estos archivos para revisar, o reporte que algo en el sitio "se ve mal", "no funciona" o "está roto" — incluso si no menciona el nombre exacto del archivo. También cúbrela para dudas sobre cómo está construida la web (arquitectura, backend, integraciones).
---

# Editar la web de Mushbits

Antes de tocar código, lee `reference/convenciones.md` — ahí está el estado
actual de qué archivos existen y el patrón de interruptores seguros.
`index.html` es la única versión de la web en este repo (no hay archivos
duplicados que sincronizar).

## Flujo de trabajo

<flujo>
1. Lee `reference/convenciones.md` (siempre, es corto).
2. Identifica en qué parte de `index.html` (u otro archivo del repo) tiene
   que aplicarse el cambio.
3. Haz el cambio.
4. Verifica siguiendo `reference/verificacion.md` — servidor local, consola,
   escritorio Y móvil, interacción real si aplica.
5. Reporta con una captura de pantalla si el cambio es visible.
</flujo>

## Al revisar un archivo que el usuario adjunta como "versión actualizada"

Esto pasa a menudo en este proyecto: el usuario trabaja el HTML fuera de
esta conversación (con otra sesión, a mano, con otra herramienta) y lo
adjunta para que lo revises. En ese caso:

1. Compara contra la versión que ya está en la carpeta del proyecto con
   `diff` — no leas los dos archivos enteros de memoria, son demasiado
   grandes (imágenes en base64) y el diff sale mejor.
2. Trunca las líneas largas del diff antes de leerlo (son bloques de
   base64) — quédate con qué cambió estructuralmente, no con los bytes.
3. Prueba de verdad cada pieza nueva en el navegador (no solo leas el
   código y asumas que funciona) — es la única forma en que apareció el
   bug real de contraste móvil documentado en `reference/verificacion.md`.
4. Si vas a corregir algo que encuentres, hazlo directamente en el archivo
   que te adjuntaron (para que la corrección quede ya en su copia) y dilo
   explícitamente en tu respuesta — no lo arregles en silencio.
5. Si el archivo introduce una convención nueva (un archivo con otro
   nombre, una integración nueva tipo Supabase, un patrón de seguridad
   nuevo), actualiza `reference/convenciones.md` para que la próxima
   revisión ya lo tenga en cuenta — esta skill debe quedarse al día sola.

## Fuera de alcance

- **Escribir copy nuevo de marketing/redes/anuncios** → eso es
  `mushbits-content-voice`. Esta skill toca código, no redacta mensajes de
  campaña desde cero (sí puede corregir una errata en un texto ya escrito).
- **Generar un PDF/informe/checklist** → eso es `mushbits-brand-doc`.
- **Rediseñar el esquema de la base de datos de Supabase o el backend de
  Apps Script más allá de lo que ya existe** (añadir tablas nuevas,
  cambiar la lógica de negocio del planning) → confírmalo con el usuario
  antes de tocarlo; esta skill cubre la integración desde el lado del HTML
  (endpoints, claves, formularios), no el diseño del sistema del otro lado.
- **Un sitio web que no sea el de Mushbits** → no apliques estas
  convenciones (paleta, patrón de interruptores) a otro proyecto sin que
  el usuario lo pida explícitamente.

## Ejemplos

Ver `examples/ejemplos.md`.
