# 03. Sessions, orders, and costs

## The week, not a single open

Forex trades through the weekday because financial centres hand the market to each other. Retail platforms usually open late Sunday and close late Friday, in US time. The exact minute depends on the broker. The weekend gap is real: a price on Friday’s close can reopen on Sunday at a different level, and a stop can fill at the reopen price.

Daylight saving time shifts London and New York hours. Tokyo does not use daylight saving. Read session times in UTC when you want a stable clock, and convert to your own time zone.

Approximate cash-market windows:

| Centre | Typical local hours | What is usually busier |
| --- | --- | --- |
| Sydney | Morning to afternoon, Australia | AUD and NZD |
| Tokyo | About 09:00–18:00 Japan time | JPY pairs |
| London | About 08:00–17:00 London time | EUR, GBP, and most majors |
| New York | About 08:00–17:00 New York time | USD pairs, US data, gold |

The London and New York overlap is the deepest window for the major pairs. In northern-hemisphere winter that overlap is roughly 13:00–17:00 UTC. In summer it starts about an hour earlier. Most US data, including the FOMC statement at 2:00 p.m. Eastern Time, land in or near this window.

Asian hours can be quieter for EUR/USD. Spreads can widen when liquidity is thin: late Friday, the hour around the daily rollover, and the minutes around a major release.

## Bid, ask, and spread

The **spread** is the ask minus the bid. It is the main visible cost of a retail FX trade.

```text
spread in pips = (ask − bid) / pip size
```

EUR/USD bid 1.10000, ask 1.10012. The spread is 1.2 pips if the platform shows pipettes.

You buy at the ask and sell at the bid. A long trade that does not move still loses the spread when you close it. A wider spread is a larger cost, and it also means a stop can be hit sooner, because the bid is the price that closes a long.

Spreads are usually tightest on majors in liquid hours, and wider on exotics, on gold around news, and in thin hours. A “zero spread” account often charges a commission instead. Add commission to the spread before you compare costs.

## Other costs

- **Commission**, if the account charges one.
- **Swap**, or rollover, if you hold past the broker’s daily cutoff. Swap can be a credit or a debit. It reflects the interest-rate gap between the two currencies, plus the broker’s terms. Gold swaps follow the broker’s metal financing rules.
- **Slippage**: the fill price differs from the price you saw. Slippage is larger in fast markets, including the first seconds after an FOMC statement.

## Order types

Learn these four before any strategy.

- **Market order**: buy or sell now, at the best available price. Use it when the fill matters more than the exact price. The fill can slip.
- **Limit order**: buy only at your price or better, or sell only at your price or better. A buy limit sits below the market. A sell limit sits above the market. The order may never fill.
- **Stop order**: becomes a market order when price reaches the stop. A buy stop sits above the market. A sell stop sits below the market. This is the usual tool for a protective stop and for entering on a break.
- **Stop-limit order**: triggers at the stop, then tries to fill only at the limit or better. It can protect price and still miss the fill.

A **stop-loss** is a stop order that closes a losing trade. A **take-profit** is a limit order that closes a winning trade. Place both only after you know the position size. A stop that is wider than the account can afford is not a risk plan.

## A small cost example

You buy 1 micro lot of EUR/USD. Spread is 1.2 pips. Pip value is 0.10 dollars.

```text
spread cost ≈ 1.2 × 0.10 = 0.12 dollars
```

That cost is small. The same 1.2-pip spread on 10 standard lots is:

```text
pip value = 10 × 10 = 100 dollars
spread cost ≈ 1.2 × 100 = 120 dollars
```

Size turns a small quote difference into a real cost. Measure cost in money, not only in pips.

## Practice on the platform, with no real money

On a demo account:

1. Find bid, ask, and spread on EUR/USD and on XAUUSD.
2. Place a small market order and close it. Record the two fills and the loss from the spread.
3. Place a buy limit below the market and a sell stop below a long position. Watch which one can fill.
4. Write down the broker’s trading hours, commission, and swap for EUR/USD.

## Check

1. You are long EUR/USD. Which price closes the trade, the bid or the ask?
2. Why can a stop fill at a worse price than the stop level during a news release?
3. A buy limit and a buy stop: which one sits above the current market?
4. Why does the London–New York overlap matter for a dollar pair?

Write the answers in the practice log.
