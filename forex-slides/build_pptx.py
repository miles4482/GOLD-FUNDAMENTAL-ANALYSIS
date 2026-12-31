#!/usr/bin/env python3
"""Build the forex training PowerPoint from slides.js."""

import json
import subprocess
from html.parser import HTMLParser
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "Forex-Training.pptx"

INK = RGBColor(0x1C, 0x24, 0x30)
MUTED = RGBColor(0x5C, 0x67, 0x58)
ACCENT = RGBColor(0x0F, 0x6E, 0x56)
CREAM = RGBColor(0xF4, 0xF1, 0xEA)
WHITE = RGBColor(0xFF, 0xFD, 0xF8)
LINE = RGBColor(0xD9, 0xD2, 0xC5)

DIAGRAMS = {
    "Continuation and the first warning": "charts/diagram-continuation-and-the-first-warning.png",
    "Equal lows, then a sweep": "charts/diagram-equal-lows-then-a-sweep.png",
    "Bullish order block": "charts/diagram-bullish-order-block.png",
    "Three candles, one gap": "charts/diagram-three-candles-one-gap.png",
}

LIVE_CHARTS = {
    ("FX:EURUSD", "D"): "charts/eurusd-1d.png",
    ("FX:EURUSD", "240"): "charts/eurusd-4h.png",
    ("FX:GBPUSD", "D"): "charts/gbpusd-1d.png",
}

CHART_LINKS = {
    "charts/eurusd-1d.png": ("EUR/USD daily on TradingView", "https://www.tradingview.com/chart/?symbol=FX%3AEURUSD"),
    "charts/eurusd-4h.png": ("EUR/USD 4-hour on TradingView", "https://www.tradingview.com/chart/?symbol=FX%3AEURUSD"),
    "charts/usdjpy-1d.png": ("USD/JPY daily on TradingView", "https://www.tradingview.com/chart/?symbol=FX%3AUSDJPY"),
    "charts/xauusd-1d.png": ("XAUUSD daily on TradingView", "https://www.tradingview.com/chart/?symbol=OANDA%3AXAUUSD"),
    "charts/gbpusd-1d.png": ("GBP/USD daily on TradingView", "https://www.tradingview.com/chart/?symbol=FX%3AGBPUSD"),
    "charts/dxy-1d.png": ("US Dollar Index on TradingView", "https://www.tradingview.com/chart/?symbol=TVC%3ADXY"),
}


class SlideParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.blocks = []
        self._buf = []
        self._tag = None
        self._skip = 0
        self._row = []
        self._in_row = False
        self._in_cell = False

    def handle_starttag(self, tag, attrs):
        if tag == "svg":
            self._skip += 1
            return
        if self._skip:
            return
        if tag in {"p", "li", "h3"}:
            self._flush()
            self._tag = tag
        elif tag == "div" and "callout" in dict(attrs).get("class", ""):
            self._flush()
            self._tag = "callout"
        elif tag == "tr":
            self._flush()
            self._in_row = True
            self._row = []
        elif tag in {"td", "th"}:
            self._in_cell = True
            self._buf = []
        elif tag == "br":
            self._buf.append(" ")

    def handle_endtag(self, tag):
        if tag == "svg":
            self._skip = max(0, self._skip - 1)
            return
        if self._skip:
            return
        if tag in {"td", "th"} and self._in_cell:
            self._row.append(" ".join("".join(self._buf).split()))
            self._buf = []
            self._in_cell = False
        elif tag == "tr" and self._in_row:
            if any(self._row):
                self.blocks.append(("row", " — ".join(self._row)))
            self._in_row = False
        elif tag in {"p", "li", "h3", "div"} and self._tag in {"p", "li", "h3", "callout"} and (
            tag == self._tag or (tag == "div" and self._tag == "callout")
        ):
            self._flush()

    def handle_data(self, data):
        if self._skip:
            return
        if self._tag or self._in_cell:
            self._buf.append(data)

    def _flush(self):
        text = " ".join("".join(self._buf).split())
        if text and self._tag:
            kind = "bullet" if self._tag == "li" else "text"
            if self._tag == "h3":
                kind = "heading"
            elif self._tag == "callout":
                kind = "caption"
            self.blocks.append((kind, text))
        self._buf = []
        self._tag = None


def load_slides():
    script = """
const fs = require('fs');
const vm = require('vm');
const ctx = {};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8') + '; this.SLIDES = SLIDES;', ctx);
process.stdout.write(JSON.stringify(ctx.SLIDES));
"""
    raw = subprocess.check_output(["node", "-e", script, str(ROOT / "slides.js")])
    return json.loads(raw)


def set_run(run, text, size, color, bold=False):
    run.text = text
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = "Calibri"


def add_text_box(slide, left, top, width, height, text, size, color, bold=False, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    set_run(p.add_run(), text, size, color, bold)
    return box


def add_hyperlink(paragraph, text, url, size=14):
    run = paragraph.add_run()
    set_run(run, text, size, ACCENT, True)
    run.hyperlink.address = url
    run.font.underline = True


def fill_background(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_footer(slide, index, total, session):
    add_text_box(
        slide,
        Inches(0.45),
        Inches(7.12),
        Inches(10.5),
        Inches(0.28),
        f"{index} / {total}   ·   {session}",
        11,
        MUTED,
    )


def blocks_from(slide_data):
    parser = SlideParser()
    parser.feed(slide_data.get("html") or "")
    blocks = parser.blocks
    if slide_data.get("caption"):
        blocks.append(("caption", slide_data["caption"]))
    return blocks


def render_blocks(slide, blocks, left, top, width, height, size=16):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    first = True
    for kind, text in blocks:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(6)
        p.level = 0
        if kind == "bullet":
            set_run(p.add_run(), "•  " + text, size, INK)
        elif kind == "heading":
            set_run(p.add_run(), text, size + 1, ACCENT, True)
        elif kind == "caption":
            set_run(p.add_run(), text, 11, MUTED)
        elif kind == "row":
            set_run(p.add_run(), text, size - 1, INK)
        else:
            set_run(p.add_run(), text, size, INK)
    return box


def build():
    slides = load_slides()
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    total = len(slides) + 1

    # Link slide first, so the trainer can open the live charts.
    link_slide = prs.slides.add_slide(blank)
    fill_background(link_slide, CREAM)
    add_text_box(link_slide, Inches(0.5), Inches(0.32), Inches(12), Inches(0.3), "LINKS", 13, ACCENT, True)
    add_text_box(link_slide, Inches(0.5), Inches(0.62), Inches(12), Inches(0.55), "Open these charts during the class", 30, INK, True)
    links = [
        ("EUR/USD", "https://www.tradingview.com/chart/?symbol=FX%3AEURUSD"),
        ("USD/JPY", "https://www.tradingview.com/chart/?symbol=FX%3AUSDJPY"),
        ("GBP/USD", "https://www.tradingview.com/chart/?symbol=FX%3AGBPUSD"),
        ("XAUUSD gold", "https://www.tradingview.com/chart/?symbol=OANDA%3AXAUUSD"),
        ("US Dollar Index", "https://www.tradingview.com/chart/?symbol=TVC%3ADXY"),
        ("FOMC calendar", "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
    ]
    box = link_slide.shapes.add_textbox(Inches(0.55), Inches(1.5), Inches(12), Inches(5.2))
    tf = box.text_frame
    tf.word_wrap = True
    for i, (label, url) in enumerate(links):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(12)
        set_run(p.add_run(), label + "   ", 20, INK, True)
        add_hyperlink(p, url, url, 16)
    add_footer(link_slide, 1, total, "Start")
    link_slide.notes_slide.notes_text_frame.text = (
        "Click each link to open the live TradingView chart. The later chart slides also contain the captured example and the same link."
    )

    for i, data in enumerate(slides, start=2):
        slide = prs.slides.add_slide(blank)
        fill_background(slide, CREAM)
        add_text_box(slide, Inches(0.45), Inches(0.22), Inches(12.2), Inches(0.28), (data.get("kicker") or data["session"]).upper(), 12, ACCENT, True)
        add_text_box(slide, Inches(0.45), Inches(0.48), Inches(12.3), Inches(0.7), data["title"], 28, INK, True)

        blocks = blocks_from(data)
        live = data.get("live")
        image = data.get("image") or DIAGRAMS.get(data["title"])
        if not image and live:
            image = LIVE_CHARTS.get((live["symbol"], str(live["interval"])))
        has_visual = bool(image)

        if image and image.startswith("charts/diagram-"):
            slide.shapes.add_picture(str(ROOT / image), Inches(0.7), Inches(1.35), Inches(11.9), Inches(5.4))
        elif has_visual:
            render_blocks(slide, blocks, Inches(0.45), Inches(1.25), Inches(5.3), Inches(5.5), 14)
            pic_path = ROOT / image
            slide.shapes.add_picture(str(pic_path), Inches(5.9), Inches(1.3), Inches(6.95), Inches(4.55))
            label, url = CHART_LINKS.get(image, (None, None))
            if live:
                symbol = live["symbol"]
                url = "https://www.tradingview.com/chart/?symbol=" + symbol.replace(":", "%3A")
                label = "Open live " + symbol
            if url:
                link_box = slide.shapes.add_textbox(Inches(5.9), Inches(5.95), Inches(6.9), Inches(0.4))
                p = link_box.text_frame.paragraphs[0]
                add_hyperlink(p, label, url, 14)
        elif live:
            render_blocks(slide, blocks, Inches(0.45), Inches(1.3), Inches(12.3), Inches(4.6), 18)
            symbol = live["symbol"]
            url = "https://www.tradingview.com/chart/?symbol=" + symbol.replace(":", "%3A")
            link_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.15), Inches(12), Inches(0.4))
            p = link_box.text_frame.paragraphs[0]
            add_hyperlink(p, "Open live chart: " + symbol, url, 16)
        else:
            render_blocks(slide, blocks, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.6), 16)

        add_footer(slide, i, total, data["session"])
        slide.notes_slide.notes_text_frame.text = data.get("notes") or ""

    prs.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
