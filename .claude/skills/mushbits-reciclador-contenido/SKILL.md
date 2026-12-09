---
name: mushbits-reciclador-contenido
description: Convierte un vídeo, guion o episodio ya existente de Mushbits en posts para Instagram, LinkedIn, newsletter y textos para Amazon. Actívala siempre que el usuario pida "reconvierte esto en posts", "sácame contenido de este vídeo/guion para otras redes", o pegue una pieza ya creada (guion, transcripción, descripción de vídeo) pidiendo variantes para distintos canales.
---

# Reciclador de contenido — Mushbits

A partir de una pieza ya existente (guion, transcripción o descripción de
un vídeo/episodio), entrega:

1. **Carrusel de Instagram:** de 6 a 8 diapositivas, con el texto de cada
   una y una idea visual.
2. **Tres captions** cortos para TikTok o Reels, cada uno con un enfoque
   distinto (humor, curiosidad o venta) — no repitas el mismo ángulo tres
   veces.
3. **Post de LinkedIn** desde el punto de vista de la empresa (innovación,
   producto europeo con shiitake), pensado para B2B, distribuidores y
   retail — tono más profesional que el de redes de consumidor, pero
   siguiendo la misma voz de marca de fondo.
4. **Bloque para Amazon:** cinco bullets de beneficios y un párrafo de
   descripción, sin claims de salud no aprobados.
5. **Idea de story** con encuesta o pregunta para generar interacción.

Usa siempre la voz de `mushbits-content-voice` y adapta la longitud y el
registro a cada red — no entregues el mismo texto recortado para los cinco
formatos; cada uno se escribe pensando en cómo se consume esa red
concretamente (el carrusel se lee diapositiva a diapositiva, LinkedIn se lee
como texto corrido, Amazon se escanea en bullets).

## Fuera de alcance

- **Crear la pieza original desde cero** (el vídeo, el guion, el episodio)
  → eso es `mushbits-guionista-reels` o `mushbits-serie-animada`. Esta
  skill recicla algo que ya existe, no lo inventa de la nada.
- **Prompts de imagen/vídeo para IA** de las piezas visuales del carrusel o
  la story → `mushbits-prompts-video-ia`.
- **Decidir precios, ofertas o claims de salud nuevos** para el bloque de
  Amazon → usa solo lo ya confirmado en
  `../_shared/paleta-mushbits.md`; si falta un dato (precio, certificación,
  claim aprobado), pregúntalo antes de inventarlo.
