# S&P 500 Stock Market Performance and Business Intelligence Dashboard

**AnalystLab Africa | Data Analytics Internship | Week 6: S&P 500 Stock Market Performance, Statistical Analysis and Predictive Intelligence Platform (Track A)**

A Python analysis and four-page interactive Plotly Dash dashboard built on four years of daily S&P 500 stock prices (2014 to 2017). All results are historical and are not predictions or investment advice.

## Business problem
Financial researchers need to understand how stocks behaved over time: which ones returned the most, which were the most volatile and how trading volume related to price movement. Raw prices alone are misleading, because a $200 stock is not automatically better than a $50 stock, so the analysis uses percentage returns. The intended users are market analysts and research teams and the findings could support stock comparison and data-quality review before any ranking is published.

## Dataset
- Source: S&P 500 Stock Prices 2014-2017.csv, supplied by AnalystLab Africa. **The raw dataset is not redistributed in this repository.**
- 497,472 rows and 7 columns (symbol, date, open, high, low, close, volume)
- 505 stock symbols and 1,007 trading dates, from 2 Jan 2014 to 29 Dec 2017
- No currency column and no adjusted close. Prices are assumed to be US dollars.

## Tools
Python, Jupyter Notebook, pandas, NumPy, Plotly and Dash.

## Data preparation
- Dates converted to real dates; rows sorted by symbol, then date.
- Missing prices (open 11, high 8, low 8) left blank, not replaced with zero.
- 4 zero-volume rows flagged and excluded from volume statistics.
- 26 stocks with incomplete histories and 39 daily moves above 25% (across 30 stocks) flagged; these stocks are excluded from market-wide rankings, leaving 452 reliable stocks.
- Full details: `Data_Quality_Assessment.md`. All steps are in `prepare_data.py`.

## Data model and calculations
All calculations are done separately for each stock, in date order. Definitions are in `KPI_Definitions.md`.
- Daily percentage return = (today's close - yesterday's close) / yesterday's close x 100
- Total return = (last close - first close) / first close x 100
- Historical volatility = standard deviation of daily returns
- 20-day and 50-day moving averages = rolling mean of the close
- Dollar volume = close x volume (approximate)
- Five stocks compared in detail: AAPL, MSFT, AMZN, JPM and XOM

## Dashboard pages
1. **Market Overview:** total symbols, total records, date range, average close of the selected stocks, and full vs incomplete histories.
2. **Price Performance:** close with moving averages, open/high/low/close and daily price change, with a stock dropdown and date filter.
3. **Returns and Volatility:** daily returns, return distribution, average daily return and volatility, with multi-stock and date filters.
4. **Trading Volume:** volume trend, average volume, highest and lowest volume days, and volume vs size of daily move.

## How to run
1. Install Python 3, then the libraries: `pip install -r requirements.txt`
2. Place the AnalystLab-supplied CSV (S&P 500 Stock Prices 2014-2017.csv) in the same folder as the scripts.
3. Create the cleaned dataset: `python prepare_data.py`
4. Start the dashboard: `python dashboard.py`
5. Open http://127.0.0.1:8050 in a browser. Press Ctrl + C in the terminal to stop it.

## Dashboard preview
![Market Overview](Screenshots/dash_p1_overview.png)
![Price Performance](Screenshots/dash_p2_aapl.png)
![Returns and Volatility](Screenshots/dash_p3_returns.png)
![Trading Volume](Screenshots/dash_p4_volume.png)

## Key findings
1. From 2014 to 2017, AMZN rose 193.9%, MSFT 130.2%, AAPL 114.2% and JPM 83.7%, while XOM fell 16.2% (price only, no dividends).
2. Across 452 reliable stocks, AVGO (+387.9%) led and RRC (-79.1%) was the lowest. Several of the lowest ten were energy companies.
3. High volatility did not mean high or low returns: the most volatile stocks included big winners (NFLX, MU) and big losers (RRC).
4. Heavier trading went with bigger price moves (Spearman 0.44 to 0.51 for the five stocks) but not with a particular direction (correlation about 0).
5. Share volume misleads across stocks with different prices: AMZN traded the fewest shares of the five but ranked second in dollar volume.

## Recommendations
1. Compare stocks using percentage returns and volatility, not share price or share volume.
2. Run data-quality checks before ranking stocks, and obtain adjusted prices and dividends before reporting long-term returns.
3. Treat unusually heavy volume as a prompt to review that day's price move, not as a predictor of direction.

Full write-up: `Executive_Summary.md` and the notebook.

## Validation
1. Daily return hand-calculated for stock A (rows 1 and 2) and matched.
2. Total return hand-calculated for AAPL, MSFT, AMZN, JPM and XOM and matched.
3. A 20-day moving average for AAPL was checked against a manual average at two positions and matched.
4. Dashboard Page 1 figures match the notebook (505 symbols, 497,472 records, date range, average close).
5. Dashboard filters tested (stock selection and date range).
Evidence is in the `Screenshots/` folder.

## Assumptions and limitations
- Results cover 2014 to 2017 only and are not current market performance.
- Returns are price-only: no dividends are included.
- Prices appear at least partly split-adjusted (for example AAPL) but this cannot be confirmed for every stock.
- The 25% extreme-move threshold is a judgement call.
- Rankings may be affected by survivorship bias because only stocks with a full history are included.
- Correlation shows association, not cause and effect.
- Historical performance does not guarantee future returns.

## Folder contents
```
Week6_Godfrey_Miracle/
├── README.md
├── S&P 500 Stock Market Performance and Business Intelligence Analysis.ipynb
├── prepare_data.py
├── dashboard.py
├── requirements.txt
├── KPI_Definitions.md
├── Data_Quality_Assessment.md
├── Executive_Summary.md
└── Screenshots/
```

[Back to all projects](https://github.com/godfreymiracle-cmd/AnalystLab-Africa-Projects)

## Author
**Godfrey Miracle**
LinkedIn: https://www.linkedin.com/in/miracle-godfrey-815b60225/
GitHub: https://github.com/godfreymiracle-cmd

#AnalystLabAfrica