# -FED-rate-prediction-_FOMC_XAUUSD-MOVE-analysis


Analyze whether the Federal Reserve is likely to cut, hold, or raise rates, and how XAUUSD tends to move around FOMC decisions.

## XAU Volume Heat Zones

`indicators/xau_volume_heat_zones.pine` is an original TradingView indicator. It builds a volume-at-price heatmap from recent bars, draws a smoothed point-of-control line, marks the nearest high-activity support and resistance zones, and prints BUY or SELL only after a candle closes on a zone retest in the direction of the trend EMA.

### Add it to TradingView

1. Open a TradingView chart, for example `XAUUSD` on the 1-hour or 4-hour timeframe.
2. Open **Pine Editor**.
3. Create a new indicator and replace the starter code with the contents of `indicators/xau_volume_heat_zones.pine`.
4. Save the script, then click **Add to chart**.

### First settings

- Lookback bars: `80`
- Price rows: `14`
- High-heat threshold: `0.62`
- Trend EMA: `50`

Watch the heatmap and the yellow POC line first. Use a closed bar to judge a support or resistance retest. This is an activity map, not a buy or sell system.
