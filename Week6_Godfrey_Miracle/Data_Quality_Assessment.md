# Data-Quality Assessment: S&P 500 Stock Prices 2014-2017

**Source file:** S&P 500 Stock Prices 2014-2017.csv (original, unmodified)
**Prepared by:** Godfrey Miracle | AnalystLab Africa, Week 6

## 1. Structure checks
| Check | Result | Matches brief? |
|---|---|---|
| Rows and columns | 497,472 rows, 7 columns | Yes |
| Stock symbols | 505 | Yes |
| Trading dates | 1,007 (2 Jan 2014 to 29 Dec 2017) | Yes |
| Data types | `symbol` and `date` read as text, prices as decimals, `volume` as integer. `date` converted to a real date (month/day/year) | n/a |
| Duplicate symbol-date pairs | 0 | Yes |
| Ordering | Original file is ordered by date, then symbol. Sorted by symbol, then date before any calculation | n/a |

## 2. Missing values
| Column | Missing | Matches brief? |
|---|---|---|
| open | 11 | Yes |
| high | 8 | Yes |
| low | 8 | Yes |
| close, volume, symbol, date | 0 | n/a |

The 11 affected rows fall into three groups:

| Group | Rows | What is missing | Volume on those days |
|---|---|---|---|
| A | DHR (2016-01-12), O (2016-01-12), UA (2016-04-07), FTV (2016-07-01) | open, high, low | 0 |
| B | VRTX (2015-05-12), REGN (2015-06-09), WRK (2015-06-26), BHF (2017-07-26) | open, high, low | 569,747 / 12,135 / 100 / 3 |
| C | DHR, ES and O on 2015-07-17 | open only | Over 1 million each |

Group C is three different stocks failing on the same date, which points to a problem in the data feed that day. The cause of groups A and B cannot be determined from the file.

**Treatment:** all 11 rows were kept, because each has a closing price and returns depend on closes. Missing prices were left blank and were **not** replaced with zero. Affected measures (daily range, anything using open) are blank for those rows.

## 3. Zero-volume records
4 rows (DHR, O, UA, FTV), all in group A, with missing open, high and low. The closing price on those days is not a simple copy of the previous day's close (checked for DHR on 2016-01-12), so its origin is unknown.
**Treatment:** flagged in a `zero_volume` column and excluded from volume statistics, so the "lowest volume" is not just 0.

## 4. Unusual trading volume
Two group B rows have very small volumes (WRK 100 shares, BHF 3 shares) for stocks that normally trade far more. They were not removed. The cause cannot be determined from the file.

## 5. Incomplete stock histories
26 of 505 stocks have fewer than 1,007 rows (the shortest, APTV, has 18; others include DWDP 83, BHF 117 and BHGE 126). The other 479 have full histories. A stock may have joined or left the index during the period, changed ticker, or have gaps. The cause cannot be confirmed from the file.
**Treatment:** stocks with incomplete histories were excluded from market-wide rankings and from the five-stock comparison.

## 6. Extreme price moves
Daily returns were calculated per stock. The typical standard deviation is 1.63%, but the extremes reach -62.6% and +101.0%.
- **Flag rule:** any daily return above 25% up or down (a judgement call, about 15 standard deviations).
- **Result:** 39 daily moves across 30 stocks (CHK, WMB and NWL have 3 each; LNT, MRO and FL have 2 each; the other 24 stocks have 1).
- **Likely causes** (not confirmed from the file): corporate actions such as spin-offs, splits or special dividends (for example EBAY, NI and BAX), genuine news moves (for example AMD, NVDA), and one-day data glitches (LNT fell 49.4% on 19 May 2016, then rose 101.0% the next day).
- **Treatment:** rows kept and flagged in an `extreme_move` column. The 30 flagged stocks were excluded from market-wide rankings. Of the 479 full-history stocks, 452 remained.

## 7. Price adjustment and currency
- **Adjustment:** there is no adjusted close column. AAPL's prices look split-adjusted (opening near $79 on 2 Jan 2014), but adjustment cannot be confirmed for every stock, and dividends are not included. Returns are price-only.
- **Currency:** no currency column. Prices are assumed to be US dollars. This was not verified against source documentation.

## 8. Cleaning steps in order
1. Load the original CSV (never edited).
2. Convert `date` to a real date.
3. Sort by symbol, then date.
4. Flag zero-volume rows.
5. Add year, month and quarter.
6. Calculate daily price change, daily % return, daily range and 20 and 50-day moving averages, separately for each stock.
7. Flag extreme moves.
8. Save the working dataset as `sp500_clean.csv`. All steps are in `prepare_data.py`.

## 9. Remaining limitations
Results cover 2014 to 2017 only. Survivorship bias is possible because rankings use only stocks with a full history. The 25% threshold is a judgement call.