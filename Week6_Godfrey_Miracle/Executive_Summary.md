# Executive Summary: S&P 500 Stock Market Performance (2014-2017)

**Prepared by:** Godfrey Miracle | AnalystLab Africa, Week 6, Data Analytics track

## Purpose
To analyse four years of daily S&P 500 stock data, compare how stocks performed, and give analysts an interactive dashboard to explore returns, volatility and trading volume. All results are historical (2 Jan 2014 to 29 Dec 2017) and are not predictions or investment advice.

## What was done
- Inspected and cleaned 497,472 daily records covering 505 stocks, and documented every data-quality decision.
- Calculated daily returns, moving averages, volatility and volume measures separately for each stock.
- Compared five stocks in detail (AAPL, MSFT, AMZN, JPM, XOM) and ranked 452 stocks with reliable data.
- Built a four-page interactive Plotly Dash dashboard and checked its figures against independent calculations.

## Key findings
1. **Outcomes varied widely.** AMZN rose 193.9% over the period, MSFT 130.2%, AAPL 114.2% and JPM 83.7%, while XOM fell 16.2% (price only, no dividends).
2. **Across the market, the best and worst performers were far apart.** AVGO (+387.9%) led and RRC (-79.1%) was the lowest. Several of the lowest ten were energy companies.
3. **Volatility does not show direction.** The most volatile stocks included both big winners (NFLX, MU) and big losers (RRC).
4. **Heavy trading goes with big price moves, in either direction.** Volume and the size of the daily move had a moderate relationship (Spearman 0.44 to 0.51), but volume says almost nothing about whether the price rose or fell.
5. **Share volume can mislead.** AMZN traded the fewest shares of the five but ranked second in dollar volume because its shares cost far more.

## Recommendations
1. **Compare stocks using percentage returns and volatility,** not share price or share volume.
2. **Run data-quality checks before ranking stocks,** and obtain adjusted prices and dividends before reporting long-term returns. 39 daily moves above 25% were found across 30 stocks, some of which look like corporate actions or data glitches.
3. **Treat unusually heavy volume as a prompt to review that day's price move,** not as a predictor of direction.

## Data quality in brief
All 4 checks in the brief were confirmed: 11 missing opens, 8 missing highs and lows, 4 zero-volume rows and no duplicates. 26 stocks have incomplete histories. Missing prices were left blank and not replaced with zero. Flagged stocks were excluded from rankings.

## Limitations
- Results cover 2014 to 2017 only and are not current market performance.
- Returns exclude dividends and price adjustments for splits cannot be confirmed for every stock.
- Rankings may be affected by survivorship bias.
- Correlation shows association, not cause and effect.
- Historical performance does not guarantee future returns.