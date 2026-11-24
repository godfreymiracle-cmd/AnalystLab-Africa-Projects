# KPI Definition Sheet: S&P 500 Dashboard (2014-2017)

All KPIs describe historical data from 2 Jan 2014 to 29 Dec 2017. They are not predictions. Calculations are done separately for each stock symbol, in date order.

| KPI | Definition | Formula | Where used | Verified value |
|---|---|---|---|---|
| Total stock symbols | Number of distinct stock tickers in the dataset | Count of unique `symbol` | Page 1 | 505 |
| Total trading records | Number of stock-day rows | Count of rows | Page 1 | 497,472 |
| Date range | First and last trading date | Min and max of `date` | Page 1 | 2014-01-02 to 2017-12-29 |
| Average closing price (selected stocks) | Plain average of the closing price of AAPL, MSFT, AMZN, JPM and XOM | Mean of `close` | Page 1 | $189.42 |
| Full-history stocks | Stocks with a record for all 1,007 trading dates | Rows per symbol = 1,007 | Page 1 | 479 full, 26 incomplete |
| Daily price change | Change in closing price from the previous trading day, in dollars | close(today) - close(yesterday) | Page 2 | Hand-checked for stock A |
| Daily percentage return | Percentage change in closing price from the previous trading day | (close(today) - close(yesterday)) / close(yesterday) x 100 | Pages 2 and 3 | 1.2631% for stock A, row 2 |
| Daily trading range | Gap between the day's highest and lowest price | high - low | Notebook | Missing for 8 rows |
| 20-day and 50-day moving average | Average of the last 20 (or 50) closing prices | Rolling mean of `close` | Page 2 | Checked for AAPL |
| Total return | Percentage change in closing price from the first to the last day | (last close - first close) / first close x 100 | Notebook | AMZN +193.9%, MSFT +130.2%, AAPL +114.2%, JPM +83.7%, XOM -16.2% |
| Average daily return | Mean of the daily percentage returns | Mean of `daily_return` | Page 3 | AMZN 0.124%, MSFT 0.092%, AAPL 0.086%, JPM 0.069%, XOM -0.011% |
| Historical volatility | How much daily returns fluctuate | Standard deviation of `daily_return` | Page 3 | AMZN 1.86%, AAPL 1.43%, MSFT 1.37%, JPM 1.29%, XOM 1.13% |
| Average daily volume | Mean number of shares traded per day (zero-volume rows excluded) | Mean of `volume` | Page 4 | AAPL 45.2M, MSFT 30.7M, JPM 15.7M, XOM 12.3M, AMZN 3.9M |
| Dollar volume | Approximate money traded per day | close x volume | Notebook | AAPL highest of the five |
| Size of daily move | Daily return ignoring direction | Absolute value of `daily_return` | Page 4 | Used in volume correlation |
| Volume-move correlation | Strength of the link between volume and size of move | Spearman correlation | Notebook and Page 4 | 0.44 to 0.51 across the five stocks |

## Notes
- Volume counts shares traded, not money or company revenue.
- Returns are price-only; the dataset has no dividends or adjusted close.
- Rankings use the 452 stocks with a full history and no daily move above 25%.
- Zero-volume rows (4) are excluded from volume statistics.