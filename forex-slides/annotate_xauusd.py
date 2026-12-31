#!/usr/bin/env python3
"""Draw study marks on the captured XAUUSD charts."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent / "xauusd"
FONT = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 24)
FONT_SM = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 22)

NAVY = (20, 32, 43, 230)
GOLD = (196, 146, 58, 255)
GREEN = (15, 110, 86, 255)
RED = (156, 59, 50, 255)
WHITE = (255, 252, 247, 255)


def y_of(scale, price):
    y0, p0, px = scale
    return y0 + (p0 - price) * px


SCALES = {
    "d1": (30, 4800, 96 / 200),
    "h4": (4, 3880, 60.5 / 40),
    "h1": (8, 3700, 71.5 / 20),
    "m15": (74, 3590, 7.6),
}


def label(draw, xy, text, fill=NAVY):
    x, y = xy
    bbox = draw.textbbox((x, y), text, font=FONT_SM)
    pad = 4
    draw.rounded_rectangle(
        (bbox[0] - pad, bbox[1] - pad, bbox[2] + pad, bbox[3] + pad),
        radius=4,
        fill=fill,
    )
    draw.text((x, y), text, font=FONT_SM, fill=WHITE)


def hline(draw, scale, price, color, text, x_text=48, label_dy=-26):
    y = y_of(scale, price)
    draw.line((36, y, 1088, y), fill=color, width=3)
    # Keep high labels inside the chart, and low labels off the TradingView logo.
    if y < 52:
        label_dy = 8
    elif y > 640:
        x_text = max(x_text, 250)
        label_dy = -30
    label(draw, (x_text, y + label_dy), text, fill=color)


def band(base, scale, high, low, color, x1=36, x2=1088):
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    y1 = y_of(scale, high)
    y2 = y_of(scale, low)
    draw.rectangle((x1, y1, x2, y2), fill=color)
    return Image.alpha_composite(base, overlay)


def mark(src, dest, scale_name, lines=(), bands=(), notes=(), crop=None):
    im = Image.open(ROOT / src).convert("RGBA")
    scale = SCALES[scale_name]
    for item in bands:
        high, low, color = item[:3]
        x1, x2 = (item[3], item[4]) if len(item) == 5 else (36, 1088)
        im = band(im, scale, high, low, color, x1, x2)
    draw = ImageDraw.Draw(im)
    for item in lines:
        price, color, text, x_text = item[:4]
        label_dy = item[4] if len(item) == 5 else -26
        hline(draw, scale, price, color, text, x_text, label_dy)
    for x, y, text in notes:
        label(draw, (x, y), text)
    if crop:
        im = im.crop(crop)
    im.convert("RGB").save(ROOT / dest, quality=92)
    print(dest)


def main():
    mark(
        "d1.png",
        "ex-quote.png",
        "d1",
        notes=[(48, 70, "Last 3,575.480"), (48, 108, "Axis is dollars per ounce")],
    )
    mark(
        "d1.png",
        "ex-spread.png",
        "d1",
        notes=[(48, 70, "Buy 3,575.750"), (48, 108, "Sell 3,575.530"), (48, 146, "Spread 0.220")],
    )
    mark(
        "h1.png",
        "ex-range.png",
        "h1",
        lines=[
            (3594.110, GREEN, "31 Dec high 3,594.110", 48),
            (3509.155, RED, "31 Dec low 3,509.155", 48),
            (3575.505, GOLD, "Last hour 3,575.505", 620),
        ],
    )
    mark(
        "h1.png",
        "ex-lots.png",
        "h1",
        lines=[
            (3594.110, GREEN, "Rally high 3,594", 700),
            (3509.155, RED, "Low 3,509", 48),
        ],
        notes=[(48, 70, "About 85 dollars from low to high")],
    )
    mark(
        "m15.png",
        "ex-session.png",
        "m15",
        lines=[
            (3594.110, GREEN, "Session high 3,594", 700),
            (3509.155, RED, "Prior low 3,509", 48),
        ],
    )
    mark(
        "d1.png",
        "ex-orders.png",
        "d1",
        lines=[(3509.155, RED, "Daily low 3,509.155", 48)],
        notes=[(48, 70, "A long study is wrong below this low")],
    )
    mark(
        "d1.png",
        "ex-margin.png",
        "d1",
        notes=[(48, 70, "Buy quote 3,575.750"), (48, 108, "0.10 lot = 10 ounces")],
    )
    mark(
        "m15.png",
        "ex-size.png",
        "m15",
        lines=[
            (3574, GOLD, "Study price near 3,574", 620),
            (3566, RED, "8-dollar stop near 3,566", 48),
        ],
        notes=[(48, 70, "Drill: risk 20 dollars")],
    )
    mark(
        "h1.png",
        "ex-candle.png",
        "h1",
        lines=[
            (3594.110, GREEN, "Hour high 3,594.110", 680),
            (3580.550, GOLD, "Hour open 3,580.550", 48, -28),
            (3573.275, RED, "Hour low 3,573.275", 48, 8),
        ],
    )
    mark(
        "d1.png",
        "ex-timeframe.png",
        "d1",
        notes=[(48, 70, "Daily chart: the larger decline"), (48, 108, "One green day sits inside it")],
    )
    mark(
        "h4.png",
        "ex-swings.png",
        "h4",
        lines=[
            (3854, GOLD, "Swing high near 3,854", 430),
            (3509, RED, "Swing low near 3,509", 700),
        ],
    )
    mark(
        "h4.png",
        "ex-trend.png",
        "h4",
        lines=[
            (3854, GOLD, "1  Spike high", 430),
            (3719, GOLD, "2  Lower high", 640),
            (3662, GOLD, "3  Lower high", 800),
            (3594, GREEN, "4  Bounce high 3,594", 860),
            (3509, RED, "Late low 3,509", 700),
        ],
    )
    mark(
        "h4.png",
        "ex-sr.png",
        "h4",
        bands=[
            (3612, 3588, (196, 146, 58, 55)),
            (3528, 3504, (15, 110, 86, 50)),
        ],
        lines=[
            (3600, GOLD, "Resistance zone near 3,600", 48),
            (3516, GREEN, "Support zone near 3,516", 48),
        ],
    )
    mark(
        "h4.png",
        "ex-retest.png",
        "h4",
        lines=[
            (3600, GOLD, "Broken area near 3,600", 48),
            (3576, GREEN, "Bounce near 3,576, not yet a retest", 520),
        ],
    )
    mark(
        "h4.png",
        "ex-supply.png",
        "h4",
        lines=[
            (3854, RED, "Fast drop from the spike high", 400),
            (3516, GREEN, "Inspect the base before the bounce", 560),
        ],
    )
    mark(
        "d1.png",
        "ex-drivers.png",
        "d1",
        notes=[(48, 70, "31 Dec recovery: +48.845"), (48, 108, "Larger decline still visible")],
    )
    mark(
        "h4.png",
        "ex-structure.png",
        "h4",
        lines=[
            (3719, GOLD, "Lower high", 640),
            (3662, GOLD, "Lower high", 800),
            (3509, RED, "Lower low near 3,509", 700),
        ],
    )
    mark(
        "h4.png",
        "ex-bos.png",
        "h4",
        lines=[
            (3538, GOLD, "Prior swing low area", 620),
            (3509, RED, "Later low 3,509", 760),
        ],
        notes=[(48, 70, "A break needs a close below the prior low")],
    )
    mark(
        "h1.png",
        "ex-choch.png",
        "h1",
        lines=[
            (3579, GOLD, "Check the last lower high", 620),
            (3594, GREEN, "Rally high 3,594", 780),
            (3509.5, RED, "Low 3,509.5", 48),
        ],
    )
    mark(
        "h1.png",
        "ex-mss.png",
        "h1",
        lines=[
            (3517, GOLD, "Prior low area", 48, -28),
            (3509.5, RED, "Sweep low 3,509.5", 48, 8),
            (3569, GREEN, "Displacement high 3,569", 700),
        ],
    )
    mark(
        "m15.png",
        "ex-liquidity.png",
        "m15",
        lines=[
            (3594.110, GREEN, "Buy-side above 3,594", 640),
            (3509.155, RED, "Sell-side below 3,509", 48),
            (3574, GOLD, "Last 3,574", 820),
        ],
    )
    mark(
        "m15.png",
        "ex-eql.png",
        "m15",
        lines=[
            (3514, GOLD, "Compare the two late lows", 420),
            (3509, RED, "Lowest wick near 3,509", 620),
        ],
    )
    mark(
        "h1.png",
        "ex-sweep.png",
        "h1",
        lines=[
            (3517, GOLD, "Prior lows near 3,517", 48, -28),
            (3509.5, RED, "Wick through to 3,509.5", 48, 8),
            (3569, GREEN, "Close and rally after the wick", 680),
        ],
    )
    mark(
        "h1.png",
        "ex-ob.png",
        "h1",
        bands=[(3525.7, 3517.6, (15, 110, 86, 90), 900, 1088)],
        lines=[
            (3569.4, GOLD, "Displacement high 3,569.4", 620),
            (3525.7, GREEN, "Block high 3,525.7", 48, -28),
            (3517.6, RED, "Block low 3,517.6", 48, 8),
        ],
    )
    mark(
        "h1.png",
        "ex-mitigation.png",
        "h1",
        bands=[(3525.7, 3517.6, (15, 110, 86, 70))],
        lines=[
            (3550.6, GOLD, "Pullback low near 3,550.6", 620),
            (3525.7, GREEN, "Block high 3,525.7", 48),
        ],
        notes=[(48, 70, "Price has not returned into the block")],
    )
    mark(
        "h4.png",
        "ex-breaker.png",
        "h4",
        lines=[
            (3600, GOLD, "3,600 broke. That alone is not a breaker.", 48),
            (3509, RED, "Late low 3,509", 700),
        ],
    )
    mark(
        "h1.png",
        "ex-fvg.png",
        "h1",
        bands=[(3561.5, 3536.6, (196, 146, 58, 80), 900, 1088)],
        lines=[
            (3561.5, GOLD, "Gap top 3,561.5", 48),
            (3550.6, RED, "Pullback 3,550.6", 700, -28),
            (3549.0, GREEN, "Midpoint 3,549", 700, 8),
            (3536.6, GOLD, "Gap bottom 3,536.6", 48, 8),
        ],
    )
    mark(
        "h4.png",
        "ex-ote.png",
        "h4",
        lines=[
            (3650, GOLD, "Anchor high 3,650", 48),
            (3509, RED, "Anchor low 3,509", 700),
            (3579.5, GREEN, "Midpoint 3,579.5", 48),
        ],
    )
    mark(
        "m15.png",
        "ex-killzone.png",
        "m15",
        lines=[
            (3594.110, GREEN, "High of the marked window", 680),
            (3550, GOLD, "Pullback area", 48),
        ],
    )
    mark(
        "d1.png",
        "ex-amd.png",
        "d1",
        notes=[
            (48, 70, "Open 3,523.980"),
            (48, 108, "Low 3,509.155, below the open"),
            (48, 146, "High 3,594.110, then last 3,575.480"),
        ],
    )
    mark(
        "m15.png",
        "ex-judas.png",
        "m15",
        lines=[
            (3594, GREEN, "Later expansion to 3,594", 680),
            (3523.980, GOLD, "Daily open 3,523.980", 48, -28),
            (3509, RED, "Early dip toward 3,509", 48, 8),
        ],
    )
    mark(
        "m15.png",
        "ex-silver.png",
        "m15",
        bands=[(3579.6, 3572.6, (196, 146, 58, 80), 980, 1088)],
        lines=[
            (3579.6, GOLD, "Gap top 3,579.6", 48, -28),
            (3574, GREEN, "Back near 3,574", 700),
            (3572.6, GOLD, "Gap bottom 3,572.6", 48, 8),
        ],
    )
    mark(
        "h4.png",
        "ex-checklist.png",
        "h4",
        lines=[
            (3662, GOLD, "4-hour lower high", 780),
            (3509, RED, "4-hour low 3,509", 700),
            (3576, GREEN, "Last area 3,576", 860),
        ],
    )


if __name__ == "__main__":
    main()
