# Ejemplos — mushbits-web-edit

<ejemplo_1>
<peticion_usuario>
Adjunta un archivo `index.html` de 1.5MB y dice: "te voy a adjuntar el
archivo actualizado de la web para que puedas ver las modificaciones que
hemos hecho"
</peticion_usuario>

<interpretacion>
No hay una tarea explícita más allá de "revísalo" — pero en este proyecto
eso significa: diff contra la versión conocida, entender cada cambio
estructural, y **probarlo de verdad** en navegador (escritorio y móvil),
no solo leer el código y opinar. "Que veas las modificaciones" no es una
petición pasiva — el usuario espera una revisión real, con feedback
accionable, no un simple "lo he visto, se ve bien".
</interpretacion>

<resultado_ideal>
Diff estructural (líneas base64 truncadas) contra el `index.html` ya
presente en el repo, servidor local con el HTML + sus assets en la misma
carpeta, verificación en navegador de cada pieza nueva (lightbox, checkout,
hero), y un bug real encontrado y corregido directamente en el archivo
(contraste del hero en móvil) en vez de solo describirlo.
</resultado_ideal>
</ejemplo_1>

<ejemplo_2>
<peticion_usuario>
"cambia solo una cosita que es en vez de mushbits CARLOMI 25 SL que es a la
empresa que les vamos a presentar todo necesito qeu pongas la nuestra qie
es MERCHAND"
</peticion_usuario>

<interpretacion>
Petición corta, con erratas, pero concreta: sustituir una mención de marca
por otra en un documento/archivo ya existente. Antes de hacer un
find-and-replace ciego, hay que localizar TODAS las apariciones del texto a
cambiar y leer el contexto de cada una — porque una de ellas puede tener un
significado distinto que rompe si se sustituye igual (en el caso real, una
mención decía "equipo de Mushbits · CARLOMI 25 S.L." como pie de foto del
equipo, y sustituir directamente por "MERCHAND" ahí habría quedado
gramaticalmente confuso — hubo que adaptar la frase, no solo la palabra).
</interpretacion>

<resultado_ideal>
Grep de todas las apariciones antes de tocar nada, cambio aplicado a cada
una con el texto adaptado a su contexto (no un reemplazo mecánico
idéntico en los dos sitios), regenerar/verificar el resultado, y confirmar
con el usuario qué se cambió exactamente y dónde.
</resultado_ideal>
</ejemplo_2>

<ejemplo_3>
<peticion_usuario>
"el carrito de la web se queda con el numerito en rojo aunque esté vacío,
¿lo puedes arreglar?"
</peticion_usuario>

<interpretacion>
Bug report sin archivo adjunto — hay que localizar el código responsable en
los archivos vivos del proyecto (grep por el contador del carrito), y
—crucial— comprobar si el **mismo patrón** existe en más de un sitio
(el caso real: el contador de favoritos ya ocultaba el badge en 0, pero el
del carrito no lo hacía — el patrón correcto ya existía en el propio
archivo, solo había que aplicarlo también al carrito) y en los dos archivos
sincronizados (home + desktop), no solo en el primero que se encuentre.
</interpretacion>

<resultado_ideal>
Fix aplicado a ambos archivos HTML sincronizados, verificado en navegador
añadiendo y quitando productos del carrito para confirmar que el badge
aparece y desaparece correctamente, con captura de pantalla del antes/después.
</resultado_ideal>
</ejemplo_3>
