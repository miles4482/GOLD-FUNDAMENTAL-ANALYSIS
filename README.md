# FED rate prediction and XAUUSD analysis

Analyze whether the Federal Reserve is likely to cut, hold, or raise rates, and how XAUUSD tends to move around FOMC decisions.

## XAU Balance Levels

`indicators/xau_balance_levels.pine` is an original TradingView indicator for mapping gold levels. It draws:

- a higher-timeframe balance line from the previous completed bar
- Fibonacci-style bands above and below that balance
- retracements and extensions from the latest confirmed swing
- nearby round-number prices

It is a separate script, written for this project. It is not a renamed copy of another published indicator.

### Add it to TradingView

1. Open a TradingView chart, for example `XAUUSD` on the 4-hour timeframe.
2. Open **Pine Editor**.
3. Create a new indicator and replace the starter code with the contents of `indicators/xau_balance_levels.pine`.
4. Save the script, then click **Add to chart**.

### First settings

- Balance timeframe: `Auto`
- Round step: `50` on gold
- Swing confirmation bars: `8`

Watch **Balance**, **Upper 0.382**, **Lower 0.382**, and the nearest round price first. Use a closed bar to judge a hold or a break. This is a level map, not a buy or sell signal.
