# XAU Volume Heat Zones

`xau_volume_heat_zones.pine` is an original TradingView indicator for this project. It maps where recent gold activity clustered.

It draws:

- a heatmap of price rows, colored by how much recent activity landed in each row
- a smoothed point-of-control line through the busiest row
- the nearest high-heat support and resistance zones
- a trend EMA
- BUY and SELL marks only after a bar closes, when price retests a heat zone in the direction of the EMA

If a symbol has no volume, the script uses each bar's high-low range as the activity measure.

## Add it to TradingView

1. Open a chart, for example `XAUUSD` on the 1-hour or 4-hour timeframe.
2. Open **Pine Editor** from the Pine icon on the right side of the chart, or go to https://www.tradingview.com/pine/.
3. Create a new indicator and replace the starter code with the contents of `xau_volume_heat_zones.pine`.
4. Save the script, then click **Add to chart**.

## First settings

- Lookback bars: `80`
- Price rows: `14`
- High-heat threshold: `0.62`
- Trend EMA: `50`

Read the heatmap and the yellow POC line first. Treat BUY and SELL as context after the candle closes. If TradingView reports a calculation timeout, lower Lookback bars to `50` and Price rows to `10`.

This map describes recent activity. It does not predict the next move and it is not a profit system.
