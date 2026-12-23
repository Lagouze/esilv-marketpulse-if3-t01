def index_by_date(prices):
    indexed_prices = {}
    for row in prices:
        date = row["date"]
        indexed_prices[date] = row
    return indexed_prices


def align_series(nvda, amd, ndx):
    nvda_dates = index_by_date(nvda)
    amd_dates = index_by_date(amd)
    ndx_dates = index_by_date(ndx)
    common_dates = []
    for date in nvda_dates:
        if date in amd_dates and date in ndx_dates:
            common_dates.append(date)
    common_dates.sort()
    if len(common_dates) < 2:
        raise ValueError("Not enough common dates")
    aligned_nvda = []
    aligned_amd = []
    aligned_ndx = []
    for date in common_dates:
        aligned_nvda.append(nvda_dates[date])
        aligned_amd.append(amd_dates[date])
        aligned_ndx.append(ndx_dates[date])
    return aligned_nvda, aligned_amd, aligned_ndx


def calculate_daily_returns(prices):
    returns = []
    for i in range(1, len(prices)):
        previous = prices[i - 1]["close"]
        current = prices[i]["close"]
        if previous == 0:
            raise ValueError("Previous price is zero")
        result = (current / previous - 1) * 100
        returns.append(
            {
                "date": prices[i]["date"],
                "ticker": prices[i]["ticker"],
                "value": result,
            }
        )
    return returns


def calculate_cumulative_returns(prices):
    if not prices:
        raise ValueError("No prices available")
    first_price = prices[0]["close"]
    if first_price == 0:
        raise ValueError("First price is zero")
    cumulative = []
    for row in prices:
        performance = (row["close"] / first_price - 1) * 100
        cumulative.append(
            {
                "date": row["date"],
                "ticker": row["ticker"],
                "value": performance,
            }
        )
    return cumulative


def calculate_period_return(prices):
    if len(prices) < 2:
        raise ValueError("Not enough prices")
    start = prices[0]["close"]
    end = prices[-1]["close"]
    if start == 0:
        raise ValueError("First price is zero")
    return (end / start - 1) * 100


def calculate_base_100(prices):
    if not prices:
        raise ValueError("No prices available")
    initial = prices[0]["close"]
    if initial == 0:
        raise ValueError("First price is zero")
    base_100 = []
    for row in prices:
        value = row["close"] / initial * 100
        base_100.append(
            {
                "date": row["date"],
                "ticker": row["ticker"],
                "value": value,
            }
        )
    return base_100


def calculate_relative_performance(stock, benchmark):
    stock_return = calculate_period_return(stock)
    benchmark_return = calculate_period_return(benchmark)
    return stock_return - benchmark_return
