
# Individual Contribution - Nathan Droussé

- GitHub username: `user-asus`
- Project: MarketPulse
- Team: IF3-T01

## 1. Dashboard development

My main task was to develop the interactive dashboard (Issue #5).

I used the data provider and financial functions already developed by the team to compare NVIDIA, AMD and the Nasdaq-100.

I separated the data processing from the dashboard layout to keep the code simple and readable.

I added a period selector with four options: 1, 3, 6 and 12 months. The performance indicators and the base-100 chart update when the user changes the period, without downloading the data again.

The dashboard also displays the data source, the frequency and the actual dates used for the comparison.

I worked on the following files:

- `src/app/dashboard.py`
- `src/app/market.py`
- `tests/test_market.py`
- `requirements.txt`

References:

- [Issue #5](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/5)
- [My pull request #13](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/13)
- [One-year dashboard](screenshots/01_dashboard_1_year.png)
- [Three-month dashboard](screenshots/02_dashboard_3_months.png)
- [Pull request creation](screenshots/07_pull_request.png)
- [Pull request approval and merge](screenshots/11_dashboard_approval.png)

## 2. Testing and error handling

Before starting my work, I had a problem creating the Python virtual environment in Codespaces. I installed the missing Python 3.12 venv package and checked that the existing 12 tests passed.

I added five unit tests to check period selection, performance calculations, missing data, insufficient data and chart generation.

I tested the dashboard with real Yahoo Finance data. I also simulated missing dates, insufficient observations and unavailable data to check the error handling.

After my changes:

- Python 3.12.3.
- 17 tests passed.
- Ruff checks passed.
- All 9 checked files were correctly formatted.

References:

- [Missing data simulation](screenshots/03_missing_data.png)
- [Insufficient data simulation](screenshots/04_insufficient_data.png)
- [Unavailable data simulation](screenshots/05_data_unavailable.png)
- [Local tests and Ruff checks](screenshots/06_tests_and_ruff.png)
- [CI tests after integration](screenshots/12_dashboard_ci_pytest.png)
- [CI Ruff checks after integration](screenshots/13_dashboard_ci_ruff.png)

## 3. CI review

I reviewed PR #14, which introduced the GitHub Actions workflow.

I checked the Python version, the workflow triggers and the automated tests. I also verified that the previous Node.js warnings had been fixed.

All 12 tests available at that stage passed, along with both Ruff checks.

I approved the pull request after checking these results.

References:

- [Issue #6](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/6)
- [My review of PR #14](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/14#pullrequestreview-6532530365)
- [Ruff results](screenshots/08_ci_ruff.png)
- [Pytest results](screenshots/09_ci_pytest.png)
- [Review approval](screenshots/10_ci_review.png)

## 4. Final integration review

I reviewed PR #15 and checked that the project could be installed and launched by following the README instructions.

I created a separate clone of the integration branch and installed the dependencies in a new virtual environment.

My results were:

- Python 3.12.3.
- No broken dependencies.
- 17 tests passed in 0.56 seconds.
- Ruff lint and formatting checks passed.

I launched the dashboard and tested the one-year and six-month periods. The performance indicators and the chart updated correctly.

I then approved and merged the pull request after checking the GitHub Actions results.

I also checked the final CI run on `main`. All 17 tests and both Ruff checks passed.

References:

- [Issue #7](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/7)
- [My review of PR #15](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/15#pullrequestreview-6537535864)
- [Clean clone validation](screenshots/14_integration_clean_clone.png)
- [One-year dashboard validation](screenshots/15_integration_dashboard_1_year.png)
- [Six-month dashboard validation](screenshots/16_integration_dashboard_6_months.png)
- [Integration CI results](screenshots/17_integration_ci.png)
- [Review and merge](screenshots/18_integration_review.png)
- [Final CI run](https://github.com/Lagouze/esilv-marketpulse-if3-t01/actions/runs/52403098527)
- [Final CI screenshot](screenshots/19_final_ci.png)

## 5. Known limitations

The dashboard depends on the availability of Yahoo Finance data.

The comparison uses common dates between the three financial series. If the same dates are missing from all three series, the alignment cannot detect them.
