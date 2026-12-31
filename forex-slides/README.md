# Forex training slides

The class file is the PowerPoint deck: [Forex-Training.pptx](Forex-Training.pptx).

It teaches forex from the first gold quote through structure, liquidity, order blocks, gaps, and a study checklist. Every chart, calculation, and example uses **XAUUSD only**.

## How the deck is built

76 slides. Each of the 33 topics has two slides:

1. A lesson slide with the rule.
2. An example slide with a marked XAUUSD chart, the numbers, and the invalidation.

Teach in order. Do not skip the quote, the spread, and the position-size calculation.

## Topics

1. The gold quote: price, spread, dollar moves, lots
2. Sessions, orders, margin, and position size
3. Candles, timeframes, swings, trend, support, resistance, supply, and demand
4. Market structure, BOS, CHoCH, MSS, liquidity, equal lows, and sweeps
5. Order blocks, mitigation, breaker blocks, fair value gaps, OTE, kill zones, Power of Three, Judas swing, Silver Bullet, and the checklist

Chart captures are OANDA XAUUSD from TradingView on 31 December 2026. Slide 2 has the live chart link:

https://www.tradingview.com/chart/?symbol=OANDA%3AXAUUSD

Speaker notes are in the PowerPoint notes pane.

## Rebuild

```bash
python3 forex-slides/annotate_xauusd.py
python3 forex-slides/build_xauusd_pptx.py
```

Install `python-pptx` and Pillow first if they are missing.

The older browser pages in this folder are the previous mixed-pair deck. Use the PowerPoint for this class.

## Disclaimer

These slides are for education. They do not recommend a trade, and they do not claim that a pattern will work on the next chart. Definitions of ICT and SMC terms differ between schools. This deck states the definition it uses.
