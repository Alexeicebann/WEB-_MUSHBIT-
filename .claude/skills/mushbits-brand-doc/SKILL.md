---
name: mushbits-brand-doc
description: Genera documentos PDF con la identidad visual de marca de Mushbits/Merchand (informes, checklists rellenables, guías internas, planes estratégicos, dossiers de traspaso para el equipo). Actívala siempre que el usuario pida un PDF, informe, checklist, guía, resumen o dossier "para Mushbits", "en nuestro estilo", "como el que hicimos antes", o mencione documentos previos del proyecto (mushbits-pendientes.pdf, por-que-lo-necesito.pdf, Plan_Estrategico_Editorial_Mushbits.pdf, Guia_Proyecto_Mushbits.pdf) — incluso si no nombra explícitamente "PDF" o "reportlab". También úsala para actualizar o regenerar cualquiera de esos documentos existentes.
---

# Documentos de marca Mushbits

Produces documentos PDF que se ven como si vinieran del mismo equipo de
diseño que hizo la web de Mushbits — misma paleta, misma tipografía, mismos
patrones de tarjeta/tabla/aviso. El motivo de que esto exista como skill: ya
se ha construido este sistema visual **cuatro veces** a lo largo del
proyecto, y cada vez que se reescribe desde cero aparecen pequeñas
inconsistencias (un color ligeramente distinto, una tabla con otro padding).
Reutilizar el módulo evita eso y además es más rápido.

## Antes de escribir una sola línea: entiende el documento

Esto es lo único de esta skill que merece un paso de análisis explícito,
porque un documento de marca mal planeado es caro de rehacer (mucho texto,
muchas tablas). Antes de tocar el editor, responde por escrito estas
preguntas dentro de un bloque `<analisis_documento>`:

```xml
<analisis_documento>
1. ¿Qué documento(s) fuente tengo? (PDFs adjuntos, conversación previa, nada)
2. ¿Es un documento nuevo o una actualización de uno que ya existe en la
   carpeta MUSHBITS? Si ya existe, ¿qué archivo exacto hay que sobrescribir?
3. ¿Qué tipo de documento es? (informe/estrategia con TOC largo, checklist
   corta, guía de referencia de una página, dossier de traspaso)
   → esto decide si hace falta portada+índice (multiBuild) o basta un
   documento de una sola pasada (doc.build).
4. ¿Qué secciones va a tener, en qué orden? Boceta la lista antes de escribir
   contenido — así detectas duplicados o huecos antes de generar texto.
5. ¿Hay contenido que se solape con otro documento ya existente del
   proyecto? Si sí, decide qué se elimina de dónde antes de escribir (ver
   "Fusionar documentos" más abajo).
6. ¿Qué datos son reales/verificados y cuáles son estimaciones o cosas
   pendientes de confirmar? Márcalos así desde el principio — no lo dejes
   para una revisión posterior.
</analisis_documento>
```

Solo después de responder esto, empieza a escribir el script.

## Cómo construir el documento

1. Lee `templates/estilos_reportlab.py` antes de escribir código — no lo
   reescribas ni redefinas colores/estilos a mano. Cópialo (o impórtalo si
   tu script vive en la misma carpeta que él) e importa todo con
   `from estilos_reportlab import *`.
2. Para datos de marca (paleta, tipografía, hechos de empresa, eslogan,
   concepto de campaña) que necesites en el TEXTO del documento (no en el
   código), lee `../_shared/paleta-mushbits.md` — es la fuente única de
   verdad, compartida con las otras skills del proyecto.
3. Construye el documento con `build_doc(...)` + `cover_page(...)` +
   `toc_flowable()` si el documento es largo (más de ~4-5 secciones) — así
   el lector puede navegar. Para documentos cortos (una checklist, una nota
   de una página) puedes saltarte la portada oscura y el índice; usa
   criterio, no los añadas por rutina.
4. Escribe el contenido con los helpers: `styled_table`, `pill`, `callout`,
   `pending_box` (con `blocker=True` para lo que de verdad bloquea el
   lanzamiento, `blocker=False`/omitido para lo que solo falta confirmar),
   `note_box` para avisos neutros que no son "falta algo".
5. Termina siempre con `doc.multiBuild(story, canvasmaker=canvas_mod.Canvas)`
   si usaste índice — `doc.build()` no resuelve los números de página del
   TOC.

### Fusionar o actualizar documentos existentes

Si la petición es "combina estos dos documentos" o "actualiza el PDF que
hiciste": lee el/los documento(s) existentes primero (con el visor de PDF,
no de memoria), identifica qué contenido se repite literalmente entre
fuentes, y escribe una única versión de cada idea repetida — nunca dejes
dos secciones distintas diciendo lo mismo con palabras distintas. Si dos
fuentes usan conceptos que no encajan entre sí (p. ej. dos nombres de
campaña distintos para lo mismo), señálalo explícitamente en el documento
en vez de fingir que siempre fueron coherentes.

## Verificación obligatoria antes de entregar

Este entorno no tiene LibreOffice, Ghostscript, ni `pdftoppm`/poppler — no
existe un conversor PDF→imagen instalado. El flujo verificado que sí
funciona:

```bash
python3 -c "
from pypdf import PdfReader, PdfWriter
r = PdfReader('archivo.pdf')
print('pages:', len(r.pages))
for i in [1, 2]:  # portada + una página de contenido representativa
    w = PdfWriter(); w.add_page(r.pages[i-1])
    with open(f'p{i}.pdf', 'wb') as f: w.write(f)
"
qlmanage -t -s 900 -o . p1.pdf p2.pdf   # Quick Look de macOS
```

Luego **lee las imágenes `.png` resultantes con la herramienta de lectura de
imágenes** — no asumas que el PDF se ve bien solo porque el script no dio
error. Revisa al menos: la portada, una página con una tabla (¿se corta bien
entre páginas si es larga?), y una página con una `pending_box`/`callout`
(¿el texto cabe dentro del recuadro?). Si `pip install pypdf` hace falta,
instálalo sin preguntar — es una dependencia de solo-lectura, no cambia nada
del proyecto.

Si el documento tiene tablas largas que puedan partirse mal entre páginas
(el calendario editorial de 20 filas es el caso real que ya pasó), revisa
específicamente la página donde corta.

## Fuera de alcance

Esta skill es para **documentos PDF de Mushbits/Merchand**. Si el usuario
pide:
- Un documento para otra marca o proyecto sin relación → hazlo con
  buen criterio de diseño general, pero no le apliques esta paleta ni la
  llames "estilo Mushbits".
- Una presentación de diapositivas (`.pptx`) → incluye también portada y
  paleta de marca, pero usa `python-pptx`, no este módulo reportlab (son
  formatos distintos). Si no hay una skill de `.pptx` en el proyecto, sigue
  el mismo criterio de paleta/tipografía de `../_shared/paleta-mushbits.md`
  a mano.
- Editar directamente el HTML de la web → esa es `mushbits-web-edit`, no
  esta skill.
En cualquiera de estos casos, dilo brevemente y sigue con la skill correcta
o sin skill, según toque — no fuerces este flujo donde no encaja.

## Ejemplos

Ver `examples/ejemplos.md` para 3 casos de petición ambigua → interpretación
→ resultado, incluyendo el caso real de fusionar dos documentos con
conceptos de campaña distintos.
