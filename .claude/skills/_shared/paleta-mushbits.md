# Mushbits — datos de marca canónicos

Fuente única de verdad para cualquier skill del proyecto que necesite colores,
tipografía o hechos básicos de la marca. Si un dato de marca cambia (nuevo
color, nuevo eslogan, nuevo dato de empresa), se actualiza **aquí** y todas
las skills que lo referencian quedan al día automáticamente — no lo copies
dentro de una skill concreta.

## Paleta de colores

| Token | Hex | Uso |
|---|---|---|
| Forest (principal) | `#1F3B2C` | Fondos oscuros, títulos, botón primario |
| Forest 2 | `#2E5540` | Degradados y formas decorativas sobre fondo forest |
| Chili | `#DE5533` | Acento — etiquetas, enlaces activos, CTA secundario |
| Chili dark | `#B8431F` | Texto/borde chili sobre fondo claro (más contraste) |
| Gold | `#C99A3E` | Acento cálido — detalles, "pendiente", próximos pasos |
| Gold ink | `#8A6423` | Texto dorado sobre fondo claro |
| Cream | `#FBF9F3` | Fondo claro principal |
| Cream 2 | `#F3EFE3` | Variante de fondo claro (paneles "próximos pasos") |
| Sage | `#E7EFDF` | Fondos suaves, tarjetas alternas |
| Sage 2 | `#D8E6CB` | Variante sage más saturada |
| Ink | `#1B2620` | Texto principal sobre fondo claro |
| Ink soft | `#4B584E` | Texto secundario / descripciones |
| Ink faint | `#8B9A8E` | Texto terciario, pies de página |
| Line | `#D8DED4` / `#E2DDCC` | Bordes y separadores sutiles |

Semáforo de estado (usado en checklists, roadmaps, tablas de estado):
- **Completado** — fondo `#E7EFDF`, texto `#1F3B2C`
- **Pendiente** — fondo `#F5E9CE`, texto `#8A6423`
- **Bloqueante** — fondo `#F7DCD3`, texto `#B8431F`

## Tipografía

| Contexto | Fuente real | Dónde se usa |
|---|---|---|
| Títulos / cifras | **Playfair Display** (serif) | Web (Google Fonts) |
| Cuerpo / UI | **Montserrat** (sans) | Web (Google Fonts) |
| Títulos en PDF | `Times-Bold` / `Times-Italic` | Documentos (reportlab no tiene Playfair; Times es el sustituto serif más cercano de sus fuentes base-14) |
| Cuerpo en PDF | `Helvetica` / `Helvetica-Bold` | Documentos |

## Motivo visual

Círculos grandes y difuminados como decoración de fondo en secciones oscuras
(hero, cierre, portadas de PDF) — echan de menos nunca un panel oscuro sin
uno. Tarjetas con esquinas muy redondeadas y sombra suave. Iconos de línea
(2px, esquinas redondeadas) dentro de círculos de color sólido. Etiquetas
"eyebrow" en mayúsculas, color chili, con una rayita corta delante.

## Hechos de marca y empresa (no los reinventes ni los aproximes)

- **Producto:** chips de shiitake **frito al vacío a baja temperatura
  (85°C)** con aceite de girasol, cultivado en La Rioja. Tres sabores —
  Original, Picante, Sal Marina — más Pack Mixto. *(Terminología corregida
  dos veces por el cliente: en oct. 2026 se dijo "cocinado a baja
  temperatura, no frito" para sustituir "horneado" — pero en nov. 2026 el
  Dpto. de Administración de Mushbits aclaró por email el proceso real de
  fabricación: el shiitake se fríe al vacío, lo que le da el toque crunch
  a la vez que se seca, con aceite de girasol a baja temperatura (85°C)
  que mantiene las propiedades nutricionales sin aportar oxidantes;
  después se condimenta y se enfría. La redacción correcta y vigente es
  "frito al vacío a baja temperatura" — nunca "no frito"/"sin freír"/"sin
  fritura", y nunca tampoco "frito" a secas sin especificar "al vacío a
  baja temperatura" (para no sonar a fritura convencional).)*
- **Eslogan base (web):** "Mushbits, del bosque a tu boca." *(Corrección del
  cliente en oct. 2026: se sustituye el eslogan anterior, "Del bosque a tu
  bolsillo, sin pasar por la freidora", por el que trae el documento oficial
  de textos de la web.)*
- **Concepto de campaña vigente:** "CRUNCH DIFFERENT" / "El snack que no
  esperabas" — territorio "The Unexpected Snack". Convive con el eslogan
  base, no lo sustituye.
- **Empresa (razón social):** CARLOMI 25 S.L. · CIF B75628826 · Camino de la
  Mazorra S/N, Autol (La Rioja) · 0034 622 684 812 (con prefijo
  internacional, tal y como pidió el cliente) · info@mushbits.com ·
  L–V 9:00–18:00.
- **Agencia:** Merchand — hace la web y la estrategia de marca/campaña para
  Mushbits (CARLOMI 25 S.L. es el cliente).
- Atributos verificables: sin gluten, 100% vegano, sin lactosa, sin
  aceite de palma. *(Corrección del cliente en oct. 2026: el producto
  SÍ lleva azúcares añadidos y aceite de girasol — nunca se afirma "cero
  azúcares añadidos" ni "sin aceite" sin matizar "de palma". El reclamo
  "cero azúcares añadidos" de la web se sustituyó por "sin aceite de
  palma", que sí es cierto.)*
- **Historia de fundación (real, confirmada):** la idea la tuvo Hector
  Hernando Calvo, y Mushbits nació en 2025. Surgió en una sesión de
  brainstorming en el campo, con la idea de romper con lo convencional y
  demostrar que un hongo noble se podía disfrutar en cualquier momento y
  lugar. Ya está publicada en `index.html`, sección `#equipo` ("Nuestra
  historia") — no la reescribas desde cero, amplíala solo con datos igual
  de verificados si aparecen.
  (Nota: el documento fuente original escribía "Hecto"; un mensaje
  posterior del cliente lo confirmó como "Hector H.", así que se ha
  tomado como el nombre correcto.)
- **Precio y formato de venta al público (reales, confirmados):** en la
  tienda online (`index.html#sabores`) se vende un único formato para
  los cuatro productos — **"Value pack" de 12 bolsas de 20 g c/u**,
  18,00 € IVA incluido — tanto para los tres sabores individuales
  (Original, Picante, Sal Marina) como para el Pack Mixto (12 bolsas,
  4 de cada sabor). *Corrección sobre una versión anterior de esta
  ficha: en algún momento se apuntó "caja grande de 20 uds." para los
  sabores individuales — el cliente lo corrigió explícitamente: son 12
  uds. igual que el resto, no 20.* Esto es aparte de los formatos de
  canal profesional/HORECA ("Expositor individual" y "Expositor
  grande", en `index.html#horeca`) — esos dos ya estaban bien y no se
  tocan.
- **Equipo (real, confirmado):**
  - Hector H. — Fundador: promociona y vende los productos, capta y
    fideliza clientes. *(Corrección del cliente en oct. 2026: el rol
    mostrado en la web es solo "Fundador", no "Comercial · Fundador".)*
  - María S.M. — Gerente: lidera, organiza y toma las decisiones.
  - Sonia E. — Atención al cliente: atiende, ayuda y fideliza al cliente.
  Publicado en `index.html#equipo`, con foto real de Hector y de María
  (incrustadas como base64 directamente en el HTML, siguiendo la
  convención del proyecto — no hay carpeta de imágenes externa). Sonia
  muestra sus iniciales en vez de foto — decisión deliberada del cliente
  por ahora, no lo trates como pendiente ni se lo señales como hueco a
  rellenar salvo que el usuario pida añadirla.

- **La web no ofrece ningún descuento de bienvenida.** La tarjeta
  emergente de suscripción (newsletter) NO promete ningún % de
  descuento — el negocio no puede ofrecerlo. Su copy invita a
  apuntarse para recibir recetas, novedades y aviso anticipado de
  sabores nuevos, sin ninguna oferta económica asociada.

## Reglas de contenido que nunca se rompen

Detalladas en la skill `mushbits-content-voice`, pero como regla general de
proyecto: nunca afirmar propiedades médicas/curativas del shiitake; el dato
de ahorro de emisiones (~19%, freír al vacío a baja temperatura vs. fritura tradicional) siempre se presenta como
estimación orientativa de un estudio externo (Washington State University),
nunca como certificación propia de Mushbits; no inventar historia de
fundación ni datos del equipo más allá de lo confirmado arriba — sigue
pendiente de fotos reales y de si hay más cofundadores o equipo que sumar;
nunca afirmar "cero azúcares añadidos" (el producto sí lleva azúcares
añadidos) — el reclamo verificable en su lugar es "sin aceite de palma";
nunca prometer un descuento de bienvenida u otro % de descuento que el
negocio no haya confirmado explícitamente.
