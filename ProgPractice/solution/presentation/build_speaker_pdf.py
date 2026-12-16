"""Printable A4 PDF from SPEAKER.md (role speech for ДЗ)."""
from pathlib import Path
import re

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "SPEAKER.md"
OUT = ROOT / "SPEAKER.pdf"

INK = HexColor("#1C1712")
MUTED = HexColor("#6E6256")
ACCENT = HexColor("#A67B5B")
LINE = HexColor("#C9BBA6")
SOFT = HexColor("#F6F0E6")
HEADER_BG = HexColor("#2A2118")
CREAM = HexColor("#F6F0E6")

FONT, FONT_B = "Helvetica", "Helvetica-Bold"
for name, path in [
    ("Arial", r"C:\Windows\Fonts\arial.ttf"),
    ("Arial-Bold", r"C:\Windows\Fonts\arialbd.ttf"),
]:
    if Path(path).exists():
        try:
            pdfmetrics.registerFont(TTFont(name, path))
            FONT, FONT_B = "Arial", "Arial-Bold"
        except Exception:
            pass


def md_inline(text: str) -> str:
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"`([^`]+)`", r"<font face='Courier' size='9'>\1</font>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", text)
    return text


def parse_md_table(lines: list[str]) -> list[list[str]]:
    rows = []
    for line in lines:
        if re.match(r"^\|[\s\-:|]+\|$", line.strip()):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows.append(cells)
    return rows


def build_styles():
    ss = getSampleStyleSheet()
    styles = {
        "title": ParagraphStyle(
            "title",
            parent=ss["Title"],
            fontName=FONT_B,
            fontSize=16,
            leading=20,
            textColor=INK,
            spaceAfter=6,
            alignment=TA_CENTER,
        ),
        "meta": ParagraphStyle(
            "meta",
            parent=ss["Normal"],
            fontName=FONT,
            fontSize=9,
            leading=12,
            textColor=MUTED,
            spaceAfter=10,
            alignment=TA_CENTER,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=ss["Heading1"],
            fontName=FONT_B,
            fontSize=13,
            leading=16,
            textColor=INK,
            spaceBefore=12,
            spaceAfter=6,
        ),
        "h2": ParagraphStyle(
            "h2",
            parent=ss["Heading2"],
            fontName=FONT_B,
            fontSize=11,
            leading=14,
            textColor=ACCENT,
            spaceBefore=8,
            spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "body",
            parent=ss["Normal"],
            fontName=FONT,
            fontSize=10,
            leading=14,
            textColor=INK,
            alignment=TA_JUSTIFY,
            spaceAfter=6,
        ),
        "note": ParagraphStyle(
            "note",
            parent=ss["Normal"],
            fontName=FONT,
            fontSize=10,
            leading=13,
            textColor=INK,
            leftIndent=8,
            spaceAfter=6,
            backColor=SOFT,
            borderPadding=4,
        ),
        "cell": ParagraphStyle(
            "cell",
            parent=ss["Normal"],
            fontName=FONT,
            fontSize=8,
            leading=11,
            textColor=INK,
        ),
        "cell_h": ParagraphStyle(
            "cell_h",
            parent=ss["Normal"],
            fontName=FONT_B,
            fontSize=8,
            leading=11,
            textColor=CREAM,
        ),
    }
    return styles


def make_table(rows: list[list[str]], styles) -> Table:
    data = []
    for i, row in enumerate(rows):
        style = styles["cell_h"] if i == 0 else styles["cell"]
        data.append([Paragraph(md_inline(c), style) for c in row])
    col_n = max(len(r) for r in rows)
    usable = 180 * mm
    col_w = [usable / col_n] * col_n
    t = Table(data, colWidths=col_w, repeatRows=1)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), HEADER_BG),
                ("TEXTCOLOR", (0, 0), (-1, 0), CREAM),
                ("BACKGROUND", (0, 1), (-1, -1), HexColor("#FFFFFF")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#FFFFFF"), SOFT]),
                ("GRID", (0, 0), (-1, -1), 0.5, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return t


def md_to_flowables(text: str, styles):
    story = []
    lines = text.splitlines()
    i = 0
    first_h1 = True
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("# ") and not stripped.startswith("## "):
            story.append(Paragraph(md_inline(stripped[2:]), styles["title"]))
            i += 1
            continue

        if stripped.startswith("## "):
            if not first_h1:
                story.append(Spacer(1, 4))
            first_h1 = False
            story.append(HRFlowable(width="100%", thickness=0.6, color=LINE, spaceBefore=4, spaceAfter=4))
            story.append(Paragraph(md_inline(stripped[3:]), styles["h1"]))
            i += 1
            continue

        if stripped.startswith("### "):
            story.append(Paragraph(md_inline(stripped[4:]), styles["h2"]))
            i += 1
            continue

        if stripped == "---":
            story.append(HRFlowable(width="100%", thickness=0.5, color=LINE, spaceBefore=6, spaceAfter=6))
            i += 1
            continue

        if stripped.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = parse_md_table(block)
            if rows:
                story.append(Spacer(1, 4))
                story.append(make_table(rows, styles))
                story.append(Spacer(1, 8))
            continue

        # paragraph: gather until blank
        para_lines = [stripped]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(("#", "|", "---")):
            para_lines.append(lines[i].strip())
            i += 1
        joined = " ".join(para_lines)
        style = styles["note"] if joined.startswith("*[") or joined.startswith("<i>[") else styles["body"]
        # meta line under title
        if "Презентация:" in joined or "черновик с таблицами" in joined:
            story.append(Paragraph(md_inline(joined), styles["meta"]))
        else:
            story.append(Paragraph(md_inline(joined), style))

    return story


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont(FONT, 8)
    canvas.setFillColor(MUTED)
    page = canvas.getPageNumber()
    canvas.drawCentredString(A4[0] / 2, 12 * mm, f"{page}")
    canvas.drawString(18 * mm, 12 * mm, "SPEAKER · ProgPractice ДЗ · ФИТ-242")
    canvas.restoreState()


def main():
    styles = build_styles()
    md = SRC.read_text(encoding="utf-8")
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=18 * mm,
        title="Спич по ролям — ДЗ ProgPractice (Avatar)",
        author="ФИТ-242",
    )
    story = md_to_flowables(md, styles)
    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
