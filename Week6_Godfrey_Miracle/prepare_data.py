# Rebuild sp500_clean.csv from the original CSV (same steps as the notebook)
import pandas as pd

df = pd.read_csv("S&P 500 Stock Prices 2014-2017.csv")
df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y")
df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

df["zero_volume"] = df["volume"] == 0
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["quarter"] = df["date"].dt.quarter

close = df.groupby("symbol")["close"]
df["price_change"] = close.diff()
df["daily_return"] = close.pct_change() * 100
df["daily_range"] = df["high"] - df["low"]
df["ma20"] = close.transform(lambda x: x.rolling(20).mean())
df["ma50"] = close.transform(lambda x: x.rolling(50).mean())
df["extreme_move"] = df["daily_return"].abs() > 25

df.to_csv("sp500_clean.csv", index=False)
print(df.shape, df["zero_volume"].sum(), df["extreme_move"].sum())