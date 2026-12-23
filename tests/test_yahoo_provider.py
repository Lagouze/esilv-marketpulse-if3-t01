import pandas as pd
import pytest
import yfinance as yf

from src.data.yahoo_provider import fetch_yahoo_prices


def test_fetch_yahoo_prices(monkeypatch):
    data = pd.DataFrame(
        {("Close", "NVDA"): [100.0, 110.0]},
        index=pd.to_datetime(["2026-01-05", "2026-01-06"]),
    )

    def fake_download(*args, **kwargs):
        return data

    monkeypatch.setattr(yf, "download", fake_download)
    prices = fetch_yahoo_prices("NVDA")
    assert prices == [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 110.0},
    ]


def test_invalid_prices(monkeypatch):
    data = pd.DataFrame(
        {("Close", "NVDA"): [100.0, float("nan"), 0.0, -10.0, float("inf"), 110.0]},
        index=pd.date_range("2026-01-05", periods=6),
    )

    def fake_download(*args, **kwargs):
        return data

    monkeypatch.setattr(yf, "download", fake_download)
    prices = fetch_yahoo_prices("NVDA")
    assert prices == [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-10", "ticker": "NVDA", "close": 110.0},
    ]


def test_empty_data(monkeypatch):
    def fake_download(*args, **kwargs):
        return pd.DataFrame()

    monkeypatch.setattr(yf, "download", fake_download)
    with pytest.raises(ValueError, match="No data found for NVDA"):
        fetch_yahoo_prices("NVDA")


def test_no_valid_prices(monkeypatch):
    data = pd.DataFrame(
        {("Close", "NVDA"): [float("nan"), 0.0, -10.0]},
        index=pd.date_range("2026-01-05", periods=3),
    )

    def fake_download(*args, **kwargs):
        return data

    monkeypatch.setattr(yf, "download", fake_download)
    with pytest.raises(ValueError, match="No valid prices for NVDA"):
        fetch_yahoo_prices("NVDA")
