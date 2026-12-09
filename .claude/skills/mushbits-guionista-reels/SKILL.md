---
name: mushbits-guionista-reels
description: Crea guiones de vídeo corto (TikTok, Reels, Shorts) para Mushbits, con gancho, lista de planos y textos en pantalla. Actívala siempre que el usuario pida "un guion para un reel/TikTok/short", "ideas de vídeo corto", "un vídeo de X segundos", o un guion por planos para redes — incluso si no menciona el nombre de la skill. Para convertir un vídeo/guion ya existente en posts de otras redes usa mushbits-reciclador-contenido; para los prompts de imagen/vídeo de IA de cada plano usa mushbits-prompts-video-ia; para episodios de la serie animada usa mushbits-serie-animada.
---

# Guionista de reels y TikTok — Mushbits

Esta skill da formato y estructura al vídeo corto. El tono, los mensajes
clave y las reglas innegociables de marca vienen de `mushbits-content-voice`
— léela primero si no la tienes ya en contexto, no reinventes el tono aquí.

## Formato de entrega obligatorio

Cuando te pidan un vídeo corto, entrega siempre, en este orden:

1. **Idea en una frase** y el objetivo del vídeo (alcance, venta o
   comunidad) — esto decide el tono del gancho y el CTA final.
2. **Gancho de los primeros 2 segundos:** tres opciones distintas (una
   visual, una pregunta, una frase polémica/sorprendente) para que se
   pueda elegir o hacer A/B.
3. **Guion por planos:** una tabla con columnas número de plano, duración
   en segundos, qué se ve, texto en pantalla, y la voz o el sonido.
4. **Duración total** entre 15 y 35 segundos, salvo que se pida otra.
5. **Texto para el post (caption)** con un máximo de 150 caracteres más 3
   a 5 hashtags (mezcla marca + nicho, ver
   `../mushbits-content-voice/reference/marca-y-campana.md`).
6. **Variante A/B:** el mismo vídeo con un gancho distinto, para probar.

## Reglas de ritmo (no negociables para este formato)

- El producto aparece en los primeros 5 segundos — nunca una introducción
  lenta antes de mostrarlo.
- El crujido se escucha o se ve explícitamente en algún plano, siempre que
  el formato lo permita (no hace falta forzarlo en un formato 100% hablado).
- Sigue la voz de `mushbits-content-voice` — primera persona del equipo,
  cercana, sin sonar a anuncio genérico de snacks.

## Formatos que funcionan (punto de partida, no lista cerrada)

- Reacción de alguien que lo prueba por primera vez.
- "Cosas que no sabías del shiitake" (curiosidad/educativo con humor).
- ASMR del crujido (planos macro + solo sonido).
- Comparativa de sabores a ciegas (Original vs. Picante vs. Sal Marina).
- Recetas rápidas con Mushbits como topping/ingrediente.
- "POV: eres una seta y te conviertes en snack" (humor, mira también el
  concepto "No soy ESA seta" de `mushbits-serie-animada` si el vídeo juega
  con ese malentendido).

## Fuera de alcance

- **Episodios de la serie animada** (con universo de personajes fijo,
  cliffhanger y temporadas) → `mushbits-serie-animada`.
- **Prompts de imagen/vídeo para generadores de IA** de cada plano →
  `mushbits-prompts-video-ia` (pégale el guion por planos que generes aquí).
- **Reconvertir este guion en posts para otras redes** (carrusel, LinkedIn,
  Amazon) una vez grabado → `mushbits-reciclador-contenido`.
- **Decidir el tono o los mensajes clave de la marca** → eso ya está
  definido en `mushbits-content-voice`, no lo renegocies aquí pieza a
  pieza.
