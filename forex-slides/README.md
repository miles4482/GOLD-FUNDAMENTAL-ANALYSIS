# Forex training slides

A classroom deck from the first currency quote to an advanced playbook. Use it to train other people, in order.

## Open the deck

From the repository root:

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory forex-slides
```

Then open `http://127.0.0.1:8765/`.

- Right arrow, space, or Next: following slide
- Left arrow: previous slide
- N: speaker notes for the trainer
- M: contents
- F: fullscreen

## What is on the slides

1. Market basics, with TradingView captures of EUR/USD, USD/JPY, and XAUUSD
2. Orders, leverage, and position size
3. Swings, support, resistance, supply, and demand
4. BOS, CHoCH, MSS, buy-side and sell-side liquidity, EQH, EQL, and sweeps
5. Order blocks, fair value gaps, breakers, mitigation, rejection, premium, discount, and OTE
6. Kill zones, Power of Three, Judas swing, turtle soup, Silver Bullet, SMT, Unicorn, CISD, and daily bias
7. Classic strategies, and how they overlap the SMC names
8. One top-down checklist and the homework

Chart captures are from TradingView on 31 December 2026, around 15:05 UTC. Lab slides also embed a live TradingView chart. If the live frame is blank, teach from the captured chart.

The same class is also in PowerPoint: [Forex-Training.pptx](Forex-Training.pptx). Slide 1 has the clickable TradingView and FOMC links. Speaker notes are in the PowerPoint notes pane. Rebuild the file with `python3 forex-slides/build_pptx.py` after installing `python-pptx`.

Speaker notes sit behind N. They tell the trainer what to ask and where the class should stop.

## Disclaimer

These slides are for education. They do not recommend a trade, and they do not claim that SMC, ICT, or a classic pattern will work on the next chart. Definitions of ICT and SMC terms differ between schools. This deck states the definition it uses.
