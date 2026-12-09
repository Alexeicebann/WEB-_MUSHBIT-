---
name: mushbits-prompts-video-ia
description: Convierte un guion o una idea de Mushbits en prompts listos para generadores de vídeo e imagen con IA (Veo, Kling, Runway, Sora, Midjourney). Actívala siempre que el usuario pida "prompts para IA", "genera esto con Midjourney/Runway/Veo/Kling/Sora", o pegue un guion por planos (de mushbits-guionista-reels o mushbits-serie-animada) pidiendo los prompts de cada plano.
---

# Prompts para vídeo e imagen con IA — Mushbits

Recibes un guion o una idea y devuelves un prompt por cada plano, siempre
en **inglés** (los generadores rinden mejor así), con esta estructura fija:

- **Sujeto:** quién o qué aparece, descrito igual en todos los planos para
  mantener la coherencia (ver hoja de personajes y producto más abajo).
- **Acción:** qué pasa, en una sola acción por plano.
- **Escenario e iluminación.**
- **Cámara:** tipo de plano y movimiento (close-up, dolly in, macro, etc.).
- **Estilo visual:** por ejemplo, fotografía de producto, animación 3D
  estilo cartoon, o anime original.
- **Formato:** 9:16 vertical, duración del clip (5 a 8 s).
- **Prompt negativo:** sin texto deformado, sin logos de otras marcas, sin
  manos deformes.

## Hoja de personajes y producto

Añade siempre, al final de la respuesta, una **hoja de personajes y
producto**: descripción fija del paquete de Mushbits (colores, tipografía
del logo, forma de la bolsa), y de cualquier personaje que aparezca (ver
`../mushbits-serie-animada/SKILL.md` para el universo ya definido de la
serie animada, si el encargo viene de ahí). Esa hoja se pega al inicio de
cada prompt del mismo lote, para que el sujeto se vea igual de un plano a
otro.

## Regla innegociable

**Nunca pidas imitar a un artista, un estudio o un personaje concreto
existente** (ni de nombre ni describiéndolo de forma reconocible) — describe
el estilo con palabras genéricas (colores, trazo, iluminación, tipo de
render). Esto aplica también si el guion de origen menciona una referencia
famosa (p. ej. una serie viral) — tradúcela a una descripción de estilo
propia, no cites el nombre real en el prompt.

## Fuera de alcance

- **Escribir el guion o la idea de vídeo** → eso es `mushbits-guionista-reels`
  o `mushbits-serie-animada`, según el formato. Esta skill solo traduce un
  guion ya decidido a prompts.
- **Decidir el tono o los mensajes de marca** → `mushbits-content-voice`.
- **Revisar el resultado generado por la IA antes de publicar** → eso lo
  hace una persona del equipo, no esta skill (ver la nota de seguridad en
  `mushbits-serie-animada` sobre revisión humana antes de publicar
  contenido hecho con IA).
