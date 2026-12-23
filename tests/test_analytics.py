from src.analytics.analytics import (
    align_series,
    calculate_base_100,
    calculate_cumulative_returns,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)


def test_align_series():
    nvda = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 110.0},
        {"date": "2026-01-07", "ticker": "NVDA", "close": 120.0},
    ]
    amd = [
        {"date": "2026-01-05", "ticker": "AMD", "close": 200.0},
        {"date": "2026-01-06", "ticker": "AMD", "close": 210.0},
    ]
    ndx = [
        {"date": "2026-01-05", "ticker": "NDX", "close": 1000.0},
        {"date": "2026-01-06", "ticker": "NDX", "close": 1050.0},
        {"date": "2026-01-08", "ticker": "NDX", "close": 1080.0},
    ]
    a, b, c = align_series(nvda, amd, ndx)
    assert a == nvda[:2]
    assert b == amd
    assert c == ndx[:2]


def test_missing_dates():
    nvda = [{"date": "2026-01-05", "ticker": "NVDA", "close": 100.0}]
    amd = [{"date": "2026-01-06", "ticker": "AMD", "close": 200.0}]
    ndx = [{"date": "2026-01-05", "ticker": "NDX", "close": 1000.0}]
    error = False
    try:
        align_series(nvda, amd, ndx)
    except ValueError:
        error = True
    assert error


def test_daily_returns():
    prices = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 120.0},
        {"date": "2026-01-07", "ticker": "NVDA", "close": 108.0},
    ]
    returns = calculate_daily_returns(prices)
    assert len(returns) == 2
    assert returns[0]["date"] == "2026-01-06"
    assert round(returns[0]["value"], 2) == 20.0
    assert round(returns[1]["value"], 2) == -10.0


def test_cumulative_returns():
    data = [
        {"date": "2026-01-05", "ticker": "AMD", "close": 200.0},
        {"date": "2026-01-06", "ticker": "AMD", "close": 220.0},
        {"date": "2026-01-07", "ticker": "AMD", "close": 240.0},
    ]
    result = calculate_cumulative_returns(data)
    assert len(result) == 3
    assert result[0]["value"] == 0.0
    assert round(result[1]["value"], 2) == 10.0
    assert round(result[2]["value"], 2) == 20.0


def test_period_return():
    prices = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 90.0},
        {"date": "2026-01-07", "ticker": "NVDA", "close": 125.0},
    ]
    performance = calculate_period_return(prices)
    result = round(performance, 2)
    assert result == 25.0


def test_base_100():
    ndx = [
        {"date": "2026-01-05", "ticker": "NDX", "close": 1000.0},
        {"date": "2026-01-06", "ticker": "NDX", "close": 1050.0},
        {"date": "2026-01-07", "ticker": "NDX", "close": 950.0},
    ]
    values = calculate_base_100(ndx)
    expected = [100.0, 105.0, 95.0]
    assert len(values) == len(expected)
    for i in range(len(values)):
        result = round(values[i]["value"], 2)
        assert result == expected[i]


def test_relative_performance():
    nvda = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 100.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 115.0},
    ]
    amd = [
        {"date": "2026-01-05", "ticker": "AMD", "close": 200.0},
        {"date": "2026-01-06", "ticker": "AMD", "close": 210.0},
    ]
    ndx = [
        {"date": "2026-01-05", "ticker": "NDX", "close": 1000.0},
        {"date": "2026-01-06", "ticker": "NDX", "close": 1100.0},
    ]
    nvidia_perf = calculate_relative_performance(nvda, ndx)
    amd_perf = calculate_relative_performance(amd, ndx)
    assert round(nvidia_perf, 2) == 5.0
    assert round(amd_perf, 2) == -5.0


def test_zero_price():
    prices = [
        {"date": "2026-01-05", "ticker": "NVDA", "close": 0.0},
        {"date": "2026-01-06", "ticker": "NVDA", "close": 110.0},
    ]
    error = False
    try:
        calculate_period_return(prices)
    except ValueError:
        error = True
    assert error
