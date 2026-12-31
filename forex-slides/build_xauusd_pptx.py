#!/usr/bin/env python3
"""XAUUSD-only forex class: every topic has a lesson slide and an example slide."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parent
CHARTS = ROOT / "xauusd"
OUT = ROOT / "Forex-Training.pptx"

NAVY = RGBColor(0x14, 0x20, 0x2B)
INK = RGBColor(0x1B, 0x24, 0x30)
MUTED = RGBColor(0x5E, 0x67, 0x62)
GOLD = RGBColor(0x8A, 0x62, 0x1E)
CREAM = RGBColor(0xF6, 0xF3, 0xEC)
WHITE = RGBColor(0xFF, 0xFC, 0xF7)
CARD = RGBColor(0xFF, 0xFC, 0xF7)
LINE = RGBColor(0xE4, 0xDC, 0xCE)
GREEN = RGBColor(0x0F, 0x6E, 0x56)
FONT = "Liberation Sans"
TV = "https://www.tradingview.com/chart/?symbol=OANDA%3AXAUUSD"


def set_run(run, text, size, color, bold=False):
    run.text = text
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = FONT
    rpr = run._r.get_or_add_rPr()
    latin = rpr.find(qn("a:latin"))
    if latin is None:
        latin = rpr.makeelement(qn("a:latin"), {})
        rpr.append(latin)
    latin.set("typeface", FONT)


def add_text(slide, l, t, w, h, text, size, color, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    shape = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.margin_left = Emu(0)
    tf.margin_right = Emu(0)
    tf.margin_top = Emu(0)
    tf.margin_bottom = Emu(0)
    try:
        tf._txBody.bodyPr.set("anchor", {MSO_ANCHOR.TOP: "t", MSO_ANCHOR.MIDDLE: "ctr", MSO_ANCHOR.BOTTOM: "b"}[anchor])
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = align
    set_run(p.add_run(), text, size, color, bold)
    return shape


def add_lines(slide, l, t, w, h, lines, size, color, bold=False, spacing=6):
    shape = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Emu(0)
    tf.margin_right = Emu(0)
    tf.margin_top = Emu(0)
    tf.margin_bottom = Emu(0)
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(spacing)
        set_run(p.add_run(), line, size, color, bold)
    return shape


def rect(slide, l, t, w, h, color, line=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(l), Inches(t), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(1)
    return shape


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        self.blank = self.prs.slide_layouts[6]
        self.slides = []

    def new(self, dark=False):
        slide = self.prs.slides.add_slide(self.blank)
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = NAVY if dark else CREAM
        self.slides.append(slide)
        return slide


def header(slide, kicker, title):
    rect(slide, 0, 0, 13.333, 1.05, NAVY)
    rect(slide, 0, 1.05, 13.333, 0.06, GOLD)
    add_text(slide, 0.42, 0.12, 10.5, 0.28, kicker, 12, GOLD, True)
    add_text(slide, 0.42, 0.40, 12.4, 0.52, title, 26, WHITE, True)


def footer(slide, n, total, label, dark=False):
    tone = RGBColor(0xC8, 0xBE, 0xAE) if dark else MUTED
    add_text(slide, 0.42, 7.16, 9.5, 0.26, f"{n}   /   {total}      {label}", 12, tone)
    add_text(slide, 10.2, 7.16, 2.7, 0.26, "XAUUSD only", 12, GOLD, True, PP_ALIGN.RIGHT)


def title_slide(deck):
    s = deck.new(dark=True)
    rect(s, 0, 0, 0.16, 7.5, GOLD)
    add_text(s, 0.7, 1.7, 11.5, 0.35, "FOREX CLASS  ·  GOLD ONLY", 14, GOLD, True)
    add_text(s, 0.7, 2.15, 12, 1.6, "XAUUSD from the first quote\nto a complete study process", 36, WHITE, True)
    add_text(
        s,
        0.7,
        4.15,
        11.2,
        1.1,
        "Every topic has a lesson slide and an example slide.\nCharts are OANDA gold versus the US dollar, captured 31 December 2026.",
        18,
        RGBColor(0xE4, 0xD7, 0xBE),
    )
    notes(s, "Teach in order. Do not skip the quote, the spread, and the size calculation.")


def link_slide(deck):
    s = deck.new()
    header(s, "START", "Open the live gold chart")
    add_text(s, 0.5, 1.4, 12, 0.4, "Use this chart during the class. The example slides use the captured charts.", 18, INK)
    box = s.shapes.add_textbox(Inches(0.5), Inches(2.05), Inches(12), Inches(0.45))
    p = box.text_frame.paragraphs[0]
    run = p.add_run()
    set_run(run, TV, 18, GREEN, True)
    run.hyperlink.address = TV
    run.font.underline = True
    cards = [
        ("Symbol", "XAUUSD. One troy ounce of gold, priced in US dollars."),
        ("This class", "Every chart, calculation, and example uses gold only."),
        ("Rule", "A marked example is a study case. It is not a trade call."),
    ]
    for i, (title, body) in enumerate(cards):
        x = 0.45 + i * 4.2
        rect(s, x, 3.0, 3.95, 2.5, CARD, LINE)
        rect(s, x, 3.0, 0.08, 2.5, GOLD)
        add_text(s, x + 0.28, 3.25, 3.5, 0.4, title, 18, GOLD, True)
        add_text(s, x + 0.28, 3.8, 3.5, 1.4, body, 16, INK)
    notes(s, "Open the live chart beside the slides.")


def map_slide(deck):
    s = deck.new()
    header(s, "START", "How the class is organised")
    parts = [
        ("1", "The gold quote", "Price, spread, dollar move, lots"),
        ("2", "Size and risk", "Orders, margin, position size"),
        ("3", "Chart reading", "Candles, swings, support, demand"),
        ("4", "Structure", "BOS, CHoCH, liquidity, sweeps"),
        ("5", "Blocks and time", "Order block, gap, breaker, checklist"),
    ]
    for i, (num, title, body) in enumerate(parts):
        y = 1.4 + i * 1.05
        rect(s, 0.45, y, 12.4, 0.92, CARD, LINE)
        rect(s, 0.45, y, 0.9, 0.92, NAVY)
        add_text(s, 0.45, y + 0.24, 0.9, 0.45, num, 22, WHITE, True, PP_ALIGN.CENTER)
        add_text(s, 1.6, y + 0.12, 10.8, 0.36, title, 18, INK, True)
        add_text(s, 1.6, y + 0.48, 10.8, 0.32, body, 15, MUTED)
    notes(s, "Tell the class that each lesson is followed by an XAUUSD example.")


def section_slide(deck, kicker, title, line):
    s = deck.new(dark=True)
    rect(s, 0, 0, 0.16, 7.5, GOLD)
    add_text(s, 0.7, 2.35, 11.5, 0.35, kicker, 14, GOLD, True)
    add_text(s, 0.7, 2.85, 12, 1.0, title, 36, WHITE, True)
    add_text(s, 0.7, 4.15, 11.2, 0.8, line, 18, RGBColor(0xE4, 0xD7, 0xBE))
    notes(s, line)


def lesson_slide(deck, topic):
    s = deck.new()
    header(s, f"LESSON  ·  {topic['part']}", topic["lesson"])
    add_text(s, 0.45, 1.28, 12.4, 0.34, "Learn the rule first. The next slide applies it to XAUUSD.", 15, MUTED)
    for i, (title, body) in enumerate(topic["rules"]):
        y = 1.68 + i * 1.28
        rect(s, 0.42, y, 12.48, 1.16, CARD, LINE)
        rect(s, 0.42, y, 0.78, 1.16, NAVY)
        add_text(s, 0.42, y + 0.34, 0.78, 0.46, str(i + 1), 22, WHITE, True, PP_ALIGN.CENTER)
        add_text(s, 1.42, y + 0.16, 11.2, 0.36, title, 18, GOLD, True)
        add_text(s, 1.42, y + 0.56, 11.2, 0.46, body, 16, INK)
    notes(s, topic["note"])


def example_slide(deck, topic):
    s = deck.new()
    header(s, f"EXAMPLE  ·  {topic['part']}", topic["example"])
    chart = CHARTS / topic["chart"]
    s.shapes.add_picture(str(chart), Inches(0.28), Inches(1.28), Inches(8.55), Inches(5.72))
    rect(s, 9.0, 1.28, 4.02, 5.72, CARD, LINE)
    add_text(s, 9.2, 1.42, 3.65, 0.42, topic["chart_label"], 12, GOLD, True)
    add_text(s, 9.2, 1.86, 3.65, 0.28, "Worked example", 14, INK, True)
    add_lines(s, 9.2, 2.22, 3.65, 3.35, topic["steps"], 13, INK, spacing=7)
    rect(s, 9.2, 5.68, 3.62, 1.12, RGBColor(0xF3, 0xEB, 0xD8))
    add_text(s, 9.35, 5.78, 3.35, 0.24, "Class note", 11, GOLD, True)
    add_text(s, 9.35, 6.04, 3.35, 0.66, topic["stop"], 12, INK)
    notes(s, topic["note"])


def close_slide(deck, kicker, title, lines):
    s = deck.new()
    header(s, kicker, title)
    for i, line in enumerate(lines):
        y = 1.4 + i * 0.85
        rect(s, 0.45, y, 12.4, 0.72, CARD, LINE)
        add_text(s, 0.7, y + 0.18, 11.9, 0.4, line, 16, INK)
    notes(s, title)


TOPICS = [
    {
        "part": "PART 1  ·  THE QUOTE",
        "lesson": "XAUUSD is gold priced in dollars",
        "rules": [
            ("What the symbol means", "XAUUSD is the dollar price of one troy ounce of gold."),
            ("If the price rises", "Gold became more expensive in dollars."),
            ("If the price falls", "Gold became cheaper in dollars."),
            ("Buy and sell", "A buy gains if gold rises. A sell gains if gold falls."),
        ],
        "example": "Read the daily gold chart",
        "chart": "ex-quote.png",
        "chart_label": "XAUUSD DAILY  ·  31 DEC 2026",
        "steps": [
            "1. Last price: 3,575.480.",
            "2. The right axis is dollars per ounce.",
            "3. May traded near 4,800.",
            "4. Late August traded near 4,700.",
            "5. The path into late December is a decline.",
        ],
        "stop": "Study note: one chart, one market. Do not switch symbols in this class.",
        "note": "Ask the class to point to the last price and the axis.",
    },
    {
        "part": "PART 1  ·  THE QUOTE",
        "lesson": "Bid, ask, and the spread",
        "rules": [
            ("Bid", "The sell quote. This is the price at which you can sell."),
            ("Ask", "The buy quote. This is the price at which you can buy."),
            ("Spread", "Ask minus bid. It is the first cost of the trade."),
            ("Where a trade closes", "A buy closes at the bid. A sell closes at the ask."),
        ],
        "example": "Calculate the spread on gold",
        "chart": "ex-spread.png",
        "chart_label": "XAUUSD DAILY QUOTE",
        "steps": [
            "1. Buy quote: 3,575.750.",
            "2. Sell quote: 3,575.530.",
            "3. Spread = 3,575.750 − 3,575.530.",
            "4. Spread = 0.220 dollars.",
            "5. A new buy starts 0.22 behind.",
        ],
        "stop": "Always read the live quote. Later captures in this deck show a different spread.",
        "note": "Have the class subtract the two quotes before you show 0.220.",
    },
    {
        "part": "PART 1  ·  THE QUOTE",
        "lesson": "Gold moves in dollars",
        "rules": [
            ("One dollar", "A move from 3,575 to 3,576 is 1 dollar."),
            ("Ten dollars", "A move from 3,575 to 3,585 is 10 dollars."),
            ("Do not reuse a pip shortcut", "Gold is measured in dollars and cents, not in 0.0001 currency pips."),
            ("Money result", "Profit or loss = dollar move × ounces in the position."),
        ],
        "example": "Measure the 31 December range",
        "chart": "ex-range.png",
        "chart_label": "XAUUSD 1-HOUR",
        "steps": [
            "1. Day high: 3,594.110.",
            "2. Day low: 3,509.155.",
            "3. High minus low = 84.955 dollars.",
            "4. Last hour close: 3,575.505.",
            "5. An 8-dollar stop sits inside this day.",
        ],
        "stop": "Size must respect a day that can travel about 85 dollars.",
        "note": "Students compute 3594.110 − 3509.155.",
    },
    {
        "part": "PART 1  ·  THE QUOTE",
        "lesson": "Lots and ounces",
        "rules": [
            ("Class contract", "In this class, 1.00 lot = 100 ounces."),
            ("Smaller sizes", "0.10 lot = 10 ounces. 0.01 lot = 1 ounce."),
            ("One dollar on 1.00 lot", "A 1-dollar gold move is 100 dollars."),
            ("Check the broker", "If the gold contract is not 100 ounces, replace these numbers."),
        ],
        "example": "Turn the day’s gold move into money",
        "chart": "ex-lots.png",
        "chart_label": "XAUUSD 1-HOUR",
        "steps": [
            "1. Low to high is about 85 dollars.",
            "2. 1.00 lot: 85 × 100 = 8,500 dollars.",
            "3. 0.10 lot: 85 × 10 = 850 dollars.",
            "4. 0.01 lot: 85 × 1 = 85 dollars.",
            "5. Same chart. Size decides the money.",
        ],
        "stop": "This is arithmetic on the day’s range. It is not a trade result.",
        "note": "Drill 0.10 lot and a 6-dollar move: 60 dollars.",
    },
    {
        "part": "PART 2  ·  SIZE AND RISK",
        "lesson": "Sessions on gold",
        "rules": [
            ("Weekday market", "Gold trades through the weekday, with quieter and busier hours."),
            ("London and New York", "These hours usually bring more gold volume."),
            ("Class windows", "London study: 2:00–5:00 a.m. New York. New York morning: 8:30–11:00 a.m."),
            ("Event clock", "The FOMC statement is usually 2:00 p.m. New York time."),
        ],
        "example": "Mark one day on the 15-minute chart",
        "chart": "ex-session.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "steps": [
            "1. The chart runs from 30 Dec into 31 Dec.",
            "2. Price traded down to 3,509.",
            "3. On 31 Dec it rallied to 3,594.",
            "4. The last area is a pullback near 3,574.",
            "5. Mark the window high and low first.",
        ],
        "stop": "Do not chase the first break of a session high.",
        "note": "Convert 8:30 a.m. New York into the students’ own time zone.",
    },
    {
        "part": "PART 2  ·  SIZE AND RISK",
        "lesson": "Four orders, then the stop",
        "rules": [
            ("Market order", "Fill now. The fill can slip."),
            ("Buy limit", "Buy only at your price or lower. It may never fill."),
            ("Sell stop", "Becomes active when price trades down to the stop."),
            ("Stop and target", "The stop closes a losing trade. The target closes a winning trade."),
        ],
        "example": "Place invalidation beyond the daily low",
        "chart": "ex-orders.png",
        "chart_label": "XAUUSD DAILY",
        "steps": [
            "1. Daily low on the capture: 3,509.155.",
            "2. A long study is wrong below that low.",
            "3. Example entry: 3,575.",
            "4. Example stop: 3,505.",
            "5. Stop distance: 70 dollars.",
        ],
        "stop": "On 0.01 lot, a 70-dollar stop risks about 70 dollars, before spread.",
        "note": "The low is an example location, not a recommended order.",
    },
    {
        "part": "PART 2  ·  SIZE AND RISK",
        "lesson": "Leverage and margin",
        "rules": [
            ("Notional value", "Ounces × gold price."),
            ("Margin", "Notional ÷ leverage."),
            ("What leverage changes", "It changes the cash locked as margin."),
            ("What it does not change", "Profit and loss still depend on ounces and the dollar move."),
        ],
        "example": "Margin on 0.10 lot of gold",
        "chart": "ex-margin.png",
        "chart_label": "XAUUSD DAILY QUOTE",
        "steps": [
            "1. Buy quote: 3,575.750.",
            "2. 0.10 lot = 10 ounces.",
            "3. Notional = 10 × 3,575.750 = 35,757.50.",
            "4. At 1:20, margin ≈ 1,787.88.",
            "5. At 1:100, margin ≈ 357.58.",
        ],
        "stop": "A 10-dollar move is 100 dollars on 0.10 lot at either leverage.",
        "note": "Teach the formula, then the account’s real leverage cap.",
    },
    {
        "part": "PART 2  ·  SIZE AND RISK",
        "lesson": "Size the position from the stop",
        "rules": [
            ("First", "Choose invalidation on the chart."),
            ("Second", "Measure the stop in dollars."),
            ("Third", "Choose the money the account may lose."),
            ("Formula", "Ounces = money at risk ÷ stop distance in dollars."),
        ],
        "example": "Risk 20 dollars with an 8-dollar stop",
        "chart": "ex-size.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "steps": [
            "1. Demo account: 2,000 dollars.",
            "2. Drill risk: 1 percent = 20 dollars.",
            "3. Chart marks 3,574 and an 8-dollar stop near 3,566.",
            "4. Ounces = 20 ÷ 8 = 2.5.",
            "5. 0.02 lot risks about 16 dollars. 0.03 lot risks about 24.",
        ],
        "stop": "Class size: 0.02 lot. If the minimum size is larger, skip the trade.",
        "note": "Never choose the lot first and the stop afterward.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Read a candle",
        "rules": [
            ("Four prices", "Open, high, low, and close for one interval."),
            ("Body", "The distance from open to close."),
            ("Wick", "The high or low beyond the body."),
            ("Timeframe", "A 15-minute candle and a daily candle are different auctions."),
        ],
        "example": "Read the current 1-hour gold candle",
        "chart": "ex-candle.png",
        "chart_label": "XAUUSD 1-HOUR  ·  15:50 UTC",
        "steps": [
            "1. Open: 3,580.550.",
            "2. High: 3,594.110.",
            "3. Low: 3,573.275.",
            "4. Close: 3,575.505.",
            "5. Close is below the open, so this hour is red.",
        ],
        "stop": "One red hour does not decide the daily trend.",
        "note": "Students say open, high, low, and close without looking back.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Use more than one timeframe",
        "rules": [
            ("Daily", "Sets the larger direction."),
            ("4-hour", "Shows the swing the daily candle hides."),
            ("1-hour", "Shows the pullback and the return."),
            ("15-minute", "Shows the entry study. It does not overrule the daily chart."),
        ],
        "example": "The daily decline around the recovery day",
        "chart": "ex-timeframe.png",
        "chart_label": "XAUUSD DAILY",
        "steps": [
            "1. From September, the daily path is down.",
            "2. December bounced, then fell again.",
            "3. 31 December is a green daily candle.",
            "4. The close is 3,575.480, up 48.845.",
            "5. One green day has not reversed the daily decline.",
        ],
        "stop": "Name the timeframe every time you name the trend.",
        "note": "Show the daily chart first, then the 4-hour chart.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Mark swing highs and swing lows",
        "rules": [
            ("Swing high", "A high with lower highs on both sides."),
            ("Swing low", "A low with higher lows on both sides."),
            ("Mark first", "Draw the swing before naming a strategy."),
            ("Invalid mark", "If the neighbours are not clear, do not force the swing."),
        ],
        "example": "Two swings on the 4-hour gold chart",
        "chart": "ex-swings.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Spike swing high: near 3,854.",
            "2. That high has lower highs after it.",
            "3. Late swing low: near 3,509.",
            "4. That low has higher prices after the bounce.",
            "5. These two swings frame the current study.",
        ],
        "stop": "A swing is a mark. It is not an entry.",
        "note": "Students mark three swing highs on the live 4-hour chart.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Trend and range",
        "rules": [
            ("Uptrend", "Higher highs and higher lows."),
            ("Downtrend", "Lower highs and lower lows."),
            ("Range", "Price rotates between a ceiling and a floor."),
            ("Timeframe", "The 15-minute trend can differ from the 4-hour trend."),
        ],
        "example": "Lower highs on the 4-hour chart",
        "chart": "ex-trend.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Spike high near 3,854.",
            "2. Later high near 3,719.",
            "3. Later high near 3,662.",
            "4. Bounce high at 3,594.",
            "5. Late low near 3,509.",
        ],
        "stop": "The downtrend label fails if price closes above the last lower high.",
        "note": "Do not call the last bounce a new uptrend yet.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Support and resistance",
        "rules": [
            ("Support", "A zone where buying recently stopped a decline."),
            ("Resistance", "A zone where selling recently stopped a rise."),
            ("Draw a zone", "Use an area, not a single tick."),
            ("Role flip", "Broken support can act as resistance. Broken resistance can act as support."),
        ],
        "example": "3,600 and 3,516 as study zones",
        "chart": "ex-sr.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Price reacted more than once near 3,600.",
            "2. After the break, 3,600 is a resistance study.",
            "3. The late decline reached about 3,509–3,516.",
            "4. That area is the support study.",
            "5. Last price near 3,576 sits between them.",
        ],
        "stop": "Resistance fails on a close above 3,600. Support fails on a close below 3,509.",
        "note": "Recheck both zones on the live chart.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Break and retest",
        "rules": [
            ("Break", "A candle closes through the zone."),
            ("Retest", "Price returns to the broken zone from the other side."),
            ("Hold", "The old support is studied as resistance, or the reverse."),
            ("No retest yet", "If price has not returned, there is no retest study."),
        ],
        "example": "3,600 broke. The retest has not happened.",
        "chart": "ex-retest.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Price traded below the 3,600 area.",
            "2. The bounce reached about 3,576.",
            "3. 3,576 is still below 3,600.",
            "4. Price has not returned to the broken zone.",
            "5. The retest example is still waiting.",
        ],
        "stop": "Do not invent a retest that the chart has not printed.",
        "note": "A clean no is a correct classroom answer.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Supply and demand",
        "rules": [
            ("Find the departure", "Look for a fast move away from a small base."),
            ("Demand", "The base before a rally."),
            ("Supply", "The base before a drop."),
            ("Fresh zone", "The first return is the study. A zone already traded through is weaker."),
        ],
        "example": "A fast drop is not yet a demand zone",
        "chart": "ex-supply.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Gold spiked near 3,854, then fell fast.",
            "2. That drop is displacement.",
            "3. Demand is the base before a later rally.",
            "4. Inspect the pause before the bounce from 3,509.",
            "5. If the base is unclear, write: no clean zone.",
        ],
        "stop": "A demand idea fails on a close below the base.",
        "note": "Do not mark every red candle as supply.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "What moves gold",
        "rules": [
            ("Dollar price", "Gold is quoted in dollars. A stronger dollar often weighs on XAUUSD."),
            ("Real yield", "Gold pays no interest. A higher real yield raises the cost of holding it."),
            ("Risk events", "A safety bid can lift gold even when yields are moving."),
            ("Chart first", "The gold chart shows the result. It does not name the cause by itself."),
        ],
        "example": "A recovery day inside a larger decline",
        "chart": "ex-drivers.png",
        "chart_label": "XAUUSD DAILY",
        "steps": [
            "1. 31 Dec open: 3,523.980.",
            "2. Low: 3,509.155. High: 3,594.110.",
            "3. Last: 3,575.480, up 48.845.",
            "4. The larger chart is still a decline.",
            "5. The chart does not say which cause led the day.",
        ],
        "stop": "Do not upgrade a one-day rise into a buy signal.",
        "note": "Keep this slide on the gold chart. Dollar and yields are context.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Market structure",
        "rules": [
            ("Bullish structure", "Higher highs and higher lows."),
            ("Bearish structure", "Lower highs and lower lows."),
            ("One timeframe", "Mark structure on the chart you are studying."),
            ("Close", "This class uses the candle close, not the wick alone."),
        ],
        "example": "Bearish structure on the 4-hour chart",
        "chart": "ex-structure.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. After the spike, highs stepped down.",
            "2. One lower high is near 3,719.",
            "3. A later lower high is near 3,662.",
            "4. The late low is near 3,509.",
            "5. That is bearish structure on this timeframe.",
        ],
        "stop": "Structure changes only after the rules on the next slides are met.",
        "note": "Students label HH, HL, LH, or LL on the live chart.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Break of structure",
        "rules": [
            ("Downtrend break", "A candle closes below the last swing low."),
            ("Uptrend break", "A candle closes above the last swing high."),
            ("Wick only", "A wick through the swing, with a close back inside, is not a break."),
            ("After the break", "Study the pullback. Do not chase the breakout candle."),
        ],
        "example": "A 4-hour break toward 3,509",
        "chart": "ex-bos.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Find the swing low before the late drop.",
            "2. The later low printed near 3,509.",
            "3. A break needs a close below the prior low.",
            "4. A wick below, with a close back above, is not a break.",
            "5. After a confirmed break, study the pullback.",
        ],
        "stop": "If the close did not clear the prior low, do not call it a break.",
        "note": "Students identify the prior swing low before using the word break.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Change of character",
        "rules": [
            ("In a downtrend", "The first close above the last lower high."),
            ("In an uptrend", "The first close below the last higher low."),
            ("What it is", "A warning that the trend may be changing."),
            ("Limit", "A confirmed new trend needs more than this warning."),
        ],
        "example": "The 1-hour bounce is only a candidate",
        "chart": "ex-choch.png",
        "chart_label": "XAUUSD 1-HOUR",
        "steps": [
            "1. Price fell to 3,509.5.",
            "2. The rally then reached 3,594.",
            "3. Check the last lower high, near 3,579.",
            "4. A close above that high is the warning.",
            "5. The 4-hour downtrend is a separate chart.",
        ],
        "stop": "If no candle closed above the lower high, there is no change of character.",
        "note": "Do not pre-label the bounce as a reversal.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Market structure shift",
        "rules": [
            ("More than a warning", "A shift needs a liquidity sweep and a fast displacement."),
            ("Sweep", "Price trades through an old low or high."),
            ("Displacement", "A fast candle leaves that area."),
            ("Then structure", "Price also closes through the swing that defined the old direction."),
        ],
        "example": "Sweep, then displacement, on the 1-hour chart",
        "chart": "ex-mss.png",
        "chart_label": "XAUUSD 1-HOUR",
        "steps": [
            "1. Prior lows sat near 3,517.",
            "2. A wick traded through to 3,509.5.",
            "3. The next candles displaced up to 3,569.",
            "4. Then check the close above the last lower high.",
            "5. All three pieces are required.",
        ],
        "stop": "A sweep without displacement and a structure close is not a shift.",
        "note": "Walk the three checks in order.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Buy-side and sell-side liquidity",
        "rules": [
            ("Buy-side", "Liquidity above an old high: buy stops and breakout orders."),
            ("Sell-side", "Liquidity below an old low: sell stops."),
            ("Where to mark", "Obvious highs, lows, and round numbers."),
            ("Inference", "Stops are not printed on the chart. The pool is a study mark."),
        ],
        "example": "Two pools on the 15-minute chart",
        "chart": "ex-liquidity.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "steps": [
            "1. Buy-side sits above 3,594.",
            "2. Sell-side sits below 3,509.",
            "3. Last price on this capture: 3,574.",
            "4. 3,574 is closer to 3,594 than to 3,509.",
            "5. Closer is a map, not a prediction.",
        ],
        "stop": "Do not say a bank must hunt one student’s stop.",
        "note": "Students mark both pools on the live 15-minute chart.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Equal highs and equal lows",
        "rules": [
            ("Equal highs", "Two or more swing highs at nearly the same price."),
            ("Equal lows", "Two or more swing lows at nearly the same price."),
            ("Why they matter", "Stops cluster beyond the equal level."),
            ("If they are not equal", "Mark two separate swings. Do not use the label."),
        ],
        "example": "Compare the late lows before calling them equal",
        "chart": "ex-eql.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "steps": [
            "1. Look at the two late declines.",
            "2. One low is near 3,514.",
            "3. The lowest wick is near 3,509.",
            "4. Those prices are close, but not the same.",
            "5. Measure both lows on the live chart before using EQL.",
        ],
        "stop": "If one low is clearly lower, they are not equal lows.",
        "note": "This example trains the check, not a forced label.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Sweep and inducement",
        "rules": [
            ("Sweep", "Price trades through a high or low and closes back inside."),
            ("Accepted break", "Price closes beyond the level and stays there."),
            ("Inducement", "An obvious minor high or low that draws orders before the real move."),
            ("Wait", "The close back inside is part of the sweep. The wick alone is not enough."),
        ],
        "example": "A wick through 3,517 to 3,509.5",
        "chart": "ex-sweep.png",
        "chart_label": "XAUUSD 1-HOUR",
        "steps": [
            "1. Prior lows sat near 3,517.",
            "2. The next candle wicked to 3,509.5.",
            "3. That candle then closed back above the prior lows.",
            "4. Price later rallied toward 3,569.",
            "5. The wick took sell-side liquidity. The close decided the sweep.",
        ],
        "stop": "If price had closed and stayed below 3,509, the study would be a break, not a sweep.",
        "note": "Students must see both the trade through the low and the close back above it.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Order block",
        "rules": [
            ("Find displacement", "A fast move that also breaks structure."),
            ("Bullish block", "The last down candle before that bullish displacement."),
            ("Zone", "This class draws the candle high to the candle low."),
            ("Invalidation", "A bullish block fails on a close below its low."),
        ],
        "example": "The last red 1-hour candle before the rally",
        "chart": "ex-ob.png",
        "chart_label": "XAUUSD 1-HOUR",
        "steps": [
            "1. Last red candle high: 3,525.7.",
            "2. That candle low: 3,517.6.",
            "3. Displacement high: 3,569.4.",
            "4. Later price traded near 3,550.",
            "5. Price has not returned into 3,517.6–3,525.7.",
        ],
        "stop": "The block is invalid on a close below 3,517.6.",
        "note": "Walk three questions: displacement, structure, last opposite candle.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Mitigation",
        "rules": [
            ("Meaning", "Price returns to an order block and trades into it."),
            ("Study", "The return is the moment to judge whether the block holds."),
            ("No return", "If price has not come back, there is no mitigation yet."),
            ("Failure", "A close through the far side means the block did not hold."),
        ],
        "example": "The pullback stopped above the block",
        "chart": "ex-mitigation.png",
        "chart_label": "XAUUSD 1-HOUR",
        "steps": [
            "1. Block high: 3,525.7.",
            "2. Pullback low: about 3,550.6.",
            "3. 3,550.6 is above 3,525.7.",
            "4. Price did not trade back into the block.",
            "5. Mitigation has not happened on this capture.",
        ],
        "stop": "Do not call a pullback a mitigation until price enters the zone.",
        "note": "The correct answer on this chart is: not yet.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Breaker block",
        "rules": [
            ("Start", "An order block that later fails."),
            ("Failure", "A sweep and a structure break the other way."),
            ("Flip", "A failed bullish block becomes a bearish breaker."),
            ("Return", "Wait for price to come back to the failed zone from the other side."),
        ],
        "example": "A break of 3,600 is not yet a breaker",
        "chart": "ex-breaker.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Price fell through the 3,600 area.",
            "2. A breaker needs a failed order block first.",
            "3. Then a sweep and a structure break the other way.",
            "4. Then a return to the failed zone.",
            "5. Those steps are not complete on this capture.",
        ],
        "stop": "If the steps are missing, the answer is: no breaker yet.",
        "note": "Praise the class when they refuse a false label.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Fair value gap",
        "rules": [
            ("Three candles", "Use a fast move."),
            ("Bullish gap", "Candle 1 high and candle 3 low do not overlap."),
            ("Midpoint", "Consequent encroachment is the 50 percent level of the gap."),
            ("Invalidation", "A close through the far side of the gap."),
        ],
        "example": "A 1-hour gap from 3,536.6 to 3,561.5",
        "chart": "ex-fvg.png",
        "chart_label": "XAUUSD 1-HOUR",
        "steps": [
            "1. Candle 1 high: 3,536.6.",
            "2. Candle 3 low: 3,561.5.",
            "3. Gap size: 24.9 dollars.",
            "4. Midpoint: 3,549.",
            "5. Later pullback: about 3,550.6, inside the gap.",
        ],
        "stop": "The gap fails on a close below 3,536.6.",
        "note": "If the wicks overlap, there is no gap.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Premium, discount, and OTE",
        "rules": [
            ("Dealing range", "Anchor a swing low and a swing high."),
            ("Equilibrium", "The 50 percent midpoint."),
            ("Discount and premium", "Discount is the lower half. Premium is the upper half."),
            ("OTE", "The 61.8 to 79 percent retracement of the impulse leg."),
        ],
        "example": "Measure a 4-hour range on gold",
        "chart": "ex-ote.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Teaching anchor high: 3,650.",
            "2. Anchor low: 3,509.",
            "3. Range = 141 dollars.",
            "4. Midpoint = 3,509 + 70.5 = 3,579.5.",
            "5. Last price near 3,576 is just under equilibrium.",
        ],
        "stop": "If the class picks a different swing high, recalculate. The anchor changes the answer.",
        "note": "Students compute the midpoint themselves.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Kill zones",
        "rules": [
            ("London", "2:00 to 5:00 a.m. New York time."),
            ("New York morning", "8:30 to 11:00 a.m. New York time."),
            ("Why a window", "This class studies gold only inside the written window."),
            ("Outside the window", "The same pattern is not this course’s setup."),
        ],
        "example": "High, low, and pullback on the 15-minute chart",
        "chart": "ex-killzone.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "steps": [
            "1. Mark the high of the window: 3,594.",
            "2. Mark the prior low: 3,509.",
            "3. The later pullback traded near 3,550.",
            "4. Convert the window to local time before class.",
            "5. A move outside the window is observation only.",
        ],
        "stop": "No window, no study entry.",
        "note": "Have students convert the New York window before the example.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Power of three",
        "rules": [
            ("Accumulation", "Price holds near the open and builds a range."),
            ("Manipulation", "Price runs one side of that range."),
            ("Distribution", "Price expands the other way."),
            ("Absent profile", "Some days trend from the open. The profile is allowed to be missing."),
        ],
        "example": "31 December opened, dipped, then recovered",
        "chart": "ex-amd.png",
        "chart_label": "XAUUSD DAILY",
        "steps": [
            "1. Open: 3,523.980.",
            "2. Low: 3,509.155, below the open.",
            "3. High: 3,594.110.",
            "4. Last: 3,575.480.",
            "5. The dip and recovery can be studied only with a prior bullish bias.",
        ],
        "stop": "Without a bias written before the dip, this is just a wide recovery day.",
        "note": "Bias comes before the profile.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Judas swing and turtle soup",
        "rules": [
            ("Judas swing", "The first move runs the wrong side of the open, then reverses."),
            ("Turtle soup", "Price breaks an old high or low, fails, and closes back inside."),
            ("Shared idea", "The first break is treated as a trap until the close confirms it."),
            ("Need the level", "Write the open, or the old high or low, before the session."),
        ],
        "example": "The dip under the open, then the rally",
        "chart": "ex-judas.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "steps": [
            "1. Daily open: 3,523.980.",
            "2. Early trade reached 3,509.",
            "3. That dip ran below the open.",
            "4. Price later expanded to 3,594.",
            "5. The study needs the open marked before the dip.",
        ],
        "stop": "If price had stayed below the open, the Judas idea would have failed.",
        "note": "Show the open first, then the dip, then the expansion.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Silver Bullet",
        "rules": [
            ("Time box", "A short window inside the New York morning or afternoon."),
            ("The setup", "A liquidity run, then a fair value gap in the new direction."),
            ("Entry study", "The return into that gap, inside the time box."),
            ("Missed window", "If the gap forms outside the window, it is not this model."),
        ],
        "example": "A 15-minute gap that price came back to",
        "chart": "ex-silver.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "steps": [
            "1. Gap top: 3,579.6.",
            "2. Gap bottom: 3,572.6.",
            "3. Gap size: 7.0 dollars.",
            "4. Later price returned near 3,574.",
            "5. Check the clock. The gap counts only inside the written window.",
        ],
        "stop": "The gap fails on a close below 3,572.6.",
        "note": "Time first, then the gap, then the return.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "One checklist for XAUUSD",
        "rules": [
            ("Bias", "Long, short, or neutral, with the reason."),
            ("Draw", "The liquidity pool price is travelling toward."),
            ("Zone", "One zone only, with high, low, and invalidation."),
            ("Size", "Ounces from money at risk and stop distance."),
        ],
        "example": "Fill the checklist from the 4-hour chart",
        "chart": "ex-checklist.png",
        "chart_label": "XAUUSD 4-HOUR",
        "steps": [
            "1. Bias: lower highs after the spike.",
            "2. Late low: 3,509. Last area: 3,576.",
            "3. The class must write the nearer pool.",
            "4. Zone: none, until one block or gap passes the rules.",
            "5. Decision on this capture: observe.",
        ],
        "stop": "A blank line means no study entry.",
        "note": "End on a no-trade example. Completing the checklist matters more than finding a setup.",
    },
]


def build():
    deck = Deck()
    title_slide(deck)
    link_slide(deck)
    map_slide(deck)

    current_part = None
    part_lines = {
        "PART 1  ·  THE QUOTE": ("Part 1", "The gold quote", "Learn what the number means before naming a pattern."),
        "PART 2  ·  SIZE AND RISK": ("Part 2", "Size, orders, and risk", "A correct chart idea with the wrong size is still a failed trade."),
        "PART 3  ·  CHART READING": ("Part 3", "Reading the gold chart", "Mark the swing and the trend before any advanced name."),
        "PART 4  ·  STRUCTURE": ("Part 4", "Structure and liquidity", "Advanced names come after the swing is marked."),
        "PART 5  ·  BLOCKS AND TIME": ("Part 5", "Blocks, gaps, and time", "Define the zone, the return, the clock, and the invalidation."),
    }
    for topic in TOPICS:
        if topic["part"] != current_part:
            current_part = topic["part"]
            kicker, title, line = part_lines[current_part]
            section_slide(deck, kicker, title, line)
        lesson_slide(deck, topic)
        example_slide(deck, topic)

    close_slide(
        deck,
        "PRACTICE",
        "Homework on XAUUSD only",
        [
            "Ten daily swing maps, with the timeframe written on each.",
            "Five spread calculations from the live bid and ask.",
            "Five position-size calculations from a dollar stop.",
            "Five support or resistance zones, each with an invalidation.",
            "Five order-block and five gap checks, including the ones you reject.",
            "One filled checklist per day for five days. A no-trade day counts.",
        ],
    )
    close_slide(
        deck,
        "CLOSE",
        "What to keep",
        [
            "XAUUSD is the dollar price of one ounce of gold.",
            "Spread, ounces, and the dollar move decide the money.",
            "Mark the swing before the strategy name.",
            "Support, demand, and an order block can be one zone. Count the risk once.",
            "Every example in this deck can fail. The stop is part of the study.",
            "This deck is a lesson. It is not a signal and not a promise of profit.",
        ],
    )

    total = len(deck.slides)
    for i, slide in enumerate(deck.slides, start=1):
        dark = slide.background.fill.fore_color.rgb == NAVY
        footer(slide, i, total, "Forex class", dark=dark)
    deck.prs.save(OUT)
    print(OUT, total, "topics", len(TOPICS))


if __name__ == "__main__":
    build()
