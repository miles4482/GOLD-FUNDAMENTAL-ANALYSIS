# XAU Balance Levels

Paste `xau_balance_levels.pine` into the TradingView Pine Editor, save it, and add it to the chart.

## What it shows

| Layer | Meaning |
| --- | --- |
| Balance | Average of the previous higher-timeframe high, low, and close |
| Upper / Lower bands | Balance plus or minus the previous range times 0.382, 0.500, 0.618, and 1.000 |
| Retrace | 0.382, 0.500, and 0.618 of the latest confirmed swing |
| Extend | 1.272 and 1.618 measured from the start of that swing |
| Round | Nearby prices on the chosen step, default 50 |

## Reading the chart

1. Use the 4-hour `XAUUSD` chart first.
2. Note Balance, Upper 0.382, Lower 0.382, and the nearest round price.
3. If price is above Balance, the upper band is the first resistance check.
4. If price is below Balance, the lower band is the first support check.
5. Treat a 4-hour close as the confirmation, then watch the next bar.

The balance map uses the previous completed higher-timeframe bar, so those levels stay fixed until that timeframe closes. Swing levels appear only after the swing is confirmed.
