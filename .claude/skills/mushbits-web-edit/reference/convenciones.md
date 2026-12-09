# Convenciones técnicas de la web de Mushbits

## Estado confirmado en este repo (GitHub `Alexeicebann/WEB-_MUSHBIT-`)

Este es el **único** repositorio activo del proyecto — sustituye a un
repositorio anterior (`Alexeicebann/MUSHBITS`) que ha quedado obsoleto y
puede ignorarse si aparece mencionado en algún documento antiguo. No hay
`mushbits-home.html` ni `mushbits-desktop.html`: **`index.html` es la única
versión de la web**, responsive, y no existe ninguna regla de
sincronización entre archivos que aplicar.

Archivos en la raíz:

- `index.html` — la web completa (hero con vídeo scrubbed por scroll,
  selector de idioma ES/EN/FR/PT/CA, tienda, buscador de tiendas y
  distribuidores, lightbox, checkout).
- `aviso-legal.html`, `politica-cookies.html`, `terminos-condiciones.html`
  — texto legal, en la raíz del repo, enlazados desde el footer de
  `index.html`.
- `README.md` — descripción general del proyecto y su estructura.

Carpeta `assets/`:

- `assets/video/hero-video.mp4` y `assets/video/hero-video-movil.mp4` — el
  vídeo de fondo del hero (versión escritorio y móvil). Si mueves o renombras
  estos archivos, actualiza las dos etiquetas `<source>` correspondientes en
  `index.html` (búscalas por `hero-video`).
- `assets/brand-reference/` — imágenes de referencia de marca/logo
  (material de apoyo). No están enlazadas desde ninguna página — son solo
  archivos fuente para consulta.

No están confirmados en este repo (no dar por hecho que existen sin
comprobarlo primero): `pedido-confirmado.html`, `pedido-fallido.html`,
`google-apps-script.gs`. Si el usuario menciona alguno, pregunta o búscalo
antes de asumir su contenido.

## Buscador de tiendas y distribuidores

Sección "Dónde comprar" en `index.html`, con pestañas Tiendas/Distribuidores
y un mapa. El array `LOCATIONS` en el script está **vacío a propósito** — la
sección no se muestra hasta que se rellene con el listado real de puntos de
venta. No inventes ubicaciones de ejemplo; si el usuario pide "probar" la
sección, usa datos claramente marcados como ficticios y quítalos después.

## Idiomas

El selector de idioma de este repo usa un sistema distinto al de
versiones anteriores del proyecto: un array `LANGS = ['es', 'en', 'fr',
'pt', 'ca']` y un objeto `I18N_TEXTS` que mapea cada frase en español a un
array de traducciones (en el mismo orden que `LANGS`, sin el español —
el español es el texto "en vivo" del HTML). Si añades texto nuevo
visible, añade también su traducción en `I18N_TEXTS`, o se quedará en
español para los demás idiomas (no rompe nada, pero queda a medio
traducir). No es el mismo patrón que `data-i18n`/`data-i18n-html` de
versiones anteriores del proyecto — no mezcles ambos estilos en este
archivo.

## El patrón "interruptor vacío/false = seguro por defecto"

Todas las integraciones nuevas de este proyecto arrancan **desactivadas**
hasta que el dato real que necesitan está confirmado, y solo entonces se
activan cambiando un valor:

| Interruptor | Dónde | Qué activa |
|---|---|---|
| `GAS_ENDPOINT` | `index.html` (JS) | URL del backend de Google Apps Script — vacío = cae a `mailto:` |
| `PAGO_CON_TARJETA` | `index.html` (JS) | `false` = checkout no ofrece tarjeta; comportamiento antiguo sin cambios |
| `REDSYS_ENABLED` | `google-apps-script.gs` (no confirmado en este repo) | `false` = no cobra, solo registra el pedido |
| `SB_URL` / `SB_KEY` | `index.html` (JS) | Endpoint/clave pública de Supabase para `pedidos_shirake`/`contactos_shirake` — si Supabase no responde, cae automáticamente al Google Sheet de siempre |

Si añades una integración nueva que dependa de un dato externo (una API key,
un endpoint, una credencial), síguelo: que arranque en su valor "no hace
nada" por defecto, y que el código que la usa compruebe ese valor antes de
actuar — nunca actives algo a medias porque "ya lo activaré cuando tenga la
clave". Coméntalo en el propio código, como ya se hace, para que quien lea
el archivo entienda qué pasos faltan antes de poner `true`.

## Nota de seguridad sobre claves públicas en el HTML

`SB_KEY` (la clave "publishable" de Supabase) está pensada para ir en
código de cliente — no es como una contraseña. Pero su seguridad real
depende de que las políticas de Row Level Security de las tablas
`pedidos_shirake`/`contactos_shirake` estén bien configuradas en Supabase
(que esa clave solo pueda *insertar*, nunca *leer* pedidos ajenos). Esto no
se puede verificar desde el código HTML — si vas a tocar la integración de
Supabase, menciónaselo al usuario en vez de asumir que ya está resuelto.

## Pago con tarjeta (Redsys)

Integración construida pero desactivada (`PAGO_CON_TARJETA = false`), a la
espera de 3 credenciales del banco: Código de Comercio (FUC), Número de
Terminal y Clave Secreta de firma. Ver el PDF
`Activar_Pago_Tarjeta_Mushbits.pdf` (entregado al usuario, no vive en este
repo) para los pasos que tiene que dar gerencia con el banco.

## Todo autocontenido, salvo el vídeo y las imágenes de referencia

Las imágenes de producto/logo/iconos van incrustadas como
`data:image/...;base64,...` directamente en el HTML — no dependen de
ninguna carpeta externa. La única excepción son los vídeos del hero
(`assets/video/`), que deben mantenerse en esa ruta relativa a `index.html`
salvo que actualices también las etiquetas `<source>`. Las tipografías
(Playfair Display + Montserrat) se cargan desde Google Fonts vía `<link>`
en el `<head>`. No hay `npm install` ni paso de compilación: se edita el
HTML directamente y ya está. Si necesitas convertir una imagen nueva a
base64, usa Python/Pillow — no hay herramientas de build de imágenes
instaladas.

## Texto legal — cuidado especial

El contenido de `aviso-legal.html`, `politica-cookies.html` y
`terminos-condiciones.html` es texto oficial proporcionado literalmente por
la gestoría/abogado de CARLOMI 25 S.L. Si el usuario pide cambios de
*estilo* (colores, tipografía, layout) ahí, adelante. Si pide cambios de
*contenido* (una frase, un plazo, una condición), pregunta primero si el
cambio viene de la gestoría/abogado — no reescribas el texto legal por tu
cuenta ni "mejores la redacción".

## Sistema visual (mismo que la skill mushbits-brand-doc)

La paleta CSS de la web usa las mismas variables que
`../_shared/paleta-mushbits.md` (`--forest`, `--chili`, `--gold`, `--cream`,
`--sage`, etc.) — no la redefinas aquí, léela de ese archivo si necesitas
los valores exactos.
