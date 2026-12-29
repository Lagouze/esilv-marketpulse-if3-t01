# MarketPulse project scope

## 1. Team

ESILV, A4 Financial Engineering, Python, Git and Linux. Our final project group is IF3, team T01 (TD group G03). Grégoire Mouro is our team representative and owns the GitHub repository.

| Name | GitHub | Work |
|---|---|---|
| Liel Karotchi | `liel2201` | M0 specifications, M2 data |
| Grégoire Mouro | `Lagouze` | M1 foundations, M2 analytics |
| Nathan Droussé | `user-asus` | M3 application and dashboard |
| Orane Delaroche | `oranedlrch` | M4 integration and release |

We will all take part in M5 (submission and defence).

We started preparing this scope on 22 December 2026. The submission date is 30 December 2026.

| Project information | Status |
|---|---|
| GitHub repository | [esilv-marketpulse-if3-t01](https://github.com/Lagouze/esilv-marketpulse-if3-t01) |
| Team approval of the scope | Approved by all four team members on 22 December 2026. |


## 2. Financial question

In the context of the growth of artificial intelligence, how do the stock market performances of NVIDIA and AMD compare with the Nasdaq-100 over one year?

We chose NVIDIA and AMD because they compete in the GPU and AI accelerator market. Both are part of the Nasdaq-100, so we can use this index to see how each stock performed compared with the wider market.

The application is mainly intended for financial engineering students who want to compare historical stock market performance.

## 3. Instruments and source

| Instrument | Internal ticker | Yahoo ticker | Market | Unit |
|---|---|---|---|---|
| NVIDIA | `NVDA` | `NVDA` | Nasdaq (US) | USD |
| AMD | `AMD` | `AMD` | Nasdaq (US) | USD |
| Nasdaq-100 (benchmark) | `NDX` | `^NDX` | Nasdaq index | Index points |

We will use Yahoo Finance with `yfinance`. Historical prices are available on Yahoo Finance for [NVIDIA](https://finance.yahoo.com/quote/NVDA/history/), [AMD](https://finance.yahoo.com/quote/AMD/history/) and the [Nasdaq-100](https://finance.yahoo.com/quote/%5ENDX/history/). We will check the date range when we download the data in M2.

## 4. Data

We will download daily prices for the three series over the last 12 months, using the same date range. We will use adjusted closing prices for the two stocks to account for splits and dividends. For the Nasdaq-100 we will use closing index levels. We will set and check the adjustment options in `yfinance` explicitly. Since the Nasdaq-100 is a price index, the comparison does not represent total returns with dividends reinvested for all three series.

We will keep only valid closing prices. There is no need to create rows for weekends or market holidays. If a date is missing from any of the three series, we will exclude that date from all three before comparing them. We will not use forward filling or interpolation.

If a download fails, a series is empty or fewer than two common observations remain, the application will show an error. If the data are incomplete but we can still make a comparison, we will show a warning and the actual dates used.

Each instrument will have its own list of dictionaries. We only need three fields from the TD07 and TD08 data format. Example of the data format:

```python
{
    "date": "2026-01-05",
    "ticker": "NVDA",
    "close": 100.0,
}
```

Dates are strings in `YYYY-MM-DD` format and closing prices are floats. The lists are sorted by date. We use `NDX` inside the application instead of `^NDX`. Open, high, low and volume are not needed for our calculations.

Liel will prepare the three lists. Grégoire will align them on the common dates and calculate the indicators.

## 5. Calculations and dashboard

The calculations are based on the closing prices after alignment. In the table, `P0` is the first price of the selected period, `Pt` is the current price, `Pprev` is the previous aligned price and `Plast` is the last price.

| Indicator | Calculation | Unit |
|---|---|---|
| Return between observations | `(Pt / Pprev - 1) * 100` | % |
| Period return | `(Plast / P0 - 1) * 100` | % |
| Cumulative performance | `(Pt / P0 - 1) * 100` | % |
| Base 100 | `Pt / P0 * 100` | Base 100 |
| Relative performance | `stock_return - benchmark_return` | Percentage points |

The return between observations can cover more than one day if there is a gap. We will check for zero denominators before dividing.

On the Dash page, we will show the data source, the names and tickers, the dates, the daily frequency and the units. Below this information we will display the return of each of the three instruments and the two differences in performance against the Nasdaq-100.

The main graph will show the three base-100 curves. They will all start at 100 on the first common date. Cumulative performance is the base-100 value minus 100, so we do not need a second graph for it.

The user will be able to select 1 month, 3 months, 6 months or 1 year. The graph and indicators will be recalculated for that period using the same common dates. Any data problem will be shown on the page.

## 6. Project structure

The structure was planned during M0 and updated after the final integration.

```text
README.md
requirements.txt
.gitignore
docs/
    PROJECT_SCOPE.md
    FINAL_SUBMISSION.md
    evidence/
src/
    data/
        yahoo_provider.py
    analytics/
        analytics.py
    app/
        market.py
        dashboard.py
tests/
    test_yahoo_provider.py
    test_analytics.py
    test_market.py
scripts/
    install.sh
    run.sh
.github/
    workflows/
        ci.yml
```

`src/data/` downloads and normalizes prices. `src/analytics/` aligns the data and does the calculations. In `src/app/`, `market.py` prepares the data for the selected period and `dashboard.py` displays the results. We will keep the financial formulas and Yahoo Finance calls out of the dashboard presentation code.

## 7. Backlog

The table lists the tasks in our [GitHub backlog](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues). Each Issue contains its acceptance criteria. The planned developers and reviewers are listed below.

| Task | Milestone | Developer | Reviewer | Acceptance criteria (summary) | Issue |
|---|---|---|---|---|---|
| T1 Project scope | M0 | Liel | Grégoire | Scope and Issues complete, scope linked in README | [#1](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/1) |
| T2 Foundations | M1 | Grégoire | Liel | New repo, access, working setup and reviewed PR | [#2](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/2) |
| T3 Yahoo Finance data | M2 | Liel | Grégoire | Three normalized series and offline data tests | [#3](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/3) |
| T4 Analytics | M2 | Grégoire | Liel | Common dates, correct calculations and tests | [#4](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/4) |
| T5 Dash application | M3 | Nathan | Orane | Working dashboard with three curves, KPI and period selection | [#5](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/5) |
| T6 CI | M4 | Orane | Nathan | Ruff and pytest checks on PRs | [#6](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/6) |
| T7 Final integration | M4 | Orane | Nathan | Clean clone works, final version identified | [#7](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/7) |
| T8 Submission and defence | M5 | All | Team review | Contribution links, CI and demonstration ready | [#8](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/8) |

Liel and Grégoire can prepare M0 and M1 in parallel. Before starting the features we need the agreed scope and the necessary foundations. Issue #3 comes before #4, then #5. Orane can start issue #6 once the foundations are available so later PRs can use the checks. Final integration follows the application and CI work. Nathan and Orane will be assigned to their Issues once they have joined the repository. We will coordinate changes to the README with Grégoire.

For each Issue, the developer starts from an up-to-date `main` and creates a branch. After coding and testing, the developer commits, pushes and opens a PR. We use `Closes #<issue number>` in the PR description when it completes the Issue. Another student reviews it. We merge only after the review and required checks pass, then update and test `main` again.

## 8. Running and testing the project

We use Python 3.12 on Linux or GitHub Codespaces, with `yfinance`, `dash`, `plotly`, `python-dateutil`, `pytest` and `ruff`. These commands were tested in GitHub Codespaces.
See the [README](../README.md#installation) for the installation prerequisites.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash scripts/run.sh
python -m pytest -q
ruff check .
ruff format --check .
```

The README will contain the final clone, installation and launch instructions. Pytest will use small local datasets with known expected results. We will test normalization, missing data, common dates, returns and base 100. CI must work without connecting to Yahoo Finance. We will test the Yahoo Finance download separately and run the application from a clean clone.

For the submission, we propose creating an annotated SemVer tag manually after the final review and successful checks. We will only automate tagging if required.

## 9. Limits of the project

Downloading prices from Yahoo Finance requires an internet connection. The automated tests run offline. Missing data, price adjustments and the choice of a price index can affect the comparison, so we will report the actual dates and any data limitations.

We depend on the M1 foundations and the data format agreed with Grégoire. We will not add Bloomberg, other data providers, volatility, Sharpe ratio, drawdown, correlation, trading strategies, price forecasts, Docker or remote deployment. We have not planned the optional PowerPoint.

## 10. Submission

We will submit the final repository URL, the link to this scope, examples of Issues and reviewed PRs, CI results and the launch commands. We will also demonstrate the dashboard. Each student will provide at least one link to a contribution or review and explain their work. We will include a screenshot of the final dashboard. The submitted version must run from a clean clone.

Course reference: ESILV MarketPulse Final Project, Common Scope V2.0 (6 December 2026), sections 2 to 7.2, and TD07 to TD12.
