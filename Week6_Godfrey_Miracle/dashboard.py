# Page 1 of the dashboard: Market Overview
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv("sp500_clean.csv", parse_dates=["date"])
df["abs_return"] = df["daily_return"].abs()
picks = ["AAPL", "MSFT", "AMZN", "JPM", "XOM"]
symbols = sorted(df["symbol"].unique())

total_symbols = df["symbol"].nunique()
total_records = len(df)
start = df["date"].min().date()
end = df["date"].max().date()
avg_close = round(df[df["symbol"].isin(picks)]["close"].mean(), 2)

# Count stocks with a full 1,007-day history versus incomplete ones
rows_per_symbol = df.groupby("symbol").size().reset_index(name="records")
rows_per_symbol["history"] = "Incomplete"
rows_per_symbol.loc[rows_per_symbol["records"] == 1007, "history"] = "Full (1,007 days)"
history_counts = rows_per_symbol.groupby("history").size().reset_index(name="stocks")
fig = px.bar(history_counts, x="history", y="stocks", text="stocks", title="Stocks with full vs incomplete history")
def kpi(title, value):
    return html.Div([html.H4(title), html.H2(value)], style={"border": "1px solid #ccc", "padding": "10px", "width": "22%", "textAlign": "center"})

app = Dash(__name__)
app.layout = html.Div([
    html.H1("S&P 500 Market Intelligence Dashboard (2014-2017)"),
    dcc.Tabs([
        dcc.Tab(label="1. Market Overview", children=[
            html.Div([kpi("Total stock symbols", total_symbols),
                      kpi("Total trading records", f"{total_records:,}"),
                      kpi("Date range", f"{start} to {end}"),
                      kpi("Avg close, selected stocks ($)", avg_close)],
                     style={"display": "flex", "gap": "10px", "marginTop": "20px"}),
            dcc.Graph(figure=fig),
        ]),
                dcc.Tab(label="2. Price Performance", children=[
            html.Div([
                dcc.Dropdown(id="stock", options=symbols, value="AAPL", clearable=False, style={"width": "200px"}),
                dcc.DatePickerRange(id="dates", min_date_allowed=start, max_date_allowed=end, start_date=start, end_date=end),
            ], style={"display": "flex", "gap": "20px", "marginTop": "20px"}),
            dcc.Graph(id="price_chart"),
            dcc.Graph(id="ohlc_chart"),
            dcc.Graph(id="change_chart"),
        ]),
                dcc.Tab(label="3. Returns and Volatility", children=[
            html.Div([
                dcc.Dropdown(id="stocks3", options=symbols, value=picks, multi=True, style={"width": "500px"}),
                dcc.DatePickerRange(id="dates3", min_date_allowed=start, max_date_allowed=end, start_date=start, end_date=end),
            ], style={"display": "flex", "gap": "20px", "marginTop": "20px"}),
            dcc.Graph(id="return_line"),
            dcc.Graph(id="return_hist"),
            dcc.Graph(id="avg_return"),
            dcc.Graph(id="volatility"),
        ]),
                dcc.Tab(label="4. Trading Volume", children=[
            html.Div([
                dcc.Dropdown(id="stocks4", options=symbols, value=picks, multi=True, style={"width": "500px"}),
                dcc.DatePickerRange(id="dates4", min_date_allowed=start, max_date_allowed=end, start_date=start, end_date=end),
            ], style={"display": "flex", "gap": "20px", "marginTop": "20px"}),
            dcc.Graph(id="volume_line"),
            dcc.Graph(id="volume_avg"),
            dcc.Graph(id="volume_extremes"),
            dcc.Graph(id="volume_scatter"),
        ]),
    ]),
])
@app.callback(
    Output("price_chart", "figure"),
    Output("ohlc_chart", "figure"),
    Output("change_chart", "figure"),
    Input("stock", "value"),
    Input("dates", "start_date"),
    Input("dates", "end_date"),
)
def update_page2(stock, start_date, end_date):
    d = df[(df["symbol"] == stock) & (df["date"] >= start_date) & (df["date"] <= end_date)]
    f1 = px.line(d, x="date", y=["close", "ma20", "ma50"], title=stock + ": close and moving averages")
    f2 = px.line(d, x="date", y=["open", "high", "low", "close"], title=stock + ": open, high, low and close")
    f3 = px.bar(d, x="date", y="price_change", title=stock + ": daily price change ($)")
    return f1, f2, f3

@app.callback(
    Output("return_line", "figure"),
    Output("return_hist", "figure"),
    Output("avg_return", "figure"),
    Output("volatility", "figure"),
    Input("stocks3", "value"),
    Input("dates3", "start_date"),
    Input("dates3", "end_date"),
)
def update_page3(stocks, start_date, end_date):
    d = df[df["symbol"].isin(stocks) & (df["date"] >= start_date) & (df["date"] <= end_date)]
    f1 = px.line(d, x="date", y="daily_return", color="symbol", title="Daily percentage return")
    f2 = px.histogram(d, x="daily_return", color="symbol", nbins=80, barmode="overlay", opacity=0.6, title="Return distribution")
    stats = d.groupby("symbol")["daily_return"].agg(["mean", "std"]).reset_index()
    f3 = px.bar(stats, x="symbol", y="mean", title="Average daily return (%)")
    f4 = px.bar(stats, x="symbol", y="std", title="Volatility: std of daily returns (%)")
    return f1, f2, f3, f4

@app.callback(
    Output("volume_line", "figure"),
    Output("volume_avg", "figure"),
    Output("volume_extremes", "figure"),
    Output("volume_scatter", "figure"),
    Input("stocks4", "value"),
    Input("dates4", "start_date"),
    Input("dates4", "end_date"),
)
def update_page4(stocks, start_date, end_date):
    d = df[df["symbol"].isin(stocks) & (df["date"] >= start_date) & (df["date"] <= end_date)]
    d = d[~d["zero_volume"]]
    f1 = px.line(d, x="date", y="volume", color="symbol", title="Trading volume (shares)")
    avg = d.groupby("symbol")["volume"].mean().reset_index()
    f2 = px.bar(avg, x="symbol", y="volume", title="Average daily volume (shares)")
    ext = d.groupby("symbol")["volume"].agg(["max", "min"]).reset_index()
    f3 = px.bar(ext, x="symbol", y=["max", "min"], barmode="group", title="Highest and lowest volume days (shares)")
    f4 = px.scatter(d, x="volume", y="abs_return", color="symbol", title="Volume vs size of daily move (%)")
    return f1, f2, f3, f4
app.run(debug=True)