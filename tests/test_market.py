import pytest

from src.app import market
from src.app.dashboard import build_figure
from src.app.market import (
    build_market_snapshot,
    filter_period,
    load_market_data,
)


def test_filter_period():
    prices = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-02-05", "ticker": "NVDA", "close": 110.0},
        {"date": "2026-03-05", "ticker": "NVDA", "close": 120.0},
    ]

    result = filter_period(prices, 1)

    assert result == prices[1:]


def test_market_snapshot():
    nvda = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 110.0},
    ]
    amd = [
        {"date": "2026-01-05", "ticker": "AMD", "close": 200.0},
        {"date": "2026-01-06", "ticker": "AMD", "close": 210.0},
    ]
    ndx = [
        {"date": "2026-01-05", "ticker": "NDX", "close": 1000.0},
        {"date": "2026-01-06", "ticker": "NDX", "close": 1010.0},
    ]

    snapshot = build_market_snapshot(nvda, amd, ndx, 1)

    assert snapshot["start_date"] == "2026-01-05"
    assert snapshot["end_date"] == "2026-01-06"

    assert round(snapshot["nvda_return"], 2) == 10.0
    assert round(snapshot["amd_return"], 2) == 5.0
    assert round(snapshot["ndx_return"], 2) == 1.0

    assert round(snapshot["nvda_relative"], 2) == 9.0
    assert round(snapshot["amd_relative"], 2) == 4.0


def test_incomplete_market_data(monkeypatch):
    nvda = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 105.0},
        {"date": "2026-01-07", "ticker": "NVDA", "close": 110.0},
    ]
    amd = [
        {"date": "2026-01-05", "ticker": "AMD", "close": 200.0},
        {"date": "2026-01-07", "ticker": "AMD", "close": 210.0},
    ]
    ndx = [
        {"date": "2026-01-05", "ticker": "NDX", "close": 1000.0},
        {"date": "2026-01-06", "ticker": "NDX", "close": 1005.0},
        {"date": "2026-01-07", "ticker": "NDX", "close": 1010.0},
    ]

    def fake_fetch(ticker):
        if ticker == "NVDA":
            return nvda
        if ticker == "AMD":
            return amd
        return ndx

    monkeypatch.setattr(market, "fetch_yahoo_prices", fake_fetch)

    a, b, c, warning = load_market_data()

    assert a == [nvda[0], nvda[2]]
    assert b == amd
    assert c == [ndx[0], ndx[2]]
    assert warning == "Some data is missing. Only common dates are used."


def test_not_enough_data():
    nvda = [{"date": "2026-01-05", "ticker": "NVDA", "close": 100.0}]
    amd = [{"date": "2026-01-05", "ticker": "AMD", "close": 200.0}]
    ndx = [{"date": "2026-01-05", "ticker": "NDX", "close": 1000.0}]

    with pytest.raises(ValueError, match="Not enough data for the selected period"):
        build_market_snapshot(nvda, amd, ndx, 1)


def test_build_figure():
    nvda = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 110.0},
    ]
    amd = [
        {"date": "2026-01-05", "ticker": "AMD", "close": 200.0},
        {"date": "2026-01-06", "ticker": "AMD", "close": 210.0},
    ]
    ndx = [
        {"date": "2026-01-05", "ticker": "NDX", "close": 1000.0},
        {"date": "2026-01-06", "ticker": "NDX", "close": 1010.0},
    ]

    snapshot = build_market_snapshot(nvda, amd, ndx, 1)
    figure = build_figure(snapshot)

    assert len(figure.data) == 3

    for trace in figure.data:
        assert len(trace.x) == 2
        assert len(trace.y) == 2
        assert trace.x[0] == "2026-01-05"
        assert trace.x[1] == "2026-01-06"
        assert trace.y[0] == 100.0
