# 06. Risk process and review

Advanced market reading does not remove the beginner arithmetic. It adds event risk, overlap, and a review that can change the process.

## Limits, written as numbers

Before any demo campaign, write:

- Maximum money at risk on one idea
- Maximum money at risk across ideas that share a dollar or gold exposure
- Maximum number of open ideas
- A daily loss limit that stops new demo entries
- A rule for event days: observe only, or a smaller size than the quiet-day limit

If a limit is hit, the session is over. The review happens after the close, not during the next candle.

## Event risk

FOMC, CPI, and payrolls can jump price through a stop. The planned loss assumes a fill near the stop. On those days the fill can be worse. The process choices are:

- No position, full observation table
- Smaller size, wider recognition that slippage is part of the result
- A position opened only after the press-conference window, if the study question is the next-day drift rather than the release

The third choice is a different hypothesis. Label it. Do not mix release trades and next-day trades in one result column.

## Overlap

List open exposures as currencies and as gold, not only as ticket names.

- Long XAUUSD and short EUR/USD can both be a short-dollar view, or they can conflict if gold is rising for a real-yield reason while the dollar is firm.
- Long EUR/USD and long GBP/USD share a short-dollar component and add a euro and sterling component.

Write the net view. Size the net view.

## Review cadence

**After each event:** complete the reaction line the same day, while the timestamps are easy to recover.

**Each week:** count rule breaks, not only profit and loss. A week with two broken stops and a profit is a process failure.

**Each quarter, or every eight meetings:** update the event-study summary. Ask whether the path rule still matches the documents, and whether any meeting was excluded after the outcome was known. If an exclusion rule must change, restart the summary or show results both ways.

## What “advanced” means here

Advanced means you can:

- Read the FOMC package in order and separate the decision from the path
- Define hawkish and dovish against market pricing, in writing, before the release
- Measure XAUUSD in two windows and check yields and the dollar
- Place MOVE as a volatility state, using the prior close
- Keep a meeting table that another person could refill from the sources
- Keep size, stops, and event rules independent of the story

It does not mean a forecast is owed on every meeting. “The pricing is balanced, and the call is withheld” is a complete research sentence.

## Final check

Take the next scheduled FOMC date from the [Fed calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm). Without placing a trade, write:

1. The current target range, from the latest statement
2. The documents that meeting will release
3. The windows you will record
4. Your path-surprise rule
5. The risk rule for that day: observe only, or the smaller demo limit

Then read the [December 2026 case study](case-study-december-2026.md) and compare your blank table with the worked example.
