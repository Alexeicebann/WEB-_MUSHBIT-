# Ejemplos — mushbits-brand-doc

Tres peticiones reales (o muy parecidas a reales) de este proyecto, tal como
las escribiría el usuario, y cómo debería interpretarlas y resolverlas la
skill.

<ejemplo_1>
<peticion_usuario>
"me podrías apuntar en una hoja a parte del pdf creado para que necesitas
todos los datos fiscales y todo lo que necesitas para poner en marcha la
tienda?"
</peticion_usuario>

<interpretacion>
El usuario ya tiene un PDF checklist ("mushbits-pendientes.pdf", qué
rellenar). Pide un documento **distinto** — no una edición del primero —
que explique el *porqué* de cada punto, no el *qué*. "Hoja a parte" =
archivo nuevo, no una sección añadida al checklist existente. Es un
documento de referencia corto: no hace falta portada oscura ni índice
largo, con que cada punto tenga un bloque claro basta.
</interpretacion>

<resultado_ideal>
Un PDF nuevo (p. ej. `mushbits-por-que-lo-necesito.pdf`) con una sección por
cada punto pendiente real del proyecto (hosting/dominio, credenciales
Redsys, catálogo, etc.), cada una con "Por qué", "Qué necesito" y "Dónde se
usa", usando `pending_box`/`note_box` para marcar bloqueante vs. pendiente.
Se entrega con `SendUserFile`, sin tocar el checklist original.
</resultado_ideal>
</ejemplo_1>

<ejemplo_2>
<peticion_usuario>
Adjunta dos PDFs (uno de estrategia de campaña "Crunch Different", otro de
calendario editorial "Crujido Honesto") y dice: "combíname estos dos pdf's
con el estilo que tenemos y elimina lo que sobra y añade lo que falta"
</peticion_usuario>

<interpretacion>
Esto dispara el paso de análisis obligatorio (`<analisis_documento>`) antes
de escribir nada, porque hay que decidir cómo encajan dos fuentes que no se
escribieron pensando la una en la otra. Aquí el hallazgo clave del análisis
fue: las dos fuentes usan **dos conceptos de campaña distintos** para lo
mismo. La resolución correcta no es elegir uno y borrar el otro — es
convertir el más desarrollado ("Crunch Different") en el paraguas de
campaña, y reposicionar el otro ("Crujido Honesto") como una serie de
contenido *dentro* de ese paraguas, dejándolo dicho explícitamente en el
documento en vez de fingir que siempre encajaron. "Elimina lo que sobra" =
las alertas/notas de validación aparecían por triplicado entre ambas fuentes
→ una sola sección "Pendiente de validar" unificada.
</interpretacion>

<resultado_ideal>
Un único PDF largo con portada + índice real (TOC vía `multiBuild`),
estructura: estrategia de marca primero, calendario editorial como "Ciclo 1"
de la hoja de ruta de la estrategia, una sola sección de pendientes
unificada, y una frase explícita en el texto conectando ambos conceptos de
campaña. Verificado con el flujo de pypdf + qlmanage antes de entregar.
</resultado_ideal>
</ejemplo_2>

<ejemplo_3>
<peticion_usuario>
"Me puedes hacer un resumen general de este chat que esté relacionado con la
empresa... para que otro miembro del equipo pueda continuar con las
próximas tareas"
</peticion_usuario>

<interpretacion>
No hay un documento fuente que combinar — la fuente es todo el trabajo ya
hecho en la conversación (código, decisiones, estado del proyecto). Esto es
un dossier de traspaso, no un informe de campaña. Antes de escribir,
conviene revisar el estado *real* de los archivos del proyecto (¿siguen
existiendo los que se mencionaron?, ¿qué flags están activos ahora mismo?)
en vez de fiarse solo de la memoria de la conversación — el caso real
encontró que dos archivos que se habían creado ya no estaban en el sitio
esperado, y esa discrepancia se apuntó honestamente en el documento en vez
de omitirse.
</interpretacion>

<resultado_ideal>
Un PDF con portada, índice, y secciones que van desde "qué es la empresa"
hasta "inventario de archivos" y "próximos pasos", con una caja `note_box`
señalando explícitamente los archivos que se esperaban pero no se
encontraron, para que el siguiente miembro del equipo lo confirme.
</resultado_ideal>
</ejemplo_3>
