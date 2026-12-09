#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Módulo de estilos reutilizable para documentos PDF de Mushbits/Merchand.

Ya usado y verificado visualmente (portada + índice con TOC real + tablas +
cajas de estado) en: mushbits-pendientes.pdf, por-que-lo-necesito.pdf,
Plan_Estrategico_Editorial_Mushbits.pdf y Guia_Proyecto_Mushbits.pdf.

NO reescribas este módulo desde cero para un documento nuevo — cópialo (o
impórtalo si el script vive en la misma carpeta) y solo añade el contenido
del documento nuevo llamando a las funciones de aquí. Los valores de color
vienen de ../../_shared/paleta-mushbits.md — si ese archivo cambia, actualiza
las constantes de abajo para que coincidan.

Entorno: este proyecto NO tiene Node.js, LibreOffice ni Python >= 3.10.
Por eso este módulo usa reportlab puro (no pptxgenjs, no WeasyPrint) y las
fuentes son las 14 base de PDF (Times/Helvetica) en vez de las reales de la
web (Playfair Display/Montserrat), que reportlab no puede cargar sin
gestión de fuentes TrueType adicional.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    KeepTogether, HRFlowable, PageBreak, NextPageTemplate,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfgen import canvas as canvas_mod

# ---------------------------------------------------------------- paleta --
# Mantener en sincronía con ../../_shared/paleta-mushbits.md
FOREST      = HexColor("#1F3B2C")
FOREST_2    = HexColor("#2E5540")
FOREST_3    = HexColor("#24443A")
CHILI       = HexColor("#DE5533")
CHILI_DARK  = HexColor("#B8431F")
GOLD        = HexColor("#C99A3E")
GOLD_INK    = HexColor("#8A6423")
INK         = HexColor("#1B2620")
INK_SOFT    = HexColor("#4B584E")
INK_FAINT   = HexColor("#8B9A8E")
LINE        = HexColor("#D8DED4")
CREAM       = HexColor("#FBF9F3")
CREAM_2     = HexColor("#F3EFE3")
SAGE        = HexColor("#E7EFDF")
SAGE_2      = HexColor("#D8E6CB")
PAPER       = HexColor("#FFFFFF")

PILL_DONE_BG, PILL_DONE_FG   = HexColor("#E7EFDF"), HexColor("#1F3B2C")
PILL_PEND_BG, PILL_PEND_FG   = HexColor("#F5E9CE"), HexColor("#8A6423")
PILL_BLOCK_BG, PILL_BLOCK_FG = HexColor("#F7DCD3"), HexColor("#B8431F")

PAGE_W, PAGE_H = A4
MARGIN = 20 * mm
CONTENT_W = PAGE_W - 2 * MARGIN

# ------------------------------------------------------------------ estilos --
eyebrow_style = ParagraphStyle("eyebrow", fontName="Helvetica-Bold", fontSize=9,
    leading=11, textColor=CHILI_DARK, spaceAfter=6)
h1_style = ParagraphStyle("h1", fontName="Times-Bold", fontSize=22, leading=26,
    textColor=FOREST, spaceBefore=0, spaceAfter=10)
h2_style = ParagraphStyle("h2", fontName="Times-Bold", fontSize=15, leading=18,
    textColor=FOREST, spaceBefore=16, spaceAfter=8)
h3_style = ParagraphStyle("h3", fontName="Times-Bold", fontSize=11.5, leading=14,
    textColor=CHILI_DARK, spaceBefore=10, spaceAfter=5)
body_style = ParagraphStyle("body", fontName="Helvetica", fontSize=9.3, leading=13.6,
    textColor=INK, spaceAfter=6)
body_soft = ParagraphStyle("body_soft", fontName="Helvetica", fontSize=9.3, leading=13.6,
    textColor=INK_SOFT, spaceAfter=6)
li_style = ParagraphStyle("li", fontName="Helvetica", fontSize=9.3, leading=13.4,
    textColor=INK, leftIndent=12, spaceAfter=3)
li_soft = ParagraphStyle("li_soft", fontName="Helvetica", fontSize=9.3, leading=13.4,
    textColor=INK_SOFT, leftIndent=12, spaceAfter=3)
cell_style = ParagraphStyle("cell", fontName="Helvetica", fontSize=8.3, leading=11.4,
    textColor=INK)
cell_bold = ParagraphStyle("cell_bold", fontName="Helvetica-Bold", fontSize=8.3,
    leading=11.4, textColor=FOREST)
cell_head = ParagraphStyle("cell_head", fontName="Helvetica-Bold", fontSize=8.3,
    leading=11, textColor=PAPER)
quote_style = ParagraphStyle("quote", fontName="Times-Italic", fontSize=12, leading=17,
    textColor=FOREST, alignment=TA_CENTER)
toc_h1 = ParagraphStyle("toc_h1", fontName="Helvetica-Bold", fontSize=10.5, leading=16,
    textColor=FOREST, spaceBefore=6)
toc_h2 = ParagraphStyle("toc_h2", fontName="Helvetica", fontSize=9.3, leading=13,
    textColor=INK_SOFT, leftIndent=12)


# ------------------------------------------------------------ helpers de contenido --

def P(text, style=body_style):
    return Paragraph(text, style)


def bullets(items, style=li_style, bullet="•  "):
    return [Paragraph(bullet + t, style) for t in items]


def spacer(h=6):
    return Spacer(1, h)


def hr(color=LINE, thickness=0.6, before=8, after=10):
    return HRFlowable(width="100%", thickness=thickness, color=color,
                       spaceBefore=before, spaceAfter=after)


def styled_table(header, rows, col_widths, header_bg=FOREST, zebra=True):
    """Tabla con cabecera forest y filas alternas sage. `rows` puede llevar
    strings o Paragraph ya construidos (útil para celdas con negrita)."""
    data = [[Paragraph(str(h), cell_head) for h in header]]
    for r in rows:
        data.append([c if isinstance(c, Paragraph) else Paragraph(str(c), cell_style) for c in r])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("BOX", (0, 0), (-1, -1), 0.6, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), SAGE))
    t.setStyle(TableStyle(style))
    return t


def pill(text, bg, fg):
    t = Table([[Paragraph(text, ParagraphStyle("pill", fontName="Helvetica-Bold",
                fontSize=7, textColor=fg, alignment=TA_CENTER))]])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("ROUNDEDCORNERS", [6, 6, 6, 6]),
    ]))
    return t


def callout(text, style=quote_style, bg=SAGE, border=FOREST):
    """Cita/idea central destacada, con fondo y borde de color. Para una
    versión sobre fondo oscuro, pasa bg=FOREST y un style con textColor blanco."""
    inner = Table([[Paragraph(text, style)]], colWidths=[CONTENT_W - 20])
    inner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 1, border),
        ("TOPPADDING", (0, 0), (-1, -1), 14), ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
        ("LEFTPADDING", (0, 0), (-1, -1), 16), ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("ROUNDEDCORNERS", [10, 10, 10, 10]),
    ]))
    return inner


def pending_box(title, items, blocker=False):
    """Caja de aviso. blocker=False -> "PENDIENTE DE VALIDAR" (dorado).
    blocker=True -> "BLOQUEANTE" (chili) para lo que de verdad detiene el
    lanzamiento. No uses esta caja para notas neutras — usa note_box."""
    if blocker:
        label, lbg, lfg, boxbg, boxborder, textcolor = (
            "BLOQUEANTE", PILL_BLOCK_BG, PILL_BLOCK_FG, HexColor("#FCF1EC"), CHILI, CHILI_DARK)
    else:
        label, lbg, lfg, boxbg, boxborder, textcolor = (
            "PENDIENTE DE VALIDAR", PILL_PEND_BG, PILL_PEND_FG, HexColor("#FBF6EA"), GOLD, GOLD_INK)
    header = Table([[pill(label, lbg, lfg),
                      Paragraph(title, ParagraphStyle("pbt", fontName="Helvetica-Bold",
                                fontSize=9.5, textColor=textcolor))]],
                    colWidths=[28 * mm, None])
    header.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    body = [header, spacer(6)] + bullets(items, li_soft)
    box = Table([[body]], colWidths=[CONTENT_W - 20])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), boxbg),
        ("BOX", (0, 0), (-1, -1), 0.75, boxborder),
        ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LEFTPADDING", (0, 0), (-1, -1), 14), ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("ROUNDEDCORNERS", [10, 10, 10, 10]),
    ]))
    return box


def note_box(title, items):
    """Caja de nota neutra (sage/forest) — para reglas o avisos que no son
    "algo pendiente de dar", sino contexto o una convención a recordar."""
    header = Table([[pill("NOTA", SAGE_2, FOREST),
                      Paragraph(title, ParagraphStyle("nbt", fontName="Helvetica-Bold",
                                fontSize=9.5, textColor=FOREST))]],
                    colWidths=[18 * mm, None])
    header.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    body = [header, spacer(6)] + bullets(items, li_soft)
    box = Table([[body]], colWidths=[CONTENT_W - 20])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SAGE),
        ("BOX", (0, 0), (-1, -1), 0.75, FOREST_2),
        ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LEFTPADDING", (0, 0), (-1, -1), 14), ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("ROUNDEDCORNERS", [10, 10, 10, 10]),
    ]))
    return box


# --------------------------------------------------------- doc / TOC / portada --

class MushbitsDocTemplate(BaseDocTemplate):
    """DocTemplate con índice (TOC) real: captura cada Paragraph en h1_style/
    h2_style al renderizar y anota su número de página. Requiere construir
    con doc.multiBuild(story, canvasmaker=canvas_mod.Canvas) — NO doc.build(),
    o el índice no resuelve los números de página correctamente."""

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            text = flowable.getPlainText()
            if style == "h1":
                self.notify('TOCEntry', (0, text, self.page))
                key = f"h1-{self.page}-{text[:20]}"
                self.canv.bookmarkPage(key)
                self.canv.addOutlineEntry(text, key, level=0, closed=False)
            elif style == "h2":
                self.notify('TOCEntry', (1, text, self.page))


def header_footer(footer_left):
    """Pie de página estándar de página interior. footer_left es el texto de
    la izquierda, p. ej. "MUSHBITS · MERCHAND"."""
    def _draw(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica-Bold", 7.5)
        canvas.setFillColor(INK_FAINT)
        canvas.drawString(MARGIN, 12 * mm, footer_left)
        canvas.drawRightString(PAGE_W - MARGIN, 12 * mm, f"Página {doc.page}")
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.5)
        canvas.line(MARGIN, 16 * mm, PAGE_W - MARGIN, 16 * mm)
        canvas.restoreState()
    return _draw


def cover_page(eyebrow, title_lines, subtitle, footer_lines):
    """Portada oscura estándar: eyebrow dorado, título serif blanco (una
    línea por elemento de title_lines), subtítulo chili en cursiva, y hasta
    3 líneas de pie en la parte baja. Círculos decorativos forest_2 fijos.

    Ejemplo:
        cover_page(
            "MUSHBITS · DOCUMENTO INTERNO",
            ["Guía del Proyecto"],
            "Marca, web y estado actual.",
            ["Mushbits · CARLOMI 25 S.L. — Septiembre 2026",
             "Resume la identidad de marca y el estado del proyecto."],
        )
    """
    def _draw(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(FOREST)
        canvas.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
        canvas.setFillColor(FOREST_2)
        canvas.circle(PAGE_W - 20 * mm, PAGE_H - 30 * mm, 70 * mm, fill=1, stroke=0)
        canvas.setFillColor(FOREST_3)
        canvas.circle(PAGE_W + 10 * mm, PAGE_H + 5 * mm, 45 * mm, fill=1, stroke=0)

        canvas.setFillColor(GOLD)
        canvas.setFont("Helvetica-Bold", 11)
        canvas.drawString(MARGIN, PAGE_H - 60 * mm, eyebrow.upper())

        canvas.setFillColor(HexColor("#FFFFFF"))
        canvas.setFont("Times-Bold", 30)
        y = PAGE_H - 90 * mm
        for line in title_lines:
            canvas.drawString(MARGIN, y, line)
            y -= 10 * mm

        canvas.setFillColor(CHILI)
        canvas.setFont("Times-BoldItalic", 20)
        canvas.drawString(MARGIN, y - 3 * mm, subtitle)

        canvas.setFillColor(HexColor("#9FB09B"))
        canvas.setFont("Helvetica", 9.5)
        fy = 40 * mm
        for line in footer_lines:
            canvas.drawString(MARGIN, fy, line)
            fy -= 5.5 * mm
        canvas.restoreState()
    return _draw


def build_doc(filename, title, author, cover_draw_fn, footer_left):
    """Crea el BaseDocTemplate con dos PageTemplate: "Cover" (portada, sin
    pie de página) y "Normal" (contenido, con pie de página). Devuelve
    (doc, story) — añade tu contenido a `story` y termina con:
        story.append(NextPageTemplate("Normal")); story.append(PageBreak())
        ... índice ...
        ... secciones ...
        doc.multiBuild(story, canvasmaker=canvas_mod.Canvas)
    """
    doc = MushbitsDocTemplate(filename, pagesize=A4,
                               leftMargin=MARGIN, rightMargin=MARGIN,
                               topMargin=22 * mm, bottomMargin=20 * mm,
                               title=title, author=author)
    frame_normal = Frame(MARGIN, 20 * mm, CONTENT_W, PAGE_H - 42 * mm, id="normal")
    frame_cover = Frame(MARGIN, 20 * mm, CONTENT_W, PAGE_H - 42 * mm, id="cover")
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[frame_cover], onPage=cover_draw_fn),
        PageTemplate(id="Normal", frames=[frame_normal], onPage=header_footer(footer_left)),
    ])
    return doc, []


def toc_flowable():
    """Índice con dos niveles (h1/h2). Insértalo justo después de la portada,
    antes del primer PageBreak de contenido."""
    toc = TableOfContents()
    toc.levelStyles = [toc_h1, toc_h2]
    return toc
