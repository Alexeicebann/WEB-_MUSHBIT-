# Mushbits — web oficial

Web de **Mushbits** (snacks de shiitake frito al vacío a baja temperatura),
desarrollada por **Merchand** para **CARLOMI 25 S.L.** (razón social de
Mushbits). Es HTML puro, sin framework ni paso de compilación: cada página
funciona abriéndola directamente, sin necesidad de `npm install` ni de un
servidor de desarrollo.

> **Este es el repositorio activo del proyecto.** Sustituye a un repositorio
> anterior (`Alexeicebann/MUSHBITS`) que ha quedado obsoleto — todo lo que
> necesitaba ese repositorio (páginas legales, skills de Claude, recursos de
> marca) ya se ha migrado aquí.

## Estructura del repositorio

```
├── index.html                  — la web principal (una sola versión, responsive)
├── aviso-legal.html            — Aviso Legal y Política de Privacidad (RGPD)
├── politica-cookies.html       — Política de Cookies
├── terminos-condiciones.html   — Condiciones de Compra y Venta
├── assets/
│   ├── video/                  — vídeos del hero (escritorio y móvil)
│   └── brand-reference/        — imágenes de referencia de marca/logo (material
│                                  de apoyo, no se usan en vivo en la web)
├── .claude/
│   └── skills/                 — skills de Claude Code para seguir trabajando
│                                  en este proyecto (ver más abajo)
└── README.md                   — este archivo
```

Todo lo demás (imágenes de producto, logo, iconos) está incrustado como
`base64` directamente dentro de `index.html` y de las páginas legales, así
que no hace falta una carpeta de imágenes aparte para eso.

## Cómo verla en local

No hace falta ningún build. Basta con servir la carpeta con cualquier
servidor estático y abrir `index.html`, por ejemplo:

```bash
npx http-server -p 8080 -s
# abrir http://localhost:8080/index.html
```

Abrir el archivo directamente con `file://` también funciona para revisar
contenido, pero el vídeo del hero y algunas rutas relativas se comportan
mejor servidos por HTTP.

## Identidad de marca (resumen)

- **Producto:** chips de shiitake **frito al vacío a baja temperatura
  (85°C)** con aceite de girasol, cultivado en La Rioja. Sabores: Original,
  Sal Marina, Picante, más Pack Mixto.
- **Eslogan:** "Mushbits, del bosque a tu boca."
- **Paleta:** Forest `#1F3B2C` (principal) · Chili `#DE5533` (acento) · Gold
  `#C99A3E` (acento cálido) · Cream `#FBF9F3` (fondo claro) · Sage `#E7EFDF`
  (fondos suaves). Tipografía: Playfair Display (títulos) + Montserrat
  (cuerpo), vía Google Fonts.
- **Atributos verificables:** sin gluten, 100% vegano, sin lactosa, sin
  aceite de palma. El producto **sí lleva azúcares añadidos** — nunca se
  afirma "cero azúcares añadidos".
- El detalle completo de marca, tono de voz y reglas de contenido vive en
  `.claude/skills/_shared/paleta-mushbits.md` y en la skill
  `mushbits-content-voice` (ver abajo) — es la fuente única de verdad, no la
  dupliques a mano en otro sitio.

## Datos de la empresa

| Dato | Valor |
|---|---|
| Razón social | CARLOMI 25 S.L. |
| CIF | B75628826 |
| Domicilio fiscal | Camino de la Mazorra S/N, Autol (La Rioja) |
| Teléfono | 0034 622 684 812 |
| Email | info@mushbits.com |
| Horario | Lunes a viernes, 9:00–18:00 |
| Agencia | Merchand (desarrolla la web y la estrategia de marca/campaña) |

## Funcionalidades de la web

- **Tienda**: selector de sabor, ficha de producto, carrito y favoritos
  (localStorage), checkout.
- **Idiomas**: selector ES (por defecto) / EN / FR / PT / CA.
- **Buscador de tiendas y distribuidores**: sección "Dónde comprar" con mapa
  y pestañas Tiendas/Distribuidores. **Pendiente:** el array `LOCATIONS` en
  el script todavía está vacío — la sección no se muestra hasta que se
  rellene con el listado real de puntos de venta.
- **Backend**: los pedidos y contactos se envían a Supabase
  (`pedidos_shirake` / `contactos_shirake`); si Supabase no responde, caen
  de respaldo a una hoja de Google Sheets vía Apps Script, y en último caso
  se abre un email. Ver los comentarios junto a `SB_URL`/`GAS_ENDPOINT` en
  el script.
- **Pago con tarjeta (Redsys)**: integración ya construida, pero
  **desactivada** (`PAGO_CON_TARJETA` y `REDSYS_ENABLED` en `false`) hasta
  tener las credenciales reales del TPV Virtual del banco — ver el PDF
  *Activar_Pago_Tarjeta_Mushbits* para los pasos a seguir con el banco.

## Convenciones del proyecto

- **Interruptor vacío o `false` = seguro.** Cualquier función nueva que
  dependa de un dato externo (endpoint, credencial, pasarela de pago) se
  construye desactivada por defecto, y solo se activa cuando el dato real
  está confirmado.
- **Todo incrustado, cero dependencias externas** salvo Google Fonts. No
  hay paso de compilación: se edita el HTML directamente.
- Antes de escribir copy de marca (posts, anuncios, guiones), usa las
  skills de abajo en vez de reinventar el tono cada vez.

## Skills de Claude Code incluidas

Este repo trae en `.claude/skills/` un set de skills ya configurado para que
cualquier sesión de Claude Code sobre este proyecto tenga el contexto de
marca y las convenciones técnicas automáticamente:

| Skill | Para qué sirve |
|---|---|
| `mushbits-content-voice` | Tono de marca: copy de redes, emails, descripciones de producto |
| `mushbits-web-edit` | Editar el HTML/código de la web siguiendo las convenciones del proyecto |
| `mushbits-brand-doc` | Generar PDFs con la identidad visual de Mushbits (informes, checklists, guías) |
| `mushbits-guionista-reels` | Guiones de vídeo corto (TikTok/Reels/Shorts) |
| `mushbits-prompts-video-ia` | Convertir guiones en prompts para generadores de vídeo/imagen con IA |
| `mushbits-reciclador-contenido` | Convertir una pieza ya existente en posts para varias redes |
| `mushbits-serie-animada` | Serie animada "Mushi" y la estrategia de campaña "No soy ESA seta" |

La carpeta `_shared/paleta-mushbits.md` es la fuente única de verdad de
datos de marca y empresa — todas las skills la referencian en vez de
duplicar la información.

## Procedencia / migración

Este repositorio sustituye a `Alexeicebann/MUSHBITS`. Se han traído aquí los
elementos que faltaban de ese repositorio para que pueda eliminarse sin
perder nada:

- Las 3 páginas legales (antes solo estaban en el repo antiguo).
- La carpeta `.claude/skills/` completa.
- Las imágenes de referencia de marca (`assets/brand-reference/`).

El repositorio antiguo usaba además un sistema de traducción distinto
(claves `data-i18n` + diccionario por idioma, 6 idiomas incluido italiano) y
no tenía el buscador de tiendas/distribuidores — esa versión ha quedado
reemplazada por el desarrollo de este repositorio.
