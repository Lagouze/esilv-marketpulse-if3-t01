# Individual Contribution - Grégoire Mouro

- GitHub username: `Lagouze`
- Project: MarketPulse
- Team: IF3-T01
- Responsibilities: Project foundations and financial analytics.

## 1. Project foundations

I created the GitHub repository and prepared the initial project structure.

My first task was to set up a common Python environment so that all team members could work with the same dependencies.

I worked on the following files:

- `README.md`
- `requirements.txt`
- `.gitignore`
- `scripts/install.sh`

I installed the dependencies and tested the installation in GitHub Codespaces with Python 3.12.

During his review, Liel identified two problems with the empty directories and the installation script. I corrected them before merging the pull request. He then tested the installation again in his own Codespace.

References:

- [Issue #2](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/2)
- [Pull Request #10](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/10)
- [Liel's review](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/10#pullrequestreview-6470641023)
- [Pull request and approval](screenshots/01_pull_request_10.png)

## 2. Financial analytics

Once the Yahoo Finance provider was ready, I developed the financial calculations.

I first aligned NVDA, AMD and NDX on their common dates to make sure that the performances could be compared over the same period.

I implemented the following calculations:

- Returns between consecutive observations.
- Cumulative returns.
- Return over the selected period.
- Base-100 normalization.
- Relative performance against the Nasdaq-100.

I also checked for empty series, insufficient common dates and zero prices where necessary.

The calculations are separated from the data provider and the dashboard so that they can be used and tested independently.

I worked on two files:

- `src/analytics/analytics.py`
- `tests/test_analytics.py`

References:

- [Issue #4](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/4)
- [Pull Request #12](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/12)
- [Analytics commit](https://github.com/Lagouze/esilv-marketpulse-if3-t01/commit/94230dd)
- [Analytics pull request](screenshots/02_pull_request_12.png)

## 3. Tests and validation

I wrote eight unit tests for the analytics module using small datasets with known expected results.

I tested the alignment, financial calculations and some error cases without using an internet connection.

After completing my work, I obtained the following results:

- 12 unit tests passed in 0.50 seconds.
- Ruff lint checks passed.
- All 6 checked files were correctly formatted.

I also tested the analytics functions with real Yahoo Finance data.

The three series had 250 common observations after alignment. All three base-100 series started at 100 on the same date.

Liel reviewed my calculations and ran the tests in his own Codespace before approving my pull request.

References:

- [Analytics tests](../../../tests/test_analytics.py)
- [Pull Request #12 and validation results](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/12)
- [Liel's review](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/12#pullrequestreview-6479615882)

### Final checks

Before submitting my contribution, I tested the project again in Codespaces.

- All 8 analytics tests passed in 0.04 seconds.
- All 17 project tests passed in 5.74 seconds.
- Ruff checks passed.
- All 13 checked files were correctly formatted.

I also downloaded new Yahoo Finance data. After alignment, the three series had 251 common observations and all started at 100 on 30 December 2025.

The period returns obtained during this test were:

| Instrument | Return |
|---|---:|
| NVDA | -25.00% |
| AMD | 121.49% |
| NDX | 9.01% |

The results are different from my first test because the downloaded data cover a different period.

Screenshots:

- [Analytics test results](screenshots/05_unit_tests.png)
- [Local checks](screenshots/06_local_checks.png)
- [Live data validation](screenshots/07_live_data.png)

## 4. Collaboration and reviews

I reviewed two pull requests developed by Liel.

For PR #9, I checked the initial project scope, the eight issues, the financial formulas and the data format. I also asked for a correction to the Python installation instructions before approving the pull request.

For PR #11, I tested the Yahoo Finance provider in my own Codespace. All four unit tests and both Ruff checks passed.

I downloaded the three financial series and obtained 250 observations for NVDA and AMD, and 251 for NDX.

This difference confirmed the need to align the three series before calculating their performances.

References:

- [My review of PR #9](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/9#pullrequestreview-6470955753)
- [My review of PR #11](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/11#pullrequestreview-6471420771)
- [Scope review](screenshots/03_code_review_9.png)
- [Data provider review](screenshots/04_code_review_11.png)

## 5. Known limitations

The comparison only uses dates available in all three series.

Stock prices are adjusted, while the Nasdaq-100 uses its closing index value. The comparison therefore does not represent total returns with dividends reinvested for all three instruments.