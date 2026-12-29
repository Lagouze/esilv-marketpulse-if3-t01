import math

import yfinance as yf

CANONICAL_TO_YAHOO = {
    "NVDA": "NVDA",
    "AMD": "AMD",
    "NDX": "^NDX",
}


def fetch_yahoo_prices(canonical_ticker):
    """Download one year of daily prices and remove the invalid ones."""
    symbol = CANONICAL_TO_YAHOO[canonical_ticker]
    if canonical_ticker == "NDX":
        auto_adjust = False
    else:
        auto_adjust = True
    data = yf.download(
        symbol,
        period="1y",
        interval="1d",
        auto_adjust=auto_adjust,
        progress=False,
    )
    if data.empty:
        raise ValueError(f"No data found for {canonical_ticker}")
    prices = []
    for date, row in data.sort_index().iterrows():
        close = float(row[("Close", symbol)])
        if not math.isfinite(close):
            continue
        if close <= 0:
            continue
        prices.append(
            {
                "date": date.strftime("%Y-%m-%d"),
                "ticker": canonical_ticker,
                "close": close,
            }
        )
    if not prices:
        raise ValueError(f"No valid prices for {canonical_ticker}")
    return prices
