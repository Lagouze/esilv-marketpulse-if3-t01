from datetime import date

from dateutil.relativedelta import relativedelta

from src.analytics.analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from src.data.yahoo_provider import fetch_yahoo_prices


def load_market_data():
    """Load historical prices and align them on common dates."""
    nvda = fetch_yahoo_prices("NVDA")
    amd = fetch_yahoo_prices("AMD")
    ndx = fetch_yahoo_prices("NDX")

    aligned_nvda, aligned_amd, aligned_ndx = align_series(nvda, amd, ndx)

    warning = ""

    if (
        len(aligned_nvda) < len(nvda)
        or len(aligned_amd) < len(amd)
        or len(aligned_ndx) < len(ndx)
    ):
        warning = "Some data is missing. Only common dates are used."

    return aligned_nvda, aligned_amd, aligned_ndx, warning


def filter_period(prices, months):
    """Keep the prices within the selected period."""
    last_date = date.fromisoformat(prices[-1]["date"])
    start_date = last_date - relativedelta(months=months)
    selected_prices = []

    for row in prices:
        current_date = date.fromisoformat(row["date"])
        if current_date >= start_date:
            selected_prices.append(row)

    return selected_prices


def select_period(nvda, amd, ndx, months):
    """Select the same period for the three instruments."""
    nvda_period = filter_period(nvda, months)
    amd_period = filter_period(amd, months)
    ndx_period = filter_period(ndx, months)

    if len(nvda_period) < 2:
        raise ValueError("Not enough data for the selected period")

    return nvda_period, amd_period, ndx_period


def build_market_snapshot(nvda, amd, ndx, months):
    """Prepare the performance data for the dashboard."""
    nvda_period, amd_period, ndx_period = select_period(nvda, amd, ndx, months)

    nvda_return = calculate_period_return(nvda_period)
    amd_return = calculate_period_return(amd_period)
    ndx_return = calculate_period_return(ndx_period)

    nvda_relative = calculate_relative_performance(nvda_period, ndx_period)
    amd_relative = calculate_relative_performance(amd_period, ndx_period)

    nvda_base_100 = calculate_base_100(nvda_period)
    amd_base_100 = calculate_base_100(amd_period)
    ndx_base_100 = calculate_base_100(ndx_period)

    snapshot = {
        "start_date": nvda_period[0]["date"],
        "end_date": nvda_period[-1]["date"],
        "nvda_return": nvda_return,
        "amd_return": amd_return,
        "ndx_return": ndx_return,
        "nvda_relative": nvda_relative,
        "amd_relative": amd_relative,
        "nvda_base_100": nvda_base_100,
        "amd_base_100": amd_base_100,
        "ndx_base_100": ndx_base_100,
    }

    return snapshot
