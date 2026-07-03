from __future__ import annotations

import re
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parent
FONT_PATH = "/System/Library/Fonts/STHeiti Medium.ttc"
FONT_NAME = "STHeiti"
pdfmetrics.registerFont(TTFont(FONT_NAME, FONT_PATH))


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def inline_md(text: str) -> str:
    text = esc(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", text)
    return text


def build_pdf(md_path: Path, out_path: Path) -> None:
    md_text = md_path.read_text(encoding="utf-8")
    title = next((line[2:].strip() for line in md_text.splitlines() if line.startswith("# ")), "中文译文")
    styles = getSampleStyleSheet()
    base = {
        "fontName": FONT_NAME,
        "leading": 17,
        "spaceAfter": 7,
        "textColor": colors.HexColor("#111111"),
    }
    styles.add(ParagraphStyle("ZhTitle", parent=styles["Title"], fontName=FONT_NAME, fontSize=24, leading=30, spaceAfter=18))
    styles.add(ParagraphStyle("ZhH1", parent=styles["Heading1"], fontName=FONT_NAME, fontSize=17, leading=23, spaceBefore=18, spaceAfter=10, textColor=colors.HexColor("#1f1f1f")))
    styles.add(ParagraphStyle("ZhH2", parent=styles["Heading2"], fontName=FONT_NAME, fontSize=13, leading=18, spaceBefore=12, spaceAfter=7, textColor=colors.HexColor("#333333")))
    styles.add(ParagraphStyle("ZhBody", parent=styles["BodyText"], **base))
    styles.add(ParagraphStyle("ZhBullet", parent=styles["BodyText"], fontName=FONT_NAME, fontSize=10.5, leading=16, leftIndent=16, firstLineIndent=-8, spaceAfter=5))
    styles.add(ParagraphStyle("ZhMeta", parent=styles["BodyText"], fontName=FONT_NAME, fontSize=9, leading=13, textColor=colors.HexColor("#666666"), spaceAfter=12))

    story = []
    for raw in md_text.splitlines():
        line = raw.strip()
        if not line:
            story.append(Spacer(1, 3))
            continue
        if line.startswith("# "):
            story.append(Paragraph(inline_md(line[2:]), styles["ZhTitle"]))
        elif line.startswith("## "):
            if story:
                story.append(PageBreak())
            story.append(Paragraph(inline_md(line[3:]), styles["ZhH1"]))
        elif line.startswith("### "):
            story.append(Paragraph(inline_md(line[4:]), styles["ZhH2"]))
        elif line.startswith("- "):
            story.append(Paragraph("• " + inline_md(line[2:]), styles["ZhBullet"]))
        elif line.startswith("来源文件"):
            story.append(Paragraph(inline_md(line), styles["ZhMeta"]))
        else:
            story.append(Paragraph(inline_md(line), styles["ZhBody"]))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(out_path),
        pagesize=letter,
        rightMargin=0.78 * inch,
        leftMargin=0.78 * inch,
        topMargin=0.72 * inch,
        bottomMargin=0.72 * inch,
        title=title,
        author="Translated with Codex",
    )
    doc.build(story)


if __name__ == "__main__":
    if len(sys.argv) == 3:
        build_pdf(Path(sys.argv[1]), Path(sys.argv[2]))
    else:
        build_pdf(
            ROOT / "how_anthropic_teams_use_claude_code_zh.md",
            ROOT / "translated_pdfs" / "How-Anthropic-teams-use-Claude-Code_v2_zh.pdf",
        )
