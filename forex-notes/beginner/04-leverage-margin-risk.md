# 04. Leverage, margin, and risk

## What leverage is

Leverage lets a position control a larger notional amount than the cash set aside for it. The cash set aside is **margin**.

```text
required margin = notional value in account currency / leverage
```

Leverage of 1:50 means margin is 1/50 of notional, or 2 percent. Leverage of 1:30 means margin is about 3.33 percent.

US rules for retail forex have long capped leverage at 50:1 on major pairs and 20:1 on other pairs. Other countries use different caps. The cap on your account is the one the broker applies, and it can be lower than the legal maximum.

## Worked margin example

EUR/USD at 1.1000. One standard lot is 100,000 euros.

```text
notional = 100,000 × 1.1000 = 110,000 dollars
```

| Leverage | Required margin |
| --- | --- |
| 1:20 | 5,500 dollars |
| 1:30 | about 3,667 dollars |
| 1:50 | 2,200 dollars |
| 1:100 | 1,100 dollars |

The position is still 100,000 euros. A 10-pip move is still about 100 dollars, whatever the leverage. Leverage changes how much cash is locked as margin. It does not change the profit or loss of a given position size.

Higher leverage becomes dangerous when it is used to open a larger position than the account can survive. The same 10-pip loss is harmless on a micro lot and severe on several standard lots.

## Free margin, margin level, and the stop-out

- **Equity** is balance plus or minus open profit and loss.
- **Used margin** is the margin locked by open positions.
- **Free margin** is equity minus used margin.
- **Margin level** is equity divided by used margin, as a percent.

If equity falls far enough, the broker can close positions. That forced close is a **margin call** or **stop-out**, depending on the broker’s wording. A stop-out is the broker protecting its loan of exposure. It is a poor substitute for your own stop, because it arrives after a large share of the account is already gone, and it can fill in a fast market.

## Risk first, size second

A simple study rule, used only as a calculation drill:

```text
money at risk = account equity × risk fraction
position size = money at risk / (stop distance × value per unit of stop distance)
```

### Example

- Demo equity: 2,000 dollars
- Risk fraction for the drill: 1 percent, so 20 dollars
- Pair: EUR/USD
- Stop: 25 pips
- Micro-lot pip value: 0.10 dollars

```text
risk per micro lot = 25 × 0.10 = 2.50 dollars
micro lots = 20 / 2.50 = 8
```

Eight micro lots are 8,000 euros, written as 0.08 on many platforms. If the stop is hit, the planned loss is about 20 dollars, plus spread and any slippage.

If the same trader ignores the stop and uses 1 standard lot, a 25-pip loss is about 250 dollars, which is 12.5 percent of the 2,000-dollar account. The chart idea can be the same. The size makes it a different trade.

## Risk of ruin, in plain language

A string of losses is normal even when a method has an edge. Five losses of 1 percent leave the account down about 5 percent. Five losses of 10 percent leave it down about 41 percent, because each loss is taken from a smaller balance:

```text
0.90^5 ≈ 0.59
```

Large risk per trade makes recovery harder. A 50 percent loss needs a 100 percent gain to get back to the starting balance.

## Leverage and news

Around FOMC, spreads widen and price can jump through a stop. The planned loss is a plan, not a guarantee. For event practice, use smaller size than a quiet-day drill, or stand aside and only record the prices. Standing aside is a valid decision.

## What to remember

- Leverage sets margin. Position size and the price move set profit and loss.
- Choose the stop from the market structure you are studying, then size the position so the stop costs a small, planned amount.
- Leave free margin. A fully margined account can be closed by a small adverse move.
- Demo size can be larger for learning clicks. The risk math should still be written down, so the habit exists before real money.

## Check

1. Notional is 50,000 dollars and leverage is 1:50. What margin is required?
2. Why does a 20-pip loss on one standard lot of EUR/USD stay near 200 dollars when leverage changes from 1:30 to 1:100?
3. Equity is 5,000 dollars. The drill risks 1 percent. The stop is 40 pips on EUR/USD, and one micro lot is worth 0.10 dollars per pip. How many micro lots?
4. An account falls 50 percent. What gain is required to return to the starting balance?

Write the answers in the practice log.
