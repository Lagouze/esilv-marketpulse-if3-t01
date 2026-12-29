# Individual Contribution — Orane Delaroche

- GitHub username: `oranedlrch`
- Project: MarketPulse
- Team: IF3-T01
- Responsibilities: Continuous integration, final integration,
  documentation and reproducibility.

## 1. Continuous integration

I implemented the GitHub Actions continuous integration
workflow for MarketPulse.

My contribution included:

- Creating the `.github/workflows/ci.yml` workflow.
- Automating unit tests and code quality checks.
- Updating GitHub Actions to Node.js 24-compatible versions.
- Verifying successful CI execution.

References:

- [Issue #6](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/6)
- [Pull Request #14](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/14)
- [PR metadata](github/PR-14.json)
- [CI results](github/PR-14-checks.txt)

## 2. Final integration and documentation

I contributed to the final integration of MarketPulse
by completing the README documentation, including
setup and validation instructions.

I also participated in verifying that the application
could be installed and executed from a separate clone.

References:

- [Issue #7](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/7)
- [Pull Request #15](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/15)
- [PR metadata](github/PR-15.json)
- [CI results](github/PR-15-checks.txt)

## 3. Collaboration and code review

I reviewed Pull Request #13, which introduced the
MarketPulse dashboard.

My review addressed:

- Separation between data processing and visualization.
- Period selection and performance calculations.
- Missing and insufficient data handling.
- Chart generation and associated unit tests.
- Compatibility with the main branch through CI checks.

I approved the pull request for integration.

References:

- [Pull Request #13](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/13)
- [Review evidence](github/PR-13-review.json)

## 4. Release validation and reproducibility

The official version `v1.0.0` was validated using
a separate repository clone.

Validation results:

- Python 3.12.3.
- No broken dependencies.
- 17 unit tests passed.
- Ruff lint checks passed.
- All 9 checked files correctly formatted.
- Dashboard successfully launched.
- Dashboard visualization captured.

References:

- [Version v1.0.0](https://github.com/Lagouze/esilv-marketpulse-if3-t01/tree/v1.0.0)
- [Clean clone validation](reproducibility/clean-clone-validation.txt)
- [Official release validation](reproducibility/v1.0.0-validation.txt)
- [Dashboard screenshot](screenshots/dashboard-validation.png)

## 5. Contribution summary

My individual contribution focused on automated quality
checks, continuous integration, documentation,
collaborative code review and final reproducibility.

These activities supported the delivery of a tested,
documented and reproducible version of MarketPulse.
