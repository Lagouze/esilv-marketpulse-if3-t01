# Individual Contribution - Liel Karotchi

- GitHub username: `Liel2201`
- Project: MarketPulse
- Team: IF3-T01
- Responsibilities: Project specifications and market data.

## 1. Project specifications and organization

My first task was to prepare the project scope (Issue #1). I defined the financial question, justified the choice of NVIDIA and AMD against the Nasdaq-100, and specified the data format and financial indicators.

I created the eight GitHub Issues, organized the milestones and documented the responsibilities of each team member. After M1 was merged, I linked the project scope in the README and updated the installation instructions to match our Python environment.

Grégoire reviewed my work before I merged PR #9 into `main`.

References:

- [Project scope](../../PROJECT_SCOPE.md)
- [Issue #1](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/1)
- [Pull Request #9](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/9)
- [Grégoire's review](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/9#pullrequestreview-6470955753)
- [Initial backlog](screenshots/01_8_issues.png)
- [Project scope approval and merge](screenshots/02_pr9_merged.png)

## 2. Yahoo Finance data acquisition

I developed the Yahoo Finance provider (Issue #3) using `yfinance` to download one year of daily prices for NVDA, AMD and NDX.

I mapped NDX to the Yahoo Finance symbol `^NDX` and normalized the data into lists of dictionaries containing date, ticker and close. I sorted the observations by date, removed invalid prices and handled empty datasets.

During my live test on 23 December 2026, I obtained 251 observations for each instrument, from 23 December 2025 to 22 December 2026.

References:

- [Issue #3](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/3)
- [Yahoo Finance provider](../../../src/data/yahoo_provider.py)
- [Provider commit](https://github.com/Lagouze/esilv-marketpulse-if3-t01/commit/5a5764decc17f8852f3d203251019c185ce0cb71)
- [Normalized data samples](screenshots/05_yahoo_samples.png)
- [Live data results](screenshots/06_yahoo_251_rows.png)

## 3. Tests and validation

I wrote four unit tests covering data normalization, invalid prices, empty datasets and datasets without valid prices. The tests use local data and replace the Yahoo Finance download function so they can run offline.

My local results were:

- 4 tests passed in 0.47 seconds.
- Ruff lint checks passed.
- All 4 checked files were correctly formatted.

Grégoire tested the provider independently and obtained 250 observations for each stock and 251 for NDX. He confirmed that the data format was compatible with his analytics module and approved PR #11.

I merged the pull request into `main`. Both Issues #1 and #3 were closed after integration.

References:

- [Unit tests](../../../tests/test_yahoo_provider.py)
- [Pull Request #11](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/11)
- [Grégoire's review](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/11#pullrequestreview-6471420771)
- [Local tests and Ruff checks](screenshots/07_yahoo_pytest_ruff.png)
- [Provider approval and merge](screenshots/08_pr11_merged.png)
- [Completed Issues](screenshots/09_issues_1_3_closed.png)

## 4. Collaboration and reviews

I reviewed two pull requests developed by Grégoire.

For PR #10, I identified problems with missing directories and the virtual environment setup. After the corrections, I tested the installation again in my own Codespace using Python 3.12.3. The dependencies were installed successfully and `pip check` reported no broken requirements.

For PR #12, I checked the alignment of the three series, the financial calculations and their compatibility with my data provider. I checked the base-100 normalization and the performance differences against the benchmark. I tested the pull request locally before approving it. All 12 project tests and both Ruff checks passed.

References:

- [My review of PR #10](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/10#pullrequestreview-6470641023)
- [Installation checks](screenshots/03_m1_pip_check.png)
- [Foundations review approval](screenshots/04_pr10_review.png)
- [My review of PR #12](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/12#pullrequestreview-6479615882)

## 5. Known limitations

Live data retrieval depends on Yahoo Finance availability. The stock prices are adjusted, while NDX uses closing index levels, so dividend treatment differs. The analytics module uses common dates to account for differences in available observations.