const SLIDES = [
  {
    session: "Start",
    level: "title",
    kicker: "Trainer deck",
    title: "Forex, from the first quote to a full playbook",
    html: `<p class="lead">A class you can teach in order. Beginners learn the quote, the cost, and the risk. Advanced students learn structure, liquidity, and the named strategies, then put them into one checklist.</p>
    <div class="grid-3">
      <div class="card"><h3>Beginner</h3><p>Pairs, pips, lots, sessions, orders, leverage, and a live chart read.</p></div>
      <div class="card"><h3>Intermediate</h3><p>Swings, support, resistance, supply, demand, and the dollar.</p></div>
      <div class="card"><h3>Advanced</h3><p>SMC, ICT, order blocks, breakers, equal highs and lows, and the models built from them.</p></div>
    </div>
    <div class="callout warn">Education only. These slides do not recommend a trade. Practice on a demo account. A named pattern is a hypothesis, and it can fail.</div>`,
    notes: "Tell the room the order is mandatory. Do not open the ICT vocabulary until the class can size a micro lot and mark a swing. Press N for these notes on every slide."
  },
  {
    session: "Start",
    kicker: "How to teach",
    title: "Run the room this way",
    html: `<ol class="steps">
      <li>One idea per slide. Ask a student to restate it before you advance.</li>
      <li>On chart slides, mark the captured chart first, then open the live chart and repeat the same marks.</li>
      <li>Every strategy ends with invalidation: the price that means the idea is wrong.</li>
      <li>No live-money exercise in class. Demo size only, and observation is a complete result.</li>
      <li>If two schools use the same word differently, teach the definition on the slide and say that other schools differ.</li>
    </ol>`,
    notes: "Keyboard: arrows, N notes, M contents, F fullscreen. The live chart needs internet. The PNG charts were captured from TradingView on 31 December 2026 and stay available offline."
  },
  {
    session: "Start",
    kicker: "Map",
    title: "Eight sessions",
    html: `<table>
      <tr><th>Session</th><th>Students should leave able to</th></tr>
      <tr><td>1. Market basics</td><td>Read a pair, a pip, a lot, and a spread</td></tr>
      <tr><td>2. Risk and orders</td><td>Size a demo trade from a stop</td></tr>
      <tr><td>3. Price structure</td><td>Mark swings, trend, support, and demand</td></tr>
      <tr><td>4. Liquidity and structure breaks</td><td>Mark BOS, CHoCH, EQH, EQL, and a sweep</td></tr>
      <tr><td>5. Blocks and gaps</td><td>Mark an order block, breaker, and fair value gap</td></tr>
      <tr><td>6. ICT time and models</td><td>Apply kill zones, AMD, SMT, and one entry model</td></tr>
      <tr><td>7. Other strategies</td><td>Compare classic strategies with the SMC playbook</td></tr>
      <tr><td>8. One process</td><td>Write a top-down plan and a review</td></tr>
    </table>`,
    notes: "If the class is short, teach sessions 1 to 3 on day one, 4 and 5 on day two, and 6 to 8 on day three. Do not skip invalidation."
  },

  {
    session: "1. Market basics",
    kicker: "Beginner",
    title: "A price is always a pair",
    html: `<p class="lead">EUR/USD at 1.0581 means one euro costs 1.0581 US dollars. The first currency is the base. The second is the quote.</p>
    <ul>
      <li>Buying EUR/USD buys euros and sells dollars.</li>
      <li>Selling EUR/USD sells euros and buys dollars.</li>
      <li>Every FX trade is long one currency and short the other.</li>
    </ul>
    <div class="callout">Ask the class: if EUR/USD falls, did the euro strengthen or weaken against the dollar?</div>`,
    notes: "Answer: the euro weakened. Do not move on until several students can say base and quote without looking."
  },
  {
    session: "1. Market basics",
    kicker: "Live example · EUR/USD daily",
    title: "Read the chart before you name a pattern",
    image: "charts/eurusd-1d.png",
    alt: "TradingView daily chart of EURUSD captured 31 December 2026",
    caption: "TradingView, FXCM EUR/USD daily, captured 31 December 2026 at 15:05 UTC. Last price on the capture: 1.05814. Sell quote 1.05814, buy quote 1.05834.",
    html: `<ul>
      <li>The right axis is the price of one euro in dollars.</li>
      <li>From the September high near 1.18, the pair made lower highs and lower lows into late December.</li>
      <li>The two small boxes at the top left are the sell and buy prices. The gap between them is the spread.</li>
    </ul>`,
    notes: "Have students point to the high, the last low, the bid, and the ask. Do not discuss order blocks yet. The lesson is reading, not predicting the next candle."
  },
  {
    session: "1. Market basics",
    kicker: "Live chart",
    title: "Open EUR/USD with the class",
    live: { symbol: "FX:EURUSD", interval: "D" },
    html: `<p>On the live chart, ask three questions only:</p>
    <ol class="steps">
      <li>What is the last price?</li>
      <li>Is the recent path a rise, a decline, or a sideways range?</li>
      <li>Where is the most recent swing high, and the most recent swing low?</li>
    </ol>`,
    notes: "If the widget is blocked, use the captured chart. Write the three answers on a board. This is the first shared chart habit."
  },
  {
    session: "1. Market basics",
    kicker: "Beginner",
    title: "Majors, crosses, and gold",
    html: `<div class="grid-3">
      <div class="card"><h3>Majors</h3><p>EUR/USD, GBP/USD, USD/JPY, USD/CHF, AUD/USD, USD/CAD, NZD/USD.</p></div>
      <div class="card"><h3>Crosses</h3><p>Pairs without the dollar, such as EUR/GBP and EUR/JPY.</p></div>
      <div class="card"><h3>XAUUSD</h3><p>Gold priced in dollars. Quoted like a pair, with its own contract size.</p></div>
    </div>
    <p>Start the class on EUR/USD. Add USD/JPY when pip size changes. Add XAUUSD only after the class can measure a dollar move.</p>`,
    notes: "Exotics have wider spreads. Mention them, and keep the exercises on majors."
  },
  {
    session: "1. Market basics",
    kicker: "Live example · USD/JPY daily",
    title: "When the dollar is the base, a rise means a stronger dollar",
    image: "charts/usdjpy-1d.png",
    alt: "TradingView daily chart of USDJPY captured 31 December 2026",
    caption: "TradingView, FXCM USD/JPY daily, captured 31 December 2026 at 15:05 UTC. Last price on the capture: 162.761.",
    html: `<ul>
      <li>USD/JPY at 162.76 means one dollar costs 162.76 yen.</li>
      <li>A rise in USD/JPY is a stronger dollar against the yen.</li>
      <li>The sharp drops in August and September are why a stop must be planned before entry. Price can travel a long way in a few sessions.</li>
    </ul>`,
    notes: "Contrast with EUR/USD. On EUR/USD a rise is a weaker dollar. On USD/JPY a rise is a stronger dollar. This confusion causes wrong trade direction later."
  },
  {
    session: "1. Market basics",
    kicker: "Beginner",
    title: "Pip, pipette, and lot",
    html: `<table>
      <tr><th>Item</th><th>Rule used in this class</th></tr>
      <tr><td>Pip, most pairs</td><td>0.0001. EUR/USD from 1.0580 to 1.0590 is 10 pips.</td></tr>
      <tr><td>Pip, yen pairs</td><td>0.01. USD/JPY from 162.70 to 162.90 is 20 pips.</td></tr>
      <tr><td>Pipette</td><td>The extra digit, one tenth of a pip.</td></tr>
      <tr><td>Standard lot</td><td>100,000 units of the base currency.</td></tr>
      <tr><td>Mini / micro</td><td>10,000 / 1,000 units.</td></tr>
    </table>
    <div class="callout">On EUR/USD, in a dollar account, one micro lot is worth 0.10 dollars per pip. One standard lot is worth 10 dollars per pip.</div>`,
    notes: "Work one example on the board: 8 micro lots, 25 pips, 0.10 dollars per pip = 20 dollars. Gold is not this formula. Say that now."
  },
  {
    session: "1. Market basics",
    kicker: "Live example · XAUUSD daily",
    title: "Gold is measured in dollars per ounce",
    image: "charts/xauusd-1d.png",
    alt: "TradingView daily chart of XAUUSD captured 31 December 2026",
    caption: "TradingView, OANDA gold spot daily, captured 31 December 2026 at 15:06 UTC. Last price on the capture: 3,593.655. The sell/buy quotes shown are 3,593.500 and 3,593.660.",
    html: `<ul>
      <li>XAUUSD is the dollar price of one troy ounce of gold.</li>
      <li>A move from 3,590 to 3,600 is 10 dollars, not 10 forex pips.</li>
      <li>The chart shows a decline from the area above 4,600 in September toward the mid-3,500s by late December, with a bounce in early December that failed to hold.</li>
      <li>Read the broker’s ounce size before any size calculation. A common contract is 100 ounces, and some brokers differ.</li>
    </ul>`,
    notes: "Do not let students reuse the EUR/USD pip shortcut on gold. Ask: if one lot is 100 ounces and price rises 2 dollars, the profit is 200 dollars before costs."
  },
  {
    session: "1. Market basics",
    kicker: "Beginner",
    title: "Sessions and the spread",
    html: `<div class="grid-2">
      <div>
        <ul>
          <li>Sydney and Tokyo: AUD, NZD, and JPY are more active.</li>
          <li>London: EUR and GBP volume rises, spreads usually tighten.</li>
          <li>New York: USD data, and the London overlap is the deepest window.</li>
          <li>The FOMC statement is usually 2:00 p.m. New York time.</li>
        </ul>
      </div>
      <div class="card">
        <h3>Spread drill</h3>
        <p>On the EUR/USD capture, sell 1.05814 and buy 1.05834. The spread is 0.00020, or 2 pips. A new long starts behind by that cost.</p>
      </div>
    </div>
    <div class="callout">A long trade closes at the bid. A short trade closes at the ask. The stop is hit by the closing price, not by the last trade you hoped to see.</div>`,
    notes: "Daylight saving moves London and New York. Tokyo does not use it. Have students convert 2:00 p.m. New York to their own clock before the advanced FOMC session."
  },

  {
    session: "2. Risk and orders",
    kicker: "Beginner",
    title: "Four orders, then stop",
    html: `<ol class="steps">
      <li>Market order: fill now, at the available price. It can slip.</li>
      <li>Limit order: buy below, or sell above, only at your price or better. It may never fill.</li>
      <li>Stop order: becomes a market order when price trades the stop. Used for protection and for breakout entry.</li>
      <li>Stop-loss and take-profit: the two orders that close the trade. Write both before the entry.</li>
    </ol>
    <div class="callout warn">A stop can fill worse than its level in a fast market. The planned loss is a plan. News and the weekend open can gap through it.</div>`,
    notes: "Demo the difference between a buy limit and a buy stop. Buy limit sits below price. Buy stop sits above price."
  },
  {
    session: "2. Risk and orders",
    kicker: "Beginner",
    title: "Leverage changes margin, and size changes the loss",
    html: `<p class="lead">Required margin = notional value / leverage. Profit and loss = price move × position size.</p>
    <ul>
      <li>EUR/USD at 1.1000, one standard lot, notional 110,000 dollars.</li>
      <li>At 1:50, margin is 2,200 dollars. At 1:100, margin is 1,100 dollars.</li>
      <li>A 10-pip move is still about 100 dollars on that lot, either way.</li>
    </ul>
    <div class="callout">Higher leverage is dangerous when it is used to open a larger position than the stop can afford.</div>`,
    notes: "US retail caps have been 50:1 on majors and 20:1 on other pairs. Other countries differ. Teach the formula, then the broker’s actual cap."
  },
  {
    session: "2. Risk and orders",
    kicker: "Beginner",
    title: "Size the trade from the stop",
    html: `<ol class="steps">
      <li>Choose the invalidation on the chart.</li>
      <li>Measure the stop in pips, or in dollars on gold.</li>
      <li>Choose the money the demo account will risk. A class drill can use 1 percent.</li>
      <li>Size = money at risk / loss per unit if the stop is hit.</li>
      <li>If the correct size is smaller than the platform minimum, skip the trade.</li>
    </ol>
    <p>Example: 2,000 dollar demo, 1 percent risk = 20 dollars. EUR/USD stop 25 pips. Micro lot loses 2.50 dollars at that stop. Size = 8 micro lots.</p>`,
    notes: "Make every student compute one size before the chart sessions. Wrong size is the failure mode that ends accounts before strategy matters."
  },
  {
    session: "2. Risk and orders",
    kicker: "Check",
    title: "Beginner gate",
    html: `<p>Do not start strategy names until the class can do these without notes:</p>
    <ul>
      <li>Name base and quote on EUR/USD and USD/JPY.</li>
      <li>Count pips on both pairs.</li>
      <li>Give the pip value of a micro lot of EUR/USD.</li>
      <li>Explain why leverage does not change the loss on a fixed lot.</li>
      <li>Size a position from equity, risk, and stop distance.</li>
      <li>Say which price closes a long trade.</li>
    </ul>`,
    notes: "If the gate fails, repeat sessions 1 and 2. Advanced vocabulary on top of weak arithmetic produces confident mistakes."
  },

  {
    session: "3. Price structure",
    kicker: "Intermediate",
    title: "Mark swings before you mark a strategy",
    html: `<ol class="steps">
      <li>Choose one timeframe and stay on it until the mark is finished.</li>
      <li>A swing high is a high with lower highs on both sides.</li>
      <li>A swing low is a low with higher lows on both sides.</li>
      <li>An uptrend makes higher highs and higher lows.</li>
      <li>A downtrend makes lower highs and lower lows.</li>
      <li>A range rotates between a ceiling and a floor.</li>
    </ol>`,
    notes: "Different timeframes produce different swings. Say the timeframe every time a student says trend."
  },
  {
    session: "3. Price structure",
    kicker: "Live example · EUR/USD 4-hour",
    title: "The same pair, a closer timeframe",
    image: "charts/eurusd-4h.png",
    alt: "TradingView 4-hour chart of EURUSD captured 31 December 2026",
    caption: "TradingView, FXCM EUR/USD 4-hour, captured 31 December 2026 at 15:07 UTC. Last price on the capture: 1.05828.",
    html: `<ul>
      <li>From late November the 4-hour chart shows a sequence of lower highs into the 1.058 area.</li>
      <li>There are pauses, including the shelf around 1.070 in the second half of December, then another leg down.</li>
      <li>Class task: mark the last three swing highs and the last three swing lows. Do not name an order block yet.</li>
    </ul>`,
    notes: "Let students disagree on a minor swing. Then set a rule: on this exercise, a swing needs a clear turn on the 4-hour chart, not every small candle."
  },
  {
    session: "3. Price structure",
    kicker: "Intermediate",
    title: "Support and resistance, step by step",
    html: `<ol class="steps">
      <li>Find a zone where price turned more than once. Use a zone, not a single tick.</li>
      <li>Support is a zone where buying recently stopped a decline.</li>
      <li>Resistance is a zone where selling recently stopped a rise.</li>
      <li>A close through the zone puts the old role in question. A later return is the retest.</li>
      <li>Broken support can act as resistance. Broken resistance can act as support.</li>
      <li>Invalidation sits beyond the zone, not inside the noise of the zone.</li>
    </ol>`,
    notes: "Round numbers attract orders. They are locations, not automatic trades. On the EUR/USD daily capture, 1.1000 and 1.0800 are examples of figures the class can see price react near."
  },
  {
    session: "3. Price structure",
    kicker: "Intermediate",
    title: "Supply and demand, step by step",
    html: `<ol class="steps">
      <li>Find a fast departure: several strong candles leaving a small base.</li>
      <li>The base before a rally is a demand zone. The base before a drop is a supply zone.</li>
      <li>Draw the zone from the base, including the wicks the class agrees belong to that base.</li>
      <li>The first return to a fresh zone is the study case. A zone that has already been traded through is weaker.</li>
      <li>Buy the return to demand only if the higher-timeframe structure still allows a long.</li>
      <li>Sell the return to supply only if the higher-timeframe structure still allows a short.</li>
      <li>Invalidation is a close beyond the far side of the zone.</li>
    </ol>
    <div class="callout">Supply and demand, support and resistance, and later the order block, often mark the same area. Teach the overlap. Do not treat them as three separate reasons to double the size.</div>`,
    notes: "Fresh versus tested is the point students skip. A zone that price has already sliced through is not the same zone."
  },
  {
    session: "3. Price structure",
    kicker: "Live example · dollar index",
    title: "The dollar can rise while EUR/USD falls",
    image: "charts/dxy-1d.png",
    alt: "TradingView daily chart of the US dollar index captured 31 December 2026",
    caption: "TradingView, TVC US Dollar Index daily, captured 31 December 2026 at 15:07 UTC. Last price on the capture: 107.109.",
    html: `<ul>
      <li>DXY is a basket, heavily weighted to the euro. It is a summary, and it is not every dollar pair.</li>
      <li>On this capture the dollar index rose from the September low near 98 toward 107, while EUR/USD fell over the same months.</li>
      <li>Class task: put the EUR/USD daily chart beside this one and say whether the dollar move and the euro move agree.</li>
    </ul>`,
    notes: "This is the bridge to fundamentals without leaving the chart. A stronger dollar basket and a weaker EUR/USD are the same story seen from two sides, on this sample."
  },
  {
    session: "3. Price structure",
    kicker: "Intermediate",
    title: "What actually moves a pair",
    html: `<div class="grid-2">
      <div class="card"><h3>Rate path</h3><p>The market prices the expected central-bank path before the meeting. A hike can still weaken a currency if the path was already priced, or if the tone after the hike is softer.</p></div>
      <div class="card"><h3>Data surprise</h3><p>Inflation, jobs, and growth matter when they change that path. Compare the actual number with the consensus, and record revisions.</p></div>
      <div class="card"><h3>Risk and funding</h3><p>In a scramble for dollars, the dollar can rise even when US news is poor. Name the pair. Do not say “the dollar” without a chart.</p></div>
      <div class="card"><h3>Gold’s two links</h3><p>XAUUSD tends to feel a stronger dollar and a higher real yield. Those links are tendencies. Check both on the same clock.</p></div>
    </div>`,
    notes: "Point students to the written notes for FOMC, yields, and MOVE if the course continues into the Fed project. For this deck, the chart skill comes first."
  },

  {
    session: "4. Liquidity and structure",
    kicker: "Advanced · vocabulary",
    title: "SMC and ICT are families of names",
    html: `<p class="lead">ICT means Inner Circle Trader, the teaching name used by Michael Huddleston. SMC, smart money concepts, is the wider community version of the same family. The words overlap. The definitions drift between schools.</p>
    <ul>
      <li>This class uses one definition per term, written on the slide.</li>
      <li>SMC is mostly a price method: structure, liquidity, blocks, gaps.</li>
      <li>ICT adds time: kill zones, the midnight open, and session models.</li>
      <li>Neither name is evidence that a trade will work. Each setup still needs a stop and a size.</li>
    </ul>`,
    notes: "Students often arrive with mixed definitions from videos. Write the class definition on the board and use only that definition in exercises."
  },
  {
    session: "4. Liquidity and structure",
    kicker: "Advanced",
    title: "Break of structure, step by step",
    html: `<ol class="steps">
      <li>Mark the trend on the chosen timeframe.</li>
      <li>In an uptrend, the reference is the last swing high. In a downtrend, the reference is the last swing low.</li>
      <li>A break of structure, BOS, is a candle close beyond that swing in the direction of the trend.</li>
      <li>A wick through the swing, with a close back inside, is not a BOS in this class.</li>
      <li>After a BOS, the trend is treated as intact. The next study is the pullback, not a chase of the breakout candle.</li>
      <li>Invalidation of the continuation idea is a later close back through the swing that the pullback was supposed to defend.</li>
    </ol>`,
    notes: "Insist on candle close. Wick-only breaks are where students invent BOS that the next candle erased."
  },
  {
    session: "4. Liquidity and structure",
    kicker: "Advanced",
    title: "CHoCH and market structure shift",
    html: `<div class="grid-2">
      <div>
        <h3>Change of character</h3>
        <ol class="steps">
          <li>In an uptrend, CHoCH is the first close below the last higher low.</li>
          <li>In a downtrend, CHoCH is the first close above the last lower high.</li>
          <li>CHoCH is a warning. It is not yet a confirmed new trend.</li>
        </ol>
      </div>
      <div>
        <h3>Market structure shift</h3>
        <ol class="steps">
          <li>MSS is the stricter version used in this class.</li>
          <li>Price first takes liquidity beyond a swing.</li>
          <li>Then it closes back through the opposite swing with displacement: strong bodies, little overlap.</li>
          <li>The shift is the close. The entry study comes on the pullback.</li>
        </ol>
      </div>
    </div>
    <div class="callout">Some SMC teachers use CHoCH for every first break against the trend. ICT material more often says market structure shift, and asks for displacement. This class marks CHoCH as the warning and MSS as the warning plus sweep plus displacement.</div>`,
    notes: "Draw both on one diagram. Students should leave able to say why a quiet close through a swing is weaker evidence than a sweep followed by displacement."
  },
  {
    session: "4. Liquidity and structure",
    kicker: "Diagram",
    title: "Continuation and the first warning",
    html: `<svg class="diagram" viewBox="0 0 900 280" role="img" aria-label="Uptrend with a break of structure and a later change of character">
      <polyline fill="none" stroke="#0f6e56" stroke-width="4" points="40,220 140,150 210,180 320,90 400,130 520,50 610,110 700,80 820,200"/>
      <circle cx="320" cy="90" r="5" fill="#1c2430"/><circle cx="520" cy="50" r="5" fill="#1c2430"/>
      <circle cx="400" cy="130" r="5" fill="#1c2430"/><circle cx="610" cy="110" r="5" fill="#1c2430"/>
      <text x="330" y="78" font-size="16">BOS</text>
      <text x="530" y="40" font-size="16">higher high</text>
      <text x="700" y="70" font-size="16">CHoCH close below the higher low</text>
      <text x="40" y="260" font-size="15" fill="#5c6758">Schematic, not a live chart. Higher highs and higher lows, then a close through the last higher low.</text>
    </svg>
    <p>Class rule: label the swing first, then the close, then the name. The name comes last.</p>`,
    notes: "Redraw this on a whiteboard with the class. Then find one BOS on the EUR/USD 4-hour capture. If the class cannot agree on the swing, the BOS label waits."
  },
  {
    session: "4. Liquidity and structure",
    kicker: "Advanced",
    title: "Buy-side and sell-side liquidity",
    html: `<ul>
      <li>Buy-side liquidity, BSL, is the pool of buy stops and breakout orders above an old high.</li>
      <li>Sell-side liquidity, SSL, is the pool of sell stops below an old low.</li>
      <li>A liquidity pool is any dense cluster: a prior day high, a session low, equal highs, a round number.</li>
      <li>The draw on liquidity is the pool price is currently travelling toward. Until that pool is reached, a pullback against the draw is not automatically a reversal.</li>
    </ul>
    <div class="callout">Stops are not visible on a retail chart. The class infers likely pools from obvious highs and lows. That inference can be wrong. It is a map, not a book of orders.</div>`,
    notes: "Avoid the claim that a bank must hunt a specific student’s stop. Teach the observable part: obvious levels are where many orders cluster, and price often trades through them."
  },
  {
    session: "4. Liquidity and structure",
    kicker: "Advanced",
    title: "Equal highs and equal lows, step by step",
    html: `<ol class="steps">
      <li>Find two or more swing highs at nearly the same price. That is EQH, equal highs.</li>
      <li>Find two or more swing lows at nearly the same price. That is EQL, equal lows.</li>
      <li>Mark the pool just beyond the equal level. Above EQH sits buy-side liquidity. Below EQL sits sell-side liquidity.</li>
      <li>Treat the equal level as a target and as a trap location, not as a wall that must hold.</li>
      <li>A sweep trades through the equal level and then closes back inside.</li>
      <li>A genuine break closes beyond the level and holds, with follow-through.</li>
      <li>Invalidation of a sweep idea is acceptance beyond the level: later closes that stay outside.</li>
    </ol>`,
    notes: "Retail language calls EQH a double top and EQL a double bottom. Teach both readings. The class does not fade every equal level. It waits for the sweep or the accepted break."
  },
  {
    session: "4. Liquidity and structure",
    kicker: "Diagram",
    title: "Equal lows, then a sweep",
    html: `<svg class="diagram" viewBox="0 0 900 280" role="img" aria-label="Equal lows swept and price reversing higher">
      <polyline fill="none" stroke="#1c2430" stroke-width="4" points="40,80 160,160 250,120 360,162 470,110 560,158 640,200 720,90 840,60"/>
      <line x1="140" y1="168" x2="580" y2="168" stroke="#8d2f2f" stroke-width="2" stroke-dasharray="6 6"/>
      <text x="150" y="190" font-size="16" fill="#8d2f2f">EQL, sell-side liquidity below</text>
      <text x="620" y="220" font-size="16">sweep</text>
      <text x="730" y="50" font-size="16">close back above, then higher</text>
      <text x="40" y="260" font-size="15" fill="#5c6758">Schematic. The equal lows are the pool. The sweep is the trade through and the failure to stay below.</text>
    </svg>`,
    notes: "After the diagram, open the live EUR/USD 4-hour chart and ask students to find any two lows at nearly the same price. If none are clean, say so. Do not force the pattern."
  },
  {
    session: "4. Liquidity and structure",
    kicker: "Advanced",
    title: "Sweep, grab, and inducement",
    html: `<div class="grid-3">
      <div class="card"><h3>Sweep</h3><p>Price trades through a level, fills the resting orders, and closes back inside the prior range.</p></div>
      <div class="card"><h3>Grab</h3><p>The fast wick version. A spike through the level and a reversal within a candle or two. Same idea, shorter clock.</p></div>
      <div class="card"><h3>Inducement</h3><p>A minor high or low left inside a leg, early enough to attract entries before price reaches the larger pool or zone beyond it.</p></div>
    </div>
    <ol class="steps">
      <li>Name the pool before the move.</li>
      <li>Wait for the trade through the pool.</li>
      <li>Wait for the close back inside, or for displacement the other way.</li>
      <li>Only then look for an entry zone on the pullback.</li>
      <li>If price accepts beyond the pool, the sweep idea is cancelled.</li>
    </ol>`,
    notes: "Inducement is easy to label after the fact. In class, mark it only when the minor swing is obvious before the larger level is reached."
  },
  {
    session: "4. Liquidity and structure",
    kicker: "Live lab",
    title: "Mark liquidity on the live 4-hour chart",
    live: { symbol: "FX:EURUSD", interval: "240" },
    html: `<ol class="steps">
      <li>Mark the last clear swing high and swing low.</li>
      <li>Mark any equal highs or equal lows.</li>
      <li>Say which pool is buy-side and which is sell-side.</li>
      <li>Find one place where price traded through a swing and closed back.</li>
      <li>Write the invalidation before anyone says long or short.</li>
    </ol>`,
    notes: "Use the captured 4-hour chart if the live frame fails. Grade the marks, not the prediction of the next candle."
  },

  {
    session: "5. Blocks and gaps",
    kicker: "Advanced",
    title: "Order block, step by step",
    html: `<ol class="steps">
      <li>Find displacement: a fast move that breaks structure.</li>
      <li>A bullish order block is the last down-close candle, or small cluster, before that bullish displacement.</li>
      <li>A bearish order block is the last up-close candle, or small cluster, before a bearish displacement.</li>
      <li>Draw the zone across that candle’s range. Some teachers use the body only. This class uses the full candle, high to low, and says so.</li>
      <li>The study entry is the return to the zone, in the direction of the displacement.</li>
      <li>A bullish block is invalid if price closes below the block low. A bearish block is invalid if price closes above the block high.</li>
      <li>If price slices through and structure breaks the other way, stop calling it a working order block. The next slide covers the failed block.</li>
    </ol>`,
    notes: "The institutional story is that large orders were placed in that last opposite candle. Teach the story as a story. The rule the class can check is the candle, the displacement, the return, and the invalidation."
  },
  {
    session: "5. Blocks and gaps",
    kicker: "Diagram",
    title: "Bullish order block",
    html: `<svg class="diagram" viewBox="0 0 900 280" role="img" aria-label="Last down candle before a rally, then a return to that candle">
      <rect x="250" y="120" width="36" height="70" fill="#8d2f2f"/>
      <rect x="300" y="70" width="36" height="90" fill="#0f6e56"/>
      <rect x="350" y="40" width="36" height="70" fill="#0f6e56"/>
      <rect x="400" y="30" width="36" height="50" fill="#0f6e56"/>
      <rect x="520" y="90" width="36" height="60" fill="#8d2f2f"/>
      <rect x="570" y="115" width="36" height="55" fill="#0f6e56"/>
      <rect x="230" y="118" width="190" height="78" fill="none" stroke="#0f6e56" stroke-width="2"/>
      <text x="250" y="215" font-size="16">last down candle = bullish order block</text>
      <text x="500" y="80" font-size="16">return to the block</text>
      <text x="40" y="40" font-size="16">displacement up</text>
      <text x="40" y="260" font-size="15" fill="#5c6758">Schematic. The block is defined by the candle before the displacement, not by any red candle on the chart.</text>
    </svg>`,
    notes: "Ask students to reject a red candle that was not followed by displacement. That rejection is the skill."
  },
  {
    session: "5. Blocks and gaps",
    kicker: "Advanced",
    title: "Fair value gap, step by step",
    html: `<ol class="steps">
      <li>Take three candles in a fast move.</li>
      <li>Bullish FVG: the high of candle 1 and the low of candle 3 do not overlap. The gap between them is the imbalance.</li>
      <li>Bearish FVG: the low of candle 1 and the high of candle 3 do not overlap.</li>
      <li>ICT names: a bullish gap is also called BISI. A bearish gap is also called SIBI. This class can use FVG and mention the other names once.</li>
      <li>Consequent encroachment is the midpoint of the gap.</li>
      <li>The study is a return into the gap, with the gap holding as support if bullish, or resistance if bearish.</li>
      <li>Invalidation is a close through the far side of the gap.</li>
    </ol>
    <div class="callout">A volume imbalance is smaller: candle bodies do not meet, while wicks still overlap. A liquidity void is a long one-way stretch, often several gaps stacked. Both are places price may revisit. Neither is an entry by itself.</div>`,
    notes: "Students mark every tiny gap. Limit the exercise to gaps created by displacement that also broke structure."
  },
  {
    session: "5. Blocks and gaps",
    kicker: "Diagram",
    title: "Three candles, one gap",
    html: `<svg class="diagram" viewBox="0 0 900 260" role="img" aria-label="Bullish fair value gap between candle one high and candle three low">
      <line x1="180" y1="70" x2="180" y2="190" stroke="#1c2430" stroke-width="2"/>
      <rect x="160" y="110" width="40" height="50" fill="#0f6e56"/>
      <line x1="280" y1="30" x2="280" y2="180" stroke="#1c2430" stroke-width="2"/>
      <rect x="260" y="40" width="40" height="120" fill="#0f6e56"/>
      <line x1="380" y1="40" x2="380" y2="120" stroke="#1c2430" stroke-width="2"/>
      <rect x="360" y="50" width="40" height="40" fill="#0f6e56"/>
      <rect x="200" y="90" width="160" height="20" fill="#e5f3ee" stroke="#0f6e56"/>
      <text x="430" y="105" font-size="16">gap: candle 1 high to candle 3 low</text>
      <text x="150" y="220" font-size="16">1</text>
      <text x="270" y="220" font-size="16">2</text>
      <text x="370" y="220" font-size="16">3</text>
      <text x="40" y="245" font-size="15" fill="#5c6758">Schematic bullish FVG. If the wicks overlap, there is no gap under this rule.</text>
    </svg>`,
    notes: "Have the class measure candle 1 high and candle 3 low on a live chart. If the prices overlap, they must say there is no FVG."
  },
  {
    session: "5. Blocks and gaps",
    kicker: "Advanced",
    title: "Breaker block, step by step",
    html: `<ol class="steps">
      <li>Start with an order block that price later violates.</li>
      <li>The violation should include a liquidity sweep of the swing that the block was defending, then a structure break the other way.</li>
      <li>A failed bullish order block becomes a bearish breaker. The zone flips from expected support to expected resistance.</li>
      <li>A failed bearish order block becomes a bullish breaker. The zone flips from expected resistance to expected support.</li>
      <li>Wait for price to return to the failed zone from the other side.</li>
      <li>The study entry is that return, in the new direction.</li>
      <li>Invalidation is a close back through the far side of the breaker, against the new direction.</li>
    </ol>`,
    notes: "Polarity flip is the sentence to drill. Broken support becomes resistance. The breaker is that idea with a stricter origin: a failed order block after a sweep."
  },
  {
    session: "5. Blocks and gaps",
    kicker: "Advanced",
    title: "Mitigation, rejection, and propulsion",
    html: `<div class="grid-3">
      <div class="card"><h3>Mitigation block</h3><p>Looks like a breaker, but the swing failed to sweep the prior high or low. This class treats it as the weaker relative. Same return idea, less evidence.</p></div>
      <div class="card"><h3>Rejection block</h3><p>The zone between long wick tips and the candle bodies at a swing extreme. The wicks show a rejection. A return into that wick range is the study.</p></div>
      <div class="card"><h3>Propulsion block</h3><p>A candle that reacts from an existing order block and then becomes a nearer zone of its own, used for continuation after the original block has already held.</p></div>
    </div>
    <div class="callout warn">Teach order block, FVG, and breaker until the class can mark them cleanly. Mitigation, rejection, and propulsion are second-pass names. Adding them early creates labels without rules.</div>`,
    notes: "If time is short, mention these three and do not drill them. The playbook later uses OB, FVG, breaker, and liquidity."
  },
  {
    session: "5. Blocks and gaps",
    kicker: "Advanced",
    title: "Dealing range, premium, discount, OTE",
    html: `<ol class="steps">
      <li>Anchor the dealing range from a significant swing low to a significant swing high. A wrong anchor moves every level.</li>
      <li>Equilibrium is the 50 percent midpoint.</li>
      <li>Discount is the lower half. Premium is the upper half.</li>
      <li>The location rule in this framework: look for longs in discount, and shorts in premium.</li>
      <li>OTE, optimal trade entry, is the 61.8 to 79 percent retracement of the impulse leg, measured from swing to swing.</li>
      <li>OTE is a location filter. It still needs structure, and it still needs invalidation beyond the swing that started the leg.</li>
    </ol>`,
    notes: "A long in premium is the location error this framework warns about. Show it on the EUR/USD decline: a late long after a small bounce is not a discount just because the candle is green."
  },
  {
    session: "5. Blocks and gaps",
    kicker: "Live lab",
    title: "Find one block and one gap",
    live: { symbol: "FX:EURUSD", interval: "240" },
    html: `<ol class="steps">
      <li>Find one displacement that broke structure.</li>
      <li>Mark the last opposite candle before it. That is the order-block candidate.</li>
      <li>Check the three candles of the displacement for a fair value gap.</li>
      <li>Say whether price has already returned to either zone.</li>
      <li>Write invalidation for each zone. If either mark is unclear, write “no clean example”.</li>
    </ol>`,
    notes: "Praise a clean no. Forcing a block onto a messy chart teaches the wrong habit."
  },

  {
    session: "6. ICT time and models",
    kicker: "Advanced",
    title: "Time filters: kill zones and the midnight open",
    html: `<table>
      <tr><th>Window</th><th>New York time used in this class</th><th>Use</th></tr>
      <tr><td>London kill zone</td><td>2:00–5:00 a.m.</td><td>First liquid window for many FX pairs</td></tr>
      <tr><td>New York AM</td><td>8:30–11:00 a.m.</td><td>US data and the cash open</td></tr>
      <tr><td>London close</td><td>10:00 a.m.–12:00 p.m.</td><td>Often a turn or a continuation check</td></tr>
      <tr><td>New York PM</td><td>1:30–4:00 p.m.</td><td>Afternoon delivery, thinner later</td></tr>
    </table>
    <ul>
      <li>The midnight open is the price at 00:00 New York. ICT uses it as the day’s anchor.</li>
      <li>A setup outside the class window is not forbidden by the market. It is outside this course’s time filter.</li>
      <li>Convert these hours when New York changes daylight saving. London changes on a different date.</li>
    </ul>`,
    notes: "ICT macros, such as 9:50–10:10 a.m. New York, are optional colour. Do not build the beginner-advanced course on macros."
  },
  {
    session: "6. ICT time and models",
    kicker: "Advanced",
    title: "Power of three, step by step",
    html: `<p class="lead">Power of three, also called AMD, is accumulation, manipulation, distribution. The first move of a day, session, or candle is often treated as the trap.</p>
    <ol class="steps">
      <li>Mark the open of the period: daily open, or the session open.</li>
      <li>Accumulation: price holds near the open and builds a range.</li>
      <li>Manipulation: price runs one side of that range, often through the open, and takes liquidity.</li>
      <li>Distribution: price expands the other way, which is the direction the model wants to study.</li>
      <li>A bullish day profile looks for the manipulation below the open, then expansion higher.</li>
      <li>A bearish day profile looks for the manipulation above the open, then expansion lower.</li>
      <li>Invalidation: the manipulation extreme is broken and price accepts beyond it.</li>
    </ol>`,
    notes: "This is a template, not a law. Some days trend from the open and never manipulate. The class must be allowed to say the profile did not appear."
  },
  {
    session: "6. ICT time and models",
    kicker: "Advanced",
    title: "Judas swing and turtle soup",
    html: `<div class="grid-2">
      <div class="card"><h3>Judas swing</h3><p>The false move early in a session, often through the midnight open or the Asian range, that sweeps liquidity before the session’s larger leg. The study is to wait for the failure of that first break, not to chase it.</p></div>
      <div class="card"><h3>Turtle soup</h3><p>A failed break of a prior significant high or low. Price takes the level, cannot continue, and snaps back. The entry is against the raid, with the stop beyond the raid extreme.</p></div>
    </div>
    <ol class="steps">
      <li>Name the level before London or New York opens.</li>
      <li>Let the first break happen.</li>
      <li>Require a close back inside, or a structure shift on the lower timeframe.</li>
      <li>Enter only after that evidence, with the stop beyond the sweep.</li>
      <li>If the break holds and extends, stand aside. The soup failed.</li>
    </ol>`,
    notes: "Turtle soup is older than ICT. Linda Raschke’s name is the source of the failed-breakout idea. ICT reframes it as a liquidity raid. Teach the price rule either way."
  },
  {
    session: "6. ICT time and models",
    kicker: "Advanced",
    title: "Silver Bullet, step by step",
    html: `<p>A time-boxed model. This class uses the New York window of 10:00–11:00 a.m. as the teaching window. ICT also describes 3:00–4:00 a.m. and 2:00–3:00 p.m. New York.</p>
    <ol class="steps">
      <li>Before the window, mark the draw on liquidity and the higher-timeframe bias.</li>
      <li>Inside the window, wait for a liquidity take.</li>
      <li>Wait for a structure shift with displacement.</li>
      <li>Mark the first fair value gap created by that displacement.</li>
      <li>The study entry is the return into that gap, in the direction of the shift.</li>
      <li>Stop goes beyond the sweep extreme, or beyond the gap if that is the written rule for the day. Pick one rule and keep it.</li>
      <li>If the window ends with no gap and no shift, there is no Silver Bullet. Write that down.</li>
    </ol>`,
    notes: "This is the cleanest ICT model to drill because the clock removes some discretion. It still fails. Count the days with no setup as successful applications of the rule."
  },
  {
    session: "6. ICT time and models",
    kicker: "Advanced",
    title: "SMT divergence, step by step",
    html: `<p class="lead">SMT compares two correlated markets. The crack is the signal. One market makes a new extreme, and the correlated market does not.</p>
    <ol class="steps">
      <li>Choose a pair of markets that usually move together. EUR/USD and GBP/USD are the FX example. Gold and silver are another. ES and NQ are the index example.</li>
      <li>Mark the same swing on both charts, on the same timeframe.</li>
      <li>Bearish SMT: one market makes a higher high, and the other fails to make a higher high.</li>
      <li>Bullish SMT: one market makes a lower low, and the other fails to make a lower low.</li>
      <li>SMT is evidence, not an entry. Wait for a sweep and a structure shift on the market you will actually trade.</li>
      <li>Invalidation: the lagging market later confirms the extreme, and the divergence disappears.</li>
    </ol>`,
    notes: "Open the GBP/USD capture next to EUR/USD. Both fell from September into December on these captures, so do not invent a divergence that the daily charts do not show. Use the live charts and look for a smaller swing disagreement."
  },
  {
    session: "6. ICT time and models",
    kicker: "Live example · GBP/USD daily",
    title: "A correlated chart, read beside EUR/USD",
    image: "charts/gbpusd-1d.png",
    alt: "TradingView daily chart of GBPUSD captured 31 December 2026",
    caption: "TradingView, FXCM GBP/USD daily, captured 31 December 2026 at 15:06 UTC. Last price on the capture: 1.27068.",
    html: `<ul>
      <li>GBP/USD and EUR/USD both declined from the September highs into late December on these captures.</li>
      <li>That agreement is correlation. It is not SMT.</li>
      <li>SMT would require one of them to take a swing high or low that the other refused, at the same time.</li>
      <li>Class task: on the live charts, compare the last swing low on both pairs. Say “agree” or “diverge”, and do not force a trade.</li>
    </ul>`,
    live: { symbol: "FX:GBPUSD", interval: "D" },
    notes: "If students call the shared decline a divergence, stop and restate the definition. Divergence is disagreement at the extreme."
  },
  {
    session: "6. ICT time and models",
    kicker: "Advanced",
    title: "Unicorn, CISD, and candle range theory",
    html: `<div class="grid-3">
      <div class="card"><h3>Unicorn</h3><p>A breaker and a fair value gap overlap in the same price window. Two marks agree on one zone. The stop can sit beyond that shared zone. Overlap is confluence, and confluence can still fail.</p></div>
      <div class="card"><h3>CISD</h3><p>Change in state of delivery. Price closes through the opening prices of the candles that built the previous leg. Used as an earlier shift cue after a sweep, before a full swing break.</p></div>
      <div class="card"><h3>CRT</h3><p>Candle range theory. Treat the prior higher-timeframe candle as a range. A purge of its high or low, then a close back inside, is the sweep logic on that candle.</p></div>
    </div>
    <div class="callout">Teach these after Silver Bullet and SMT. Each one is a combination of tools the class already marked: range, sweep, close, gap, breaker.</div>`,
    notes: "CISD definitions vary in the details of which opens count. If you drill it, write the exact candle rule on the board first."
  },
  {
    session: "6. ICT time and models",
    kicker: "Advanced",
    title: "Daily bias, step by step",
    html: `<ol class="steps">
      <li>Start on the daily chart. Mark the draw on liquidity: the pool price has not yet reached.</li>
      <li>Mark daily structure: last BOS, and whether the last warning was a CHoCH or an MSS.</li>
      <li>Note where price sits in the weekly range: premium or discount.</li>
      <li>Write one bias sentence: “The draw is the sell-side pool under last week’s low,” or the opposite.</li>
      <li>On the lower timeframe, take only models that point toward that draw.</li>
      <li>If the daily chart is in the middle of a range with no clear draw, the bias is neutral. Neutral means fewer trades.</li>
      <li>Rewrite the bias if price reaches the draw or if daily structure shifts.</li>
    </ol>`,
    notes: "Bias is a filter. It is allowed to be wrong. The review asks whether the student followed the bias rule, not whether the day closed in the hoped-for direction."
  },

  {
    session: "7. Other strategies",
    kicker: "Compare",
    title: "Classic strategies, same discipline",
    html: `<table>
      <tr><th>Strategy</th><th>Steps in brief</th><th>Invalidation</th></tr>
      <tr><td>Trend pullback</td><td>Mark the trend, wait for a pullback to a prior swing or moving average, enter with the trend.</td><td>Close through the swing that defined the trend.</td></tr>
      <tr><td>Range fade</td><td>Mark floor and ceiling, fade the edge, target the other side.</td><td>Close and hold outside the range.</td></tr>
      <tr><td>Breakout and retest</td><td>Wait for a close outside the range, then a return that holds the old edge.</td><td>Close back inside the range.</td></tr>
      <tr><td>Moving-average filter</td><td>Use a 20 or 50 period average only as context for direction.</td><td>The average lags. It does not replace the swing stop.</td></tr>
    </table>
    <div class="callout">These classic methods and the SMC methods often describe the same pullback. A retest of broken resistance is the same event a breaker trader is waiting for. Teach the shared event, then the extra rule each school adds.</div>`,
    notes: "Students who already trade support and resistance should see that advanced names are often a stricter version of a retest, not a separate market."
  },
  {
    session: "7. Other strategies",
    kicker: "Compare",
    title: "What not to stack",
    html: `<ul>
      <li>Do not add size because support, demand, and an order block sit on the same price. That is one zone with three names.</li>
      <li>Do not take a long because RSI is low while daily structure is making lower lows, unless the written plan is a countertrend plan with a smaller size.</li>
      <li>Do not treat a fair value gap as a magnet that must fill today. Some gaps fill later. Some fail.</li>
      <li>Do not trade the first minute of CPI or FOMC as if the spread and the stop were normal.</li>
      <li>Do not change the definition of BOS in the middle of a losing week.</li>
    </ul>`,
    notes: "This slide is the culture slide. Repeat it at the start of the practical session."
  },
  {
    session: "7. Other strategies",
    kicker: "Gold and the Fed",
    title: "When the calendar outranks the pattern",
    html: `<ol class="steps">
      <li>Before an FOMC day, write the priced outcome: cut, hold, or hike.</li>
      <li>Record XAUUSD, the dollar, and the 2-year yield before 2:00 p.m. New York.</li>
      <li>Measure the statement window and the press-conference window separately. The second window can reverse the first.</li>
      <li>A chart pattern that forms inside those windows is lower quality until the spread normalises.</li>
      <li>MOVE, the Treasury volatility index, describes how wide the rates market expects yields to swing. It does not say whether gold will rise.</li>
    </ol>
    <p>The written notes in <span class="muted">forex-notes</span> carry the FOMC case study. Use them if this course continues into the Fed project.</p>`,
    notes: "On 9 December 2026 the Fed hiked to 4.00–4.25 percent. Reports described gold lower after the statement and higher after the press conference. Use that only as a reminder to split the windows, and send students to the sourced case study for the details."
  },

  {
    session: "8. One process",
    kicker: "Playbook",
    title: "Top-down sequence",
    html: `<ol class="steps">
      <li>Daily: bias, draw on liquidity, premium or discount.</li>
      <li>4-hour: structure, BOS or MSS, and the dealing range.</li>
      <li>1-hour or 15-minute: the pool, the sweep, the shift.</li>
      <li>Zone: order block, fair value gap, breaker, or the classic retest. One zone.</li>
      <li>Time: inside the session window the plan named.</li>
      <li>Risk: stop beyond invalidation, size from the stop, spread included.</li>
      <li>Management: target at the opposing pool, or stand aside if the target is too close to pay for the stop.</li>
      <li>Review: did the marks follow the definitions, regardless of profit or loss?</li>
    </ol>`,
    notes: "Walk one historical example slowly. If any step is missing, the setup is incomplete. Incomplete means no demo order."
  },
  {
    session: "8. One process",
    kicker: "Playbook",
    title: "The one-page checklist",
    html: `<table>
      <tr><th>Question</th><th>Write the answer</th></tr>
      <tr><td>Higher-timeframe bias?</td><td>Long, short, or neutral</td></tr>
      <tr><td>Draw on liquidity?</td><td>The pool price is travelling toward</td></tr>
      <tr><td>What was swept?</td><td>EQH, EQL, session high, session low, or none</td></tr>
      <tr><td>Structure shift?</td><td>Close, displacement, timeframe</td></tr>
      <tr><td>Entry zone?</td><td>One zone, with its high and low</td></tr>
      <tr><td>Invalidation?</td><td>The price that cancels the idea</td></tr>
      <tr><td>Size?</td><td>From money at risk and stop distance</td></tr>
      <tr><td>Event risk?</td><td>None, or observe only</td></tr>
    </table>`,
    notes: "Print this slide. Every practical exercise fills every row. A blank row is a no-trade."
  },
  {
    session: "8. One process",
    kicker: "Practice",
    title: "Homework after the course",
    html: `<ol class="steps">
      <li>Twenty swing maps on EUR/USD 4-hour, timeframe written on each.</li>
      <li>Ten equal-high or equal-low marks, each labelled swept or not swept.</li>
      <li>Ten order-block candidates, including three you reject and the reason.</li>
      <li>Ten fair value gaps, including the ones whose wicks actually overlap and therefore do not count.</li>
      <li>Five Silver Bullet windows, including windows with no setup.</li>
      <li>One written bias each morning for five sessions, scored later against the daily close.</li>
    </ol>
    <div class="callout">The rejected examples are part of the homework. A student who finds a setup on every chart has not learned the definition.</div>`,
    notes: "Collect the homework as charts with marks, not as profit screenshots. Profit on a demo week is not the graduation test."
  },
  {
    session: "8. One process",
    kicker: "Close",
    title: "What the class should keep",
    html: `<ul>
      <li>Read the pair, the pip, the spread, and the size before any pattern.</li>
      <li>Mark the swing before the name.</li>
      <li>Liquidity says where price may reach. Structure says whether direction changed. The zone says where the study entry sits. Time says when the class allows the attempt.</li>
      <li>Support, demand, and order blocks can be the same place. Count the risk once.</li>
      <li>Every strategy on these slides can fail. The stop is part of the strategy.</li>
    </ul>
    <div class="callout warn">These slides are a teaching aid. They are not a signal service, and they are not a promise that SMC, ICT, or any classic method has an edge in the next trade.</div>`,
    notes: "End by asking each student to teach one definition back to the room: pip value, BOS, EQL, order block, or breaker. If they can teach it, the course did its job."
  }
];
