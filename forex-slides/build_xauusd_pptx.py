#!/usr/bin/env python3
"""Version 2 of the XAUUSD class. Each topic teaches, then shows an example."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parent
CHARTS = ROOT / "xauusd"
OUT = ROOT / "Forex-Training-v2.pptx"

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
    add_text(s, 0.7, 1.55, 11.5, 0.35, "FOREX CLASS  ·  VERSION 2  ·  GOLD ONLY", 14, GOLD, True)
    add_text(s, 0.7, 2.05, 12, 1.7, "Learn XAUUSD\nfrom the first quote", 40, WHITE, True)
    add_text(
        s,
        0.7,
        4.15,
        11.4,
        1.3,
        "Each topic has three steps: understand the idea, study a gold chart, then answer a check.\nCharts are OANDA gold versus the US dollar, captured 31 December 2026.",
        18,
        RGBColor(0xE4, 0xD7, 0xBE),
    )
    notes(s, "This is version 2. Teach in order. Stay on XAUUSD for the whole class.")


def how_slide(deck):
    s = deck.new()
    header(s, "START  ·  VERSION 2", "How to study each topic")
    steps = [
        ("1", "Read the lesson", "Start with the plain-words box. Then read the three teaching points."),
        ("2", "Study the example", "The next slide uses one XAUUSD chart. Follow the walkthrough in order."),
        ("3", "Answer the check", "Say the answer out loud before you turn the page."),
        ("4", "Stay on gold", "Every price in this class is dollars per ounce of gold."),
    ]
    for i, (num, title, body) in enumerate(steps):
        y = 1.38 + i * 1.35
        rect(s, 0.45, y, 12.4, 1.2, CARD, LINE)
        rect(s, 0.45, y, 0.9, 1.2, NAVY)
        add_text(s, 0.45, y + 0.36, 0.9, 0.46, num, 24, WHITE, True, PP_ALIGN.CENTER)
        add_text(s, 1.6, y + 0.18, 10.9, 0.36, title, 20, GOLD, True)
        add_text(s, 1.6, y + 0.60, 10.9, 0.42, body, 16, INK)
    notes(s, "Tell students that a check they can answer is the sign they understood the topic.")


def link_slide(deck):
    s = deck.new()
    header(s, "START", "Open the live gold chart")
    add_text(s, 0.5, 1.35, 12.2, 0.4, "Keep this chart open. The example slides use the captured charts from the same market.", 17, INK)
    box = s.shapes.add_textbox(Inches(0.5), Inches(1.9), Inches(12.2), Inches(0.42))
    p = box.text_frame.paragraphs[0]
    run = p.add_run()
    set_run(run, TV, 18, GREEN, True)
    run.hyperlink.address = TV
    run.font.underline = True
    cards = [
        ("What you will see", "XAUUSD is one troy ounce of gold, priced in US dollars."),
        ("What the number means", "3,575 means gold costs 3,575 dollars for one ounce."),
        ("How to use the chart", "Point to the last price, the right axis, and the timeframe before any idea."),
    ]
    for i, (title, body) in enumerate(cards):
        x = 0.45 + i * 4.2
        rect(s, x, 2.7, 3.95, 3.5, CARD, LINE)
        rect(s, x, 2.7, 0.08, 3.5, GOLD)
        add_text(s, x + 0.28, 2.95, 3.5, 0.7, title, 18, GOLD, True)
        add_text(s, x + 0.28, 3.75, 3.5, 2.1, body, 16, INK)
    notes(s, "Open the live chart beside the slides. Ask students to read the last price.")


def map_slide(deck):
    s = deck.new()
    header(s, "START", "The class path, from first quote to checklist")
    parts = [
        ("1", "The gold quote", "Price, spread, dollar moves, and lots."),
        ("2", "Size and risk", "Sessions, orders, margin, and position size."),
        ("3", "Chart reading", "Candles, swings, trend, support, and demand."),
        ("4", "Structure", "Breaks, warnings, liquidity, and sweeps."),
        ("5", "Blocks and time", "Order blocks, gaps, clocks, and the checklist."),
    ]
    for i, (num, title, body) in enumerate(parts):
        y = 1.38 + i * 1.08
        rect(s, 0.45, y, 12.4, 0.96, CARD, LINE)
        rect(s, 0.45, y, 0.9, 0.96, NAVY)
        add_text(s, 0.45, y + 0.26, 0.9, 0.45, num, 22, WHITE, True, PP_ALIGN.CENTER)
        add_text(s, 1.6, y + 0.14, 10.8, 0.34, title, 18, INK, True)
        add_text(s, 1.6, y + 0.50, 10.8, 0.32, body, 15, MUTED)
    notes(s, "Tell the class that later names only make sense after the quote and the size math.")


def section_slide(deck, kicker, title, line):
    s = deck.new(dark=True)
    rect(s, 0, 0, 0.16, 7.5, GOLD)
    add_text(s, 0.7, 2.35, 11.5, 0.35, kicker, 14, GOLD, True)
    add_text(s, 0.7, 2.85, 12, 1.0, title, 36, WHITE, True)
    add_text(s, 0.7, 4.15, 11.2, 0.9, line, 18, RGBColor(0xE4, 0xD7, 0xBE))
    notes(s, line)


def lesson_slide(deck, topic):
    s = deck.new()
    header(s, f"LESSON  ·  {topic['part']}", topic["lesson"])
    rect(s, 0.42, 1.28, 12.48, 1.42, CARD, LINE)
    add_text(s, 0.62, 1.38, 12.1, 0.28, "In plain words", 13, GOLD, True)
    add_text(s, 0.62, 1.70, 12.1, 0.84, topic["plain"], 16, INK)
    for i, (title, body) in enumerate(topic["rules"]):
        y = 2.86 + i * 1.05
        rect(s, 0.42, y, 12.48, 0.96, CARD, LINE)
        rect(s, 0.42, y, 0.7, 0.96, NAVY)
        add_text(s, 0.42, y + 0.26, 0.7, 0.42, str(i + 1), 20, WHITE, True, PP_ALIGN.CENTER)
        add_text(s, 1.32, y + 0.10, 11.3, 0.30, title, 16, GOLD, True)
        add_text(s, 1.32, y + 0.44, 11.3, 0.42, body, 15, INK)
    rect(s, 0.42, 6.08, 12.48, 0.92, RGBColor(0xF3, 0xEB, 0xD8))
    add_text(s, 0.62, 6.16, 12.1, 0.24, "Check yourself", 12, GOLD, True)
    add_text(s, 0.62, 6.42, 12.1, 0.46, topic["check"], 15, INK)
    notes(s, topic["note"])


def example_slide(deck, topic):
    s = deck.new()
    header(s, f"EXAMPLE  ·  {topic['part']}", topic["example"])
    chart = CHARTS / topic["chart"]
    s.shapes.add_picture(str(chart), Inches(0.28), Inches(1.28), Inches(8.55), Inches(5.72))
    rect(s, 9.0, 1.28, 4.02, 5.72, CARD, LINE)
    add_text(s, 9.2, 1.40, 3.65, 0.36, topic["chart_label"], 12, GOLD, True)
    add_text(s, 9.2, 1.78, 3.65, 0.26, "Look here", 13, INK, True)
    add_text(s, 9.2, 2.06, 3.65, 0.7, topic["look"], 13, INK)
    add_text(s, 9.2, 2.78, 3.65, 0.26, "Walk through it", 13, INK, True)
    add_lines(s, 9.2, 3.08, 3.65, 2.45, topic["steps"], 13, INK, spacing=5)
    rect(s, 9.2, 5.62, 3.62, 1.18, RGBColor(0xF3, 0xEB, 0xD8))
    add_text(s, 9.35, 5.70, 3.35, 0.22, "Wrong if", 11, GOLD, True)
    add_text(s, 9.35, 5.94, 3.35, 0.74, topic["stop"], 12, INK)
    notes(s, topic["note"])


def recap_slide(deck, title, items, practice):
    s = deck.new()
    header(s, "RECAP", title)
    add_text(s, 0.45, 1.28, 12.4, 0.34, "You should now be able to say these in your own words.", 16, MUTED)
    for i, item in enumerate(items):
        y = 1.78 + i * 1.05
        rect(s, 0.45, y, 12.4, 0.92, CARD, LINE)
        rect(s, 0.45, y, 0.7, 0.92, NAVY)
        add_text(s, 0.45, y + 0.24, 0.7, 0.42, str(i + 1), 20, WHITE, True, PP_ALIGN.CENTER)
        add_text(s, 1.4, y + 0.26, 11.1, 0.44, item, 17, INK)
    rect(s, 0.45, 6.05, 12.4, 0.95, RGBColor(0xF3, 0xEB, 0xD8))
    add_text(s, 0.65, 6.14, 12.0, 0.24, "Practice before the next part", 12, GOLD, True)
    add_text(s, 0.65, 6.42, 12.0, 0.46, practice, 15, INK)
    notes(s, practice)


def close_slide(deck, kicker, title, lines):
    s = deck.new()
    header(s, kicker, title)
    for i, line in enumerate(lines):
        y = 1.38 + i * 0.9
        rect(s, 0.45, y, 12.4, 0.78, CARD, LINE)
        add_text(s, 0.7, y + 0.2, 11.9, 0.42, line, 16, INK)
    notes(s, title)


TOPICS = [
    {
        "part": "PART 1  ·  THE QUOTE",
        "lesson": "XAUUSD is gold priced in dollars",
        "plain": "XAUUSD is the name of one market: gold, priced in US dollars. The number on the chart is the dollar cost of one troy ounce. If that number rises, gold became more expensive in dollars.",
        "rules": [
            ("Read the symbol", "XAU means gold. USD means the price is in US dollars."),
            ("A rising price", "Gold costs more dollars than it did before."),
            ("A falling price", "Gold costs fewer dollars than it did before."),
        ],
        "check": "If XAUUSD moves from 3,575 to 3,590, did gold become more expensive or cheaper in dollars?",
        "example": "Read the daily gold chart",
        "chart": "ex-quote.png",
        "chart_label": "XAUUSD DAILY",
        "look": "Find the last price on the right. Then look left across the year.",
        "steps": [
            "1. Last price: 3,575.480.",
            "2. The axis is dollars per ounce.",
            "3. May traded near 4,800.",
            "4. Late December is much lower.",
            "5. This chart is one market only.",
        ],
        "stop": "The last price is missing, or the chart is not XAUUSD.",
        "note": "Ask students to point to the last price and the dollar axis.",
    },
    {
        "part": "PART 1  ·  THE QUOTE",
        "lesson": "Bid, ask, and the spread",
        "plain": "Gold always has two prices. The bid is the price you can sell at. The ask is the price you can buy at. The gap between them is the spread, and it is a cost you pay at the start.",
        "rules": [
            ("Bid", "The sell price. A buy is later closed at the bid."),
            ("Ask", "The buy price. A sell is later closed at the ask."),
            ("Spread", "Ask minus bid. A new buy starts behind by this amount."),
        ],
        "check": "The ask is 3,575.750 and the bid is 3,575.530. What is the spread?",
        "example": "Calculate the spread on gold",
        "chart": "ex-spread.png",
        "chart_label": "XAUUSD QUOTE",
        "look": "Read the two quotes at the top left of the chart.",
        "steps": [
            "1. Buy quote, ask: 3,575.750.",
            "2. Sell quote, bid: 3,575.530.",
            "3. Subtract: 3,575.750 − 3,575.530.",
            "4. Spread = 0.220 dollars.",
            "5. A new buy starts 0.22 behind.",
        ],
        "stop": "You used an old quote. Always subtract the live bid and ask.",
        "note": "Have the class subtract before you show 0.220.",
    },
    {
        "part": "PART 1  ·  THE QUOTE",
        "lesson": "Gold moves in dollars",
        "plain": "On gold, a move is counted in dollars and cents. From 3,575 to 3,576 is one dollar. You do not use the 0.0001 pip shortcut from currency pairs. Money made or lost equals the dollar move times the ounces you hold.",
        "rules": [
            ("One dollar", "3,575 to 3,576 is a 1-dollar move."),
            ("Ten dollars", "3,575 to 3,585 is a 10-dollar move."),
            ("Money result", "Profit or loss = dollar move × ounces."),
        ],
        "check": "Gold moves from 3,570 to 3,578. How many dollars did it move?",
        "example": "Measure the 31 December range",
        "chart": "ex-range.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Find the day high and the day low marked on the chart.",
        "steps": [
            "1. Day high: 3,594.110.",
            "2. Day low: 3,509.155.",
            "3. High minus low = 84.955.",
            "4. That is about 85 dollars.",
            "5. An 8-dollar stop is small beside this day.",
        ],
        "stop": "You measured pips instead of dollars.",
        "note": "Students compute 3594.110 − 3509.155.",
    },
    {
        "part": "PART 1  ·  THE QUOTE",
        "lesson": "Lots and ounces",
        "plain": "A lot is a position size. In this class, 1.00 lot means 100 ounces of gold. A smaller lot means fewer ounces. The same gold move makes more money, or loses more money, when the lot is larger.",
        "rules": [
            ("Class contract", "1.00 lot = 100 ounces. 0.10 lot = 10 ounces. 0.01 lot = 1 ounce."),
            ("One dollar", "On 1.00 lot, a 1-dollar move is 100 dollars."),
            ("Check the broker", "If your gold contract is not 100 ounces, replace these numbers."),
        ],
        "check": "On 0.10 lot, gold moves 6 dollars. What is the money result?",
        "example": "Turn the day’s gold move into money",
        "chart": "ex-lots.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Use the same day range, about 85 dollars, and change only the lot.",
        "steps": [
            "1. Low to high is about 85 dollars.",
            "2. 1.00 lot: 85 × 100 = 8,500.",
            "3. 0.10 lot: 85 × 10 = 850.",
            "4. 0.01 lot: 85 × 1 = 85.",
            "5. The chart is the same. Size changes the money.",
        ],
        "stop": "You treated this range as a finished trade result.",
        "note": "Drill 0.10 lot and a 6-dollar move. The answer is 60 dollars.",
    },
    {
        "part": "PART 2  ·  SIZE AND RISK",
        "lesson": "Sessions on gold",
        "plain": "Gold trades through the weekday, but the hours are not equally busy. London and New York usually bring more volume. This class studies gold inside written windows, and it uses New York time so everyone shares one clock.",
        "rules": [
            ("London window", "2:00 to 5:00 a.m. New York time."),
            ("New York morning", "8:30 to 11:00 a.m. New York time."),
            ("Event clock", "The FOMC statement is usually 2:00 p.m. New York time."),
        ],
        "check": "What is 8:30 a.m. New York in your own time zone?",
        "example": "Mark one day on the 15-minute chart",
        "chart": "ex-session.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "look": "Find the low near 3,509, the rally high near 3,594, and the later pullback.",
        "steps": [
            "1. The chart runs into 31 December.",
            "2. Price traded down to 3,509.",
            "3. It then rallied to 3,594.",
            "4. The last area pulled back near 3,574.",
            "5. Mark the window high and low first.",
        ],
        "stop": "You chased the first break of the session high.",
        "note": "Convert the New York window before the example.",
    },
    {
        "part": "PART 2  ·  SIZE AND RISK",
        "lesson": "Orders, then the stop",
        "plain": "An order is the instruction you give the broker. A market order fills now. A limit order waits for your price. A stop order waits until price reaches a level. The protective stop is the order that closes a trade when the idea is wrong.",
        "rules": [
            ("Market order", "Fill now. The fill can slip away from the quote you saw."),
            ("Buy limit", "Buy only at your price or lower. It may never fill."),
            ("Protective stop", "Write the price that proves the idea wrong, then place the stop there."),
        ],
        "check": "A long study is wrong below the daily low. Where should the stop sit?",
        "example": "Place the stop beyond the daily low",
        "chart": "ex-orders.png",
        "chart_label": "XAUUSD DAILY",
        "look": "Find the daily low line at 3,509.155.",
        "steps": [
            "1. Daily low: 3,509.155.",
            "2. A long study is wrong below that low.",
            "3. Example entry: 3,575.",
            "4. Example stop: 3,505.",
            "5. Stop distance: 70 dollars.",
        ],
        "stop": "The stop sits inside the low, where ordinary noise can close it.",
        "note": "The low is a study location, not a recommended order.",
    },
    {
        "part": "PART 2  ·  SIZE AND RISK",
        "lesson": "Leverage and margin",
        "plain": "Notional value is the full dollar size of the gold position: ounces times the gold price. Margin is the cash the broker locks to hold that position. Leverage changes the locked cash. It does not change the profit or loss from a dollar move.",
        "rules": [
            ("Notional", "Ounces × gold price."),
            ("Margin", "Notional ÷ leverage."),
            ("Profit and loss", "Still ounces × the dollar move, at any leverage."),
        ],
        "check": "Does higher leverage make a 10-dollar gold move worth more money?",
        "example": "Margin on 0.10 lot of gold",
        "chart": "ex-margin.png",
        "chart_label": "XAUUSD QUOTE",
        "look": "Use the buy quote, then change only the leverage.",
        "steps": [
            "1. Buy quote: 3,575.750.",
            "2. 0.10 lot = 10 ounces.",
            "3. Notional = 10 × 3,575.750 = 35,757.50.",
            "4. At 1:20, margin is about 1,787.88.",
            "5. At 1:100, margin is about 357.58.",
        ],
        "stop": "You treated lower margin as lower risk. A 10-dollar move is still 100 dollars on 0.10 lot.",
        "note": "Teach the formula, then the account’s real leverage cap.",
    },
    {
        "part": "PART 2  ·  SIZE AND RISK",
        "lesson": "Size the position from the stop",
        "plain": "Choose the chart point that proves the idea wrong before you choose the lot. Measure that stop in dollars. Then choose the money the account may lose. Ounces equal money at risk divided by the stop distance.",
        "rules": [
            ("First", "Mark invalidation on the chart."),
            ("Second", "Measure the stop in dollars."),
            ("Third", "Ounces = money at risk ÷ stop distance."),
        ],
        "check": "You may lose 20 dollars, and the stop is 8 dollars. How many ounces?",
        "example": "Risk 20 dollars with an 8-dollar stop",
        "chart": "ex-size.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "look": "Find the study entry near 3,574 and the stop line near 3,566.",
        "steps": [
            "1. Demo account: 2,000 dollars.",
            "2. One percent risk = 20 dollars.",
            "3. Stop distance: 8 dollars.",
            "4. Ounces = 20 ÷ 8 = 2.5.",
            "5. Use 0.02 lot, which is 2 ounces.",
        ],
        "stop": "The lot was chosen first, or the minimum lot risks more than 20 dollars.",
        "note": "Never choose the lot first and the stop afterward.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Read a candle",
        "plain": "One candle is one slice of time. It records four prices: open, high, low, and close. The body is the distance from open to close. The wick is the high or low beyond the body. A red candle closed below its open.",
        "rules": [
            ("Four prices", "Open, high, low, and close."),
            ("Body and wick", "The body is open to close. The wick shows the extreme."),
            ("Timeframe", "A 15-minute candle and a daily candle are different slices."),
        ],
        "check": "A candle opens at 3,580 and closes at 3,575. Is it green or red?",
        "example": "Read the current 1-hour gold candle",
        "chart": "ex-candle.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Read the four prices of the last hour, then compare close with open.",
        "steps": [
            "1. Open: 3,580.550.",
            "2. High: 3,594.110.",
            "3. Low: 3,573.275.",
            "4. Close: 3,575.505.",
            "5. Close is below open, so this hour is red.",
        ],
        "stop": "You used one red hour to decide the daily trend.",
        "note": "Students say the four prices without looking back.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Use more than one timeframe",
        "plain": "A timeframe is the length of one candle. The daily chart shows the larger path. The 4-hour chart shows the swings inside that path. The 15-minute chart shows a short study. Name the timeframe every time you name a trend.",
        "rules": [
            ("Daily", "Sets the larger direction."),
            ("4-hour and 1-hour", "Show the swing, the pullback, and the return."),
            ("15-minute", "Shows a short study. The daily chart still leads."),
        ],
        "check": "Can one green daily candle reverse a long daily decline?",
        "example": "The daily decline around the recovery day",
        "chart": "ex-timeframe.png",
        "chart_label": "XAUUSD DAILY",
        "look": "Follow the path from September into late December, then find 31 December.",
        "steps": [
            "1. From September, the daily path is down.",
            "2. December bounced, then fell again.",
            "3. 31 December is a green daily candle.",
            "4. The close is 3,575.480, up 48.845.",
            "5. One green day has not reversed the decline.",
        ],
        "stop": "You named a trend without naming the timeframe.",
        "note": "Show the daily chart first, then the 4-hour chart.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Mark swing highs and swing lows",
        "plain": "A swing high is a peak with lower highs on both sides. A swing low is a trough with higher lows on both sides. Mark these points before you name a strategy. If the neighbours are unclear, leave the swing unmarked.",
        "rules": [
            ("Swing high", "A high with lower highs on both sides."),
            ("Swing low", "A low with higher lows on both sides."),
            ("Mark first", "Draw the swing before any strategy name."),
        ],
        "check": "What must you see on both sides of a swing high?",
        "example": "Two swings on the 4-hour gold chart",
        "chart": "ex-swings.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Find the spike high near 3,854 and the late low near 3,509.",
        "steps": [
            "1. Spike swing high: near 3,854.",
            "2. Later highs are lower than that spike.",
            "3. Late swing low: near 3,509.",
            "4. Price bounced after that low.",
            "5. These two swings frame the study.",
        ],
        "stop": "The neighbours are unclear, or the swing was treated as an entry.",
        "note": "Students mark three swing highs on the live 4-hour chart.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Trend and range",
        "plain": "An uptrend makes higher highs and higher lows. A downtrend makes lower highs and lower lows. A range rotates between a ceiling and a floor. The 15-minute trend can differ from the 4-hour trend, so name the chart.",
        "rules": [
            ("Uptrend", "Higher highs and higher lows."),
            ("Downtrend", "Lower highs and lower lows."),
            ("Range", "Price rotates between a ceiling and a floor."),
        ],
        "check": "The 4-hour highs are 3,854, then 3,719, then 3,662. What trend is that?",
        "example": "Lower highs on the 4-hour chart",
        "chart": "ex-trend.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Read the marked highs from left to right, then the late low.",
        "steps": [
            "1. Spike high near 3,854.",
            "2. Later high near 3,719.",
            "3. Later high near 3,662.",
            "4. Bounce high at 3,594.",
            "5. Late low near 3,509.",
        ],
        "stop": "Price closed above the last lower high, so the downtrend label no longer holds.",
        "note": "Do not call the last bounce a new uptrend yet.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Support and resistance",
        "plain": "Support is a zone where buying recently stopped a decline. Resistance is a zone where selling recently stopped a rise. Draw a zone, because price rarely turns on one exact tick. After a break, the old zone can change role.",
        "rules": [
            ("Support", "A zone that recently stopped a decline."),
            ("Resistance", "A zone that recently stopped a rise."),
            ("Role change", "Broken support can later act as resistance, and the reverse."),
        ],
        "check": "Price broke below 3,600 and is now under it. What role is 3,600 now studied as?",
        "example": "3,600 and 3,516 as study zones",
        "chart": "ex-sr.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Find the repeated reactions near 3,600 and the late low near 3,509 to 3,516.",
        "steps": [
            "1. Price reacted more than once near 3,600.",
            "2. After the break, 3,600 is a resistance study.",
            "3. The late decline reached about 3,509 to 3,516.",
            "4. That area is the support study.",
            "5. Last price near 3,576 sits between them.",
        ],
        "stop": "A close above 3,600 ends the resistance study. A close below 3,509 ends the support study.",
        "note": "Recheck both zones on the live chart.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Break and retest",
        "plain": "A break happens when a candle closes through the zone. A retest happens when price later returns to that broken zone from the other side. If price has not returned, the retest has not happened yet. A clean no is a correct answer.",
        "rules": [
            ("Break", "A candle closes through the zone."),
            ("Retest", "Price returns to the broken zone from the other side."),
            ("Waiting", "If price has not returned, there is no retest yet."),
        ],
        "check": "Price broke 3,600 and is at 3,576. Has the retest happened?",
        "example": "3,600 broke. The retest is still waiting.",
        "chart": "ex-retest.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Compare the broken 3,600 area with the later bounce near 3,576.",
        "steps": [
            "1. Price traded below the 3,600 area.",
            "2. The bounce reached about 3,576.",
            "3. 3,576 is still below 3,600.",
            "4. Price has not returned to the zone.",
            "5. The retest is still waiting.",
        ],
        "stop": "You called a retest before price returned to the broken zone.",
        "note": "A clean no is a correct classroom answer.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "Supply and demand",
        "plain": "Supply and demand are zones, not single candles. Look for a small base, then a fast move away from it. The base before a rally is a demand study. The base before a drop is a supply study. The first return is the study. If the base is unclear, write that there is no clean zone.",
        "rules": [
            ("Find the departure", "A fast move away from a small base."),
            ("Demand and supply", "Demand is the base before a rally. Supply is the base before a drop."),
            ("Fresh zone", "Study the first return. A zone already traded through is weaker."),
        ],
        "check": "Is a fast drop, by itself, already a demand zone?",
        "example": "A fast drop is not yet a demand zone",
        "chart": "ex-supply.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Find the spike near 3,854, the fast drop, and the later pause before the bounce.",
        "steps": [
            "1. Gold spiked near 3,854, then fell fast.",
            "2. That drop is the departure.",
            "3. Demand is the base before a later rally.",
            "4. Inspect the pause before the bounce from 3,509.",
            "5. If the base is unclear, write: no clean zone.",
        ],
        "stop": "A close below the base ends the demand idea.",
        "note": "Do not mark every red candle as supply.",
    },
    {
        "part": "PART 3  ·  CHART READING",
        "lesson": "What moves gold",
        "plain": "Gold is quoted in dollars, so a stronger dollar often weighs on XAUUSD. Gold pays no interest, so a higher real yield raises the cost of holding it. A safety bid can still lift gold. The chart shows the result. It does not name the cause by itself.",
        "rules": [
            ("Dollar", "Gold is priced in dollars. Dollar strength often weighs on XAUUSD."),
            ("Real yield", "A higher real yield raises the cost of holding gold."),
            ("Chart first", "Read the gold chart. Treat the cause as a separate question."),
        ],
        "check": "Can the gold chart, by itself, tell you which cause moved the day?",
        "example": "A recovery day inside a larger decline",
        "chart": "ex-drivers.png",
        "chart_label": "XAUUSD DAILY",
        "look": "Read the 31 December open, low, high, and last price.",
        "steps": [
            "1. Open: 3,523.980.",
            "2. Low: 3,509.155. High: 3,594.110.",
            "3. Last: 3,575.480, up 48.845.",
            "4. The larger chart is still a decline.",
            "5. The chart does not name the cause.",
        ],
        "stop": "You turned a one-day rise into a buy signal.",
        "note": "Keep this slide on the gold chart. Dollar and yields are context.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Market structure",
        "plain": "Market structure is the sequence of swing highs and swing lows on one chart. Bullish structure is higher highs and higher lows. Bearish structure is lower highs and lower lows. This class uses the candle close, and it marks structure on the timeframe being studied.",
        "rules": [
            ("Bullish", "Higher highs and higher lows."),
            ("Bearish", "Lower highs and lower lows."),
            ("One chart", "Mark structure on the timeframe you are studying."),
        ],
        "check": "After a spike, the 4-hour highs step down. What structure is that?",
        "example": "Bearish structure on the 4-hour chart",
        "chart": "ex-structure.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Follow the highs after the spike, then find the late low.",
        "steps": [
            "1. After the spike, highs stepped down.",
            "2. One lower high is near 3,719.",
            "3. A later lower high is near 3,662.",
            "4. The late low is near 3,509.",
            "5. That is bearish structure on this chart.",
        ],
        "stop": "You changed the structure label before the later rules were met.",
        "note": "Students label the swings on the live chart.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Break of structure",
        "plain": "A break of structure, or BOS, is a candle close beyond the swing that defined the current direction. In a downtrend, that means a close below the last swing low. A wick through the swing, with a close back inside, is a probe. After a real break, study the pullback.",
        "rules": [
            ("Downtrend break", "A candle closes below the last swing low."),
            ("Uptrend break", "A candle closes above the last swing high."),
            ("Wick only", "A wick through the swing, with a close back inside, is not a break."),
        ],
        "check": "Price wicks below the last swing low and closes back above it. Is that a break of structure?",
        "example": "A 4-hour break toward 3,509",
        "chart": "ex-bos.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Find the swing low before the late drop, then the later low near 3,509.",
        "steps": [
            "1. Find the swing low before the late drop.",
            "2. The later low printed near 3,509.",
            "3. A break needs a close below the prior low.",
            "4. A wick below, with a close back above, is not a break.",
            "5. After a confirmed break, study the pullback.",
        ],
        "stop": "The close did not clear the prior low.",
        "note": "Students identify the prior swing low before using the word break.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Change of character",
        "plain": "Change of character, or CHoCH, is the first warning that a trend may be changing. In a downtrend, it is the first close above the last lower high. It is a warning. A confirmed new trend needs more than this one close.",
        "rules": [
            ("In a downtrend", "The first close above the last lower high."),
            ("In an uptrend", "The first close below the last higher low."),
            ("Limit", "This is a warning. A new trend needs more evidence."),
        ],
        "check": "Price bounced, but no candle closed above the last lower high. Is there a change of character?",
        "example": "The 1-hour bounce is only a candidate",
        "chart": "ex-choch.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Find the low near 3,509.5, the rally to 3,594, and the lower-high line near 3,579.",
        "steps": [
            "1. Price fell to 3,509.5.",
            "2. The rally then reached 3,594.",
            "3. Check the last lower high, near 3,579.",
            "4. A close above that high is the warning.",
            "5. The 4-hour downtrend is a separate chart.",
        ],
        "stop": "No candle closed above the lower high.",
        "note": "Do not pre-label the bounce as a reversal.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Market structure shift",
        "plain": "A market structure shift, or MSS, is stronger than a warning. This class requires three pieces: a liquidity sweep, a fast displacement away from that sweep, and a close through the swing that defined the old direction. If one piece is missing, the shift is not complete.",
        "rules": [
            ("Sweep", "Price trades through an old low or high."),
            ("Displacement", "A fast candle leaves that area."),
            ("Structure close", "Price also closes through the swing of the old direction."),
        ],
        "check": "You see a sweep, but no fast displacement. Is the structure shift complete?",
        "example": "Sweep, then displacement, on the 1-hour chart",
        "chart": "ex-mss.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Find the prior lows, the sweep low, and the displacement high.",
        "steps": [
            "1. Prior lows sat near 3,517.",
            "2. A wick traded through to 3,509.5.",
            "3. The next candles displaced up to 3,569.",
            "4. Then check the close above the last lower high.",
            "5. All three pieces are required.",
        ],
        "stop": "The sweep, the displacement, or the structure close is missing.",
        "note": "Walk the three checks in order.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Buy-side and sell-side liquidity",
        "plain": "Liquidity, in this class, means a place where resting orders are likely to sit. Buy-side liquidity sits above an old high. Sell-side liquidity sits below an old low. Stops are not printed on the chart, so the pool is a study mark, not a fact you can see.",
        "rules": [
            ("Buy-side", "Above an old high: buy stops and breakout orders."),
            ("Sell-side", "Below an old low: sell stops."),
            ("Mark the obvious", "Use clear highs, clear lows, and round numbers."),
        ],
        "check": "On this class chart, where is sell-side liquidity: above 3,594 or below 3,509?",
        "example": "Two pools on the 15-minute chart",
        "chart": "ex-liquidity.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "look": "Find the high near 3,594 and the low near 3,509.",
        "steps": [
            "1. Buy-side sits above 3,594.",
            "2. Sell-side sits below 3,509.",
            "3. Last price on this capture: 3,574.",
            "4. 3,574 is closer to 3,594 than to 3,509.",
            "5. Closer is a map. It is not a prediction.",
        ],
        "stop": "You treated the nearer pool as a promise that price must go there.",
        "note": "Students mark both pools on the live 15-minute chart.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Equal highs and equal lows",
        "plain": "Equal highs are two or more swing highs at nearly the same price. Equal lows are two or more swing lows at nearly the same price. They matter because stops often cluster just beyond that level. If one low is clearly lower, mark two separate swings.",
        "rules": [
            ("Equal highs", "Two or more swing highs at nearly the same price."),
            ("Equal lows", "Two or more swing lows at nearly the same price."),
            ("If they differ", "Mark two separate swings. Leave the equal label unused."),
        ],
        "check": "One low is 3,514 and the other is 3,509. Are these equal lows?",
        "example": "Compare the late lows before calling them equal",
        "chart": "ex-eql.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "look": "Measure both late lows. Do not trust the eye alone.",
        "steps": [
            "1. Look at the two late declines.",
            "2. One low is near 3,514.",
            "3. The lowest wick is near 3,509.",
            "4. Those prices are close, and they are not the same.",
            "5. Measure both lows before using the equal-low label.",
        ],
        "stop": "One low is clearly lower, so the equal-low label does not fit.",
        "note": "This example trains the check.",
    },
    {
        "part": "PART 4  ·  STRUCTURE",
        "lesson": "Sweep and inducement",
        "plain": "A sweep is a trade through a high or low, followed by a close back inside. An accepted break closes beyond the level and stays there. Inducement is an obvious minor high or low that draws orders before the larger move. Wait for the close. The wick alone is not the sweep.",
        "rules": [
            ("Sweep", "Price trades through a level and closes back inside."),
            ("Accepted break", "Price closes beyond the level and stays there."),
            ("Wait for the close", "The wick alone does not finish the sweep."),
        ],
        "check": "Price wicks through a low and closes back above it. Is that a sweep or a break?",
        "example": "A wick through 3,517 to 3,509.5",
        "chart": "ex-sweep.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Find the prior lows, the wick below them, and the close back above.",
        "steps": [
            "1. Prior lows sat near 3,517.",
            "2. The next candle wicked to 3,509.5.",
            "3. That candle closed back above the prior lows.",
            "4. Price later rallied toward 3,569.",
            "5. The wick took the low. The close decided the sweep.",
        ],
        "stop": "Price closed and stayed below 3,509. That would be a break.",
        "note": "Students must see both the trade through the low and the close back above it.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Order block",
        "plain": "An order block is the last opposite candle before a fast move that also breaks structure. A bullish block is the last down candle before that rally. This class draws the zone from that candle’s high to its low. A bullish block fails on a close below its low.",
        "rules": [
            ("Find displacement", "A fast move that also breaks structure."),
            ("Bullish block", "The last down candle before that rally."),
            ("Invalidation", "A close below the block low."),
        ],
        "check": "Which candle is the bullish order block: the last down candle before the rally, or the first green candle of the rally?",
        "example": "The last red 1-hour candle before the rally",
        "chart": "ex-ob.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Find the block high, the block low, and the displacement high.",
        "steps": [
            "1. Last red candle high: 3,525.7.",
            "2. That candle low: 3,517.6.",
            "3. Displacement high: 3,569.4.",
            "4. Later price traded near 3,550.",
            "5. Price has not returned into 3,517.6 to 3,525.7.",
        ],
        "stop": "A close below 3,517.6 ends the block.",
        "note": "Walk three questions: displacement, structure, last opposite candle.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Mitigation",
        "plain": "Mitigation means price returns to an order block and trades into it. That return is the moment to judge whether the block holds. If price has not come back, mitigation has not happened. A close through the far side means the block did not hold.",
        "rules": [
            ("Meaning", "Price returns into the order block."),
            ("No return", "If price has not come back, there is no mitigation yet."),
            ("Failure", "A close through the far side means the block did not hold."),
        ],
        "check": "The block high is 3,525.7 and the pullback low is 3,550.6. Has mitigation happened?",
        "example": "The pullback stopped above the block",
        "chart": "ex-mitigation.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Compare the pullback low with the block high.",
        "steps": [
            "1. Block high: 3,525.7.",
            "2. Pullback low: about 3,550.6.",
            "3. 3,550.6 is above 3,525.7.",
            "4. Price did not trade back into the block.",
            "5. Mitigation has not happened on this capture.",
        ],
        "stop": "You called a pullback a mitigation before price entered the zone.",
        "note": "The correct answer on this chart is: not yet.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Breaker block",
        "plain": "A breaker starts as an order block that later fails. The failure needs a sweep and a structure break the other way. A failed bullish block can then become a bearish breaker. Wait for price to return to the failed zone from the other side.",
        "rules": [
            ("Start", "An order block that later fails."),
            ("Failure", "A sweep and a structure break the other way."),
            ("Return", "Wait for price to come back to the failed zone."),
        ],
        "check": "Price broke 3,600. Is that break, by itself, a breaker block?",
        "example": "A break of 3,600 is not yet a breaker",
        "chart": "ex-breaker.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Find the break of 3,600, then check whether the breaker steps are present.",
        "steps": [
            "1. Price fell through the 3,600 area.",
            "2. A breaker needs a failed order block first.",
            "3. Then a sweep and a structure break the other way.",
            "4. Then a return to the failed zone.",
            "5. Those steps are not complete on this capture.",
        ],
        "stop": "The breaker steps are missing. The answer is: no breaker yet.",
        "note": "Praise the class when they refuse a false label.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Fair value gap",
        "plain": "A fair value gap is a price area that a fast three-candle move skipped. In a bullish gap, the high of candle 1 and the low of candle 3 do not overlap. The midpoint is the halfway price of that gap. If the wicks overlap, there is no gap.",
        "rules": [
            ("Three candles", "Use a fast move."),
            ("Bullish gap", "Candle 1 high and candle 3 low do not overlap."),
            ("Midpoint", "The halfway price of the gap. A close through the far side ends it."),
        ],
        "check": "Candle 1 high is 3,536.6 and candle 3 low is 3,561.5. What is the gap size?",
        "example": "A 1-hour gap from 3,536.6 to 3,561.5",
        "chart": "ex-fvg.png",
        "chart_label": "XAUUSD 1-HOUR",
        "look": "Find the gap band, then the later pullback into it.",
        "steps": [
            "1. Candle 1 high: 3,536.6.",
            "2. Candle 3 low: 3,561.5.",
            "3. Gap size: 24.9 dollars.",
            "4. Midpoint: 3,549.",
            "5. Later pullback: about 3,550.6, inside the gap.",
        ],
        "stop": "A close below 3,536.6 ends the gap.",
        "note": "If the wicks overlap, there is no gap.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Premium, discount, and OTE",
        "plain": "First anchor a swing low and a swing high. That span is the dealing range. Equilibrium is the halfway price. Discount is the lower half. Premium is the upper half. OTE, or optimal trade entry, is the 61.8 to 79 percent retracement of the impulse leg. If you change the anchor, the numbers change.",
        "rules": [
            ("Dealing range", "Anchor one swing low and one swing high."),
            ("Equilibrium", "The 50 percent midpoint. Below it is discount. Above it is premium."),
            ("OTE", "The 61.8 to 79 percent retracement of the impulse leg."),
        ],
        "check": "The range is 3,509 to 3,650. What is the midpoint?",
        "example": "Measure a 4-hour range on gold",
        "chart": "ex-ote.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Use the teaching anchors, then compute the midpoint yourself.",
        "steps": [
            "1. Teaching anchor high: 3,650.",
            "2. Anchor low: 3,509.",
            "3. Range = 141 dollars.",
            "4. Midpoint = 3,509 + 70.5 = 3,579.5.",
            "5. Last price near 3,576 is just under equilibrium.",
        ],
        "stop": "The swing anchor changed and the midpoint was not recalculated.",
        "note": "Students compute the midpoint themselves.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Kill zones",
        "plain": "A kill zone is a written clock window. This class studies gold inside that window and treats the same pattern outside it as observation. London is 2:00 to 5:00 a.m. New York. New York morning is 8:30 to 11:00 a.m. New York. Convert the window to local time before class.",
        "rules": [
            ("London", "2:00 to 5:00 a.m. New York time."),
            ("New York morning", "8:30 to 11:00 a.m. New York time."),
            ("Outside the window", "The same pattern is observation only."),
        ],
        "check": "A pattern forms outside the written window. Is it this course’s setup?",
        "example": "High, low, and pullback on the 15-minute chart",
        "chart": "ex-killzone.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "look": "Mark the window high, the prior low, and the later pullback.",
        "steps": [
            "1. Window high: 3,594.",
            "2. Prior low: 3,509.",
            "3. Later pullback traded near 3,550.",
            "4. Convert the window to local time.",
            "5. A move outside the window is observation only.",
        ],
        "stop": "The clock window was never written down.",
        "note": "Have students convert the New York window before the example.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Power of three",
        "plain": "Power of three is a day profile with three parts. Accumulation holds near the open. Manipulation runs one side of that early range. Distribution expands the other way. Some days trend from the open, so the profile is allowed to be missing. Write the bias before the dip.",
        "rules": [
            ("Accumulation", "Price holds near the open and builds a range."),
            ("Manipulation", "Price runs one side of that range."),
            ("Distribution", "Price expands the other way."),
        ],
        "check": "Why must the bias be written before the dip?",
        "example": "31 December opened, dipped, then recovered",
        "chart": "ex-amd.png",
        "chart_label": "XAUUSD DAILY",
        "look": "Find the open, the low below the open, and the later high.",
        "steps": [
            "1. Open: 3,523.980.",
            "2. Low: 3,509.155, below the open.",
            "3. High: 3,594.110.",
            "4. Last: 3,575.480.",
            "5. Study the dip and recovery only with a bias written first.",
        ],
        "stop": "No bias was written before the dip. This is then just a wide recovery day.",
        "note": "Bias comes before the profile.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Judas swing and turtle soup",
        "plain": "A Judas swing is the first move of a session that runs the wrong side of the open, then reverses. Turtle soup is a break of an old high or low that fails and closes back inside. Both ideas treat the first break as unfinished until the close confirms it. Mark the open, or the old level, before the session.",
        "rules": [
            ("Judas swing", "The first move runs the wrong side of the open, then reverses."),
            ("Turtle soup", "Price breaks an old high or low, fails, and closes back inside."),
            ("Mark first", "Write the open, or the old high or low, before the session."),
        ],
        "check": "What must be marked before you can call a Judas swing?",
        "example": "The dip under the open, then the rally",
        "chart": "ex-judas.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "look": "Find the daily open, the early dip, and the later expansion.",
        "steps": [
            "1. Daily open: 3,523.980.",
            "2. Early trade reached 3,509.",
            "3. That dip ran below the open.",
            "4. Price later expanded to 3,594.",
            "5. The open had to be marked before the dip.",
        ],
        "stop": "Price stayed below the open. The Judas idea then failed.",
        "note": "Show the open first, then the dip, then the expansion.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "Silver Bullet",
        "plain": "Silver Bullet is a time-boxed study. Inside a short New York window, price runs liquidity, then leaves a fair value gap in the new direction. The study entry is the return into that gap, still inside the window. A gap outside the window is a different observation.",
        "rules": [
            ("Time box", "A short window inside the New York morning or afternoon."),
            ("The setup", "A liquidity run, then a fair value gap in the new direction."),
            ("Missed window", "A gap outside the window is not this model."),
        ],
        "check": "What do you check first: the clock, or the gap?",
        "example": "A 15-minute gap that price came back to",
        "chart": "ex-silver.png",
        "chart_label": "XAUUSD 15-MINUTE",
        "look": "Measure the gap, then see whether price returned into it.",
        "steps": [
            "1. Gap top: 3,579.6.",
            "2. Gap bottom: 3,572.6.",
            "3. Gap size: 7.0 dollars.",
            "4. Later price returned near 3,574.",
            "5. The gap counts only inside the written window.",
        ],
        "stop": "A close below 3,572.6 ends the gap, or the clock was outside the window.",
        "note": "Time first, then the gap, then the return.",
    },
    {
        "part": "PART 5  ·  BLOCKS AND TIME",
        "lesson": "One checklist for XAUUSD",
        "plain": "The checklist turns the class into one written study. Write the bias and the reason. Write the liquidity pool price is travelling toward. Write one zone, with high, low, and invalidation. Then size the ounces from money at risk and stop distance. A blank line means there is no study entry.",
        "rules": [
            ("Bias", "Long, short, or neutral, with the reason."),
            ("Draw and zone", "Name the pool, then one zone with its invalidation."),
            ("Size", "Ounces = money at risk ÷ stop distance."),
        ],
        "check": "One checklist line is blank. What is the decision?",
        "example": "Fill the checklist from the 4-hour chart",
        "chart": "ex-checklist.png",
        "chart_label": "XAUUSD 4-HOUR",
        "look": "Read the lower highs, the late low, and the last area near 3,576.",
        "steps": [
            "1. Bias: lower highs after the spike.",
            "2. Late low: 3,509. Last area: 3,576.",
            "3. Write the nearer pool.",
            "4. Zone: none, until one block or gap passes the rules.",
            "5. Decision on this capture: observe.",
        ],
        "stop": "A blank line was ignored. A blank line means no study entry.",
        "note": "End on a no-trade example. Completing the checklist matters more than finding a setup.",
    },
]

RECAPS = {
    "PART 1  ·  THE QUOTE": (
        "Part 1 recap: the gold quote",
        [
            "XAUUSD is the dollar price of one ounce of gold.",
            "The spread is the ask minus the bid.",
            "Gold moves are counted in dollars, then multiplied by ounces.",
            "In this class, 1.00 lot is 100 ounces.",
        ],
        "On the live chart, write the bid, the ask, the spread, and the money result of a 5-dollar move on 0.10 lot.",
    ),
    "PART 2  ·  SIZE AND RISK": (
        "Part 2 recap: size and risk",
        [
            "Study gold inside a written New York window.",
            "The stop sits where the chart idea is wrong.",
            "Leverage changes margin. It does not change the dollar result.",
            "Ounces = money at risk ÷ stop distance.",
        ],
        "Choose a stop on the live chart, risk 20 dollars, and write the lot size.",
    ),
    "PART 3  ·  CHART READING": (
        "Part 3 recap: reading the chart",
        [
            "A candle has an open, high, low, and close.",
            "Name the timeframe before you name the trend.",
            "Mark swings, then support and resistance as zones.",
            "A retest, or a clean zone, can still be missing. Write that.",
        ],
        "On the live 4-hour chart, mark two swings and one support zone.",
    ),
    "PART 4  ·  STRUCTURE": (
        "Part 4 recap: structure and liquidity",
        [
            "Structure is the sequence of swings on one chart.",
            "A break needs a candle close beyond the swing.",
            "Change of character is a warning. A shift needs three pieces.",
            "A sweep needs the trade through the level and the close back inside.",
        ],
        "On the live chart, mark one swing low and say whether the last move was a break or a sweep.",
    ),
    "PART 5  ·  BLOCKS AND TIME": (
        "Part 5 recap: blocks, gaps, and time",
        [
            "An order block is the last opposite candle before displacement.",
            "Mitigation starts only when price returns into the block.",
            "A fair value gap needs three candles whose wicks do not overlap.",
            "A blank checklist line means observe.",
        ],
        "Fill one checklist from the live chart. If a line is blank, write observe.",
    ),
}


def build():
    deck = Deck()
    title_slide(deck)
    how_slide(deck)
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
            if current_part is not None:
                recap_slide(deck, *RECAPS[current_part])
            current_part = topic["part"]
            kicker, title, line = part_lines[current_part]
            section_slide(deck, kicker, title, line)
        lesson_slide(deck, topic)
        example_slide(deck, topic)
    recap_slide(deck, *RECAPS[current_part])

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
            "Every example in this deck can fail. The stop is part of the study.",
            "Answer the check before you leave a topic.",
            "This deck is a lesson. It is not a signal and not a promise of profit.",
        ],
    )

    total = len(deck.slides)
    for i, slide in enumerate(deck.slides, start=1):
        dark = slide.background.fill.fore_color.rgb == NAVY
        footer(slide, i, total, "Forex class  ·  v2", dark=dark)
    deck.prs.save(OUT)
    print(OUT, total, "topics", len(TOPICS))


if __name__ == "__main__":
    build()
