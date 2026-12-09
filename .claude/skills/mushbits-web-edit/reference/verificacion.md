# Verificación obligatoria tras editar la web

No des un cambio por terminado solo porque el archivo se guardó sin errores
de sintaxis. Sigue este flujo siempre que el cambio sea visible u operable
en el navegador (contenido, estilos, interacción, formularios) — puedes
saltártelo solo para cambios que no tienen ningún efecto visible ni
funcional (p. ej. un comentario en el código, o un dato que aún no se lee
desde ningún sitio).

## 1. Sirve el archivo con un servidor local

Nunca abras el HTML como `file://` — algunas rutas (fetch, módulos) no
funcionan así. Usa el servidor de preview del proyecto:

```json
// .claude/launch.json
{
  "version": "0.0.1",
  "configurations": [
    { "name": "mushbits-static", "runtimeExecutable": "python3",
      "runtimeArgs": ["-m", "http.server", "8420"], "port": 8420 }
  ]
}
```

Si el archivo que estás probando no vive en la raíz del proyecto (por
ejemplo, un `index.html` nuevo en Descargas con su propio `hero-video.mp4`
al lado), copia ambos a una carpeta temporal del scratchpad y sirve desde
ahí — así las rutas relativas (vídeos, si los hay) se resuelven igual que
en producción.

## 2. Comprueba la consola

Sin errores rojos. Si hay warnings de red (404 en un recurso), revisa si es
esperado (p. ej. un vídeo que solo existe en el hosting real) o un enlace
roto de verdad.

## 3. Escritorio Y móvil — nunca solo uno

Cambia el viewport a 375px (móvil) además del tamaño de escritorio por
defecto, y vuelve a mirar el mismo cambio. Un diseño que se ve bien en
escritorio puede romperse en móvil por razones que no son obvias leyendo
el CSS — el caso real de este proyecto:

<caso_real>
Un hero con vídeo de fondo usaba un degradado oscuro **horizontal**
(oscuro a la izquierda, claro a la derecha) para que el texto, colocado a
la izquierda en dos columnas, tuviera contraste. Se veía perfecto en
escritorio. En móvil, el layout pasa a una sola columna y el texto ocupa
todo el ancho — así que la mitad derecha del párrafo caía sobre la zona
del degradado que apenas oscurecía nada, quedando casi ilegible sobre la
foto del producto de fondo. El CSS no tenía ningún error; el problema solo
existía combinando "layout de una columna" + "degradado pensado para dos
columnas", algo que nunca se ve si solo se prueba en escritorio.

La corrección fue un `@media` específico para móvil que sustituye el
degradado horizontal por un oscurecido uniforme (vertical + una capa plana
semitransparente) — contraste garantizado sin importar dónde caiga el
texto encima del vídeo.
</caso_real>

La lección general: cuando un elemento cambia de columnas múltiples a una
sola columna en móvil, revisa específicamente cualquier estilo que dependa
de *dónde* cae el contenido (degradados direccionales, posicionamiento
absoluto, anchos fijos) — son los que más fallan al cambiar de layout.

## 4. Si el cambio toca el carrito, checkout o formularios

Prueba la interacción real, no solo el aspecto visual: añade un producto,
abre el carrito, rellena el checkout, envía un formulario de contacto — y
confirma en la consola/red que la petición sale hacia donde debe (Google
Sheets, Supabase, mailto de respaldo, lo que corresponda).

## 5. Captura de pantalla final

Cuando el cambio afecta a algo visible, incluye una captura en tu respuesta
— no solo la descripción de lo que cambiaste. El usuario no puede ver el
navegador donde lo probaste.
