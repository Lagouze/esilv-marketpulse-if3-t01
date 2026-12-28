# esilv-marketpulse-if3-t01
Final MarketPulse project - ESILV A4 - IF3 T01

## Project overview

MarketPulse compares the performance of NVIDIA (NVDA) and AMD (AMD) against the Nasdaq-100 (NDX) benchmark.

Market data is retrieved from Yahoo Finance at a daily frequency.

The interactive Dash dashboard allows users to select a period, compare base-100 performance charts, display period returns and measure relative performance against the benchmark.

## Project scope

See the [project scope](docs/PROJECT_SCOPE.md) for the financial specifications and project backlog.

## Installation

We work with Python 3.12 on GitHub Codespaces.

Before creating the virtual environment, make sure that
python3.12-venv is installed. If it is missing, run:

```bash
sudo apt update
sudo apt install python3.12-venv
```

Then create the virtual environment and install the dependencies:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the dashboard

Activate the virtual environment and run the application
from the root of the repository:

```bash
source .venv/bin/activate
python -m src.app.dashboard
```

The dashboard runs on port 8050.

In GitHub Codespaces, open the forwarded port 8050
in your browser.

Use the period selector to update the performance
indicators and the base-100 comparison chart.

## Project structure

- `src/data/`: get and prepare market data.
- `src/analytics/`: financial calculations.
- `src/app/`: dashboard.
- `tests/`: unit tests.
- `scripts/`: scripts for the project.
- `.github/workflows/`: continuous integration.

## Tests and code quality

Run the unit tests from the root of the repository:

```bash
python -m pytest -q
```

Install Ruff and check code quality and formatting:

```bash
python -m pip install ruff
ruff check .
ruff format --check .
```

## Continuous integration

GitHub Actions is used to automatically check code
quality, formatting and unit tests with Python 3.12.

The CI workflow is defined in `.github/workflows/ci.yml`.

## Known limitations

- Market data availability depends on Yahoo Finance.
- The application uses daily data, not real-time data.
- The dashboard focuses on NVIDIA, AMD and the Nasdaq-100.
- The application is intended for educational purposes.

## Project status

The core application is implemented and functional.
The dashboard, unit tests and code quality checks
have been validated in GitHub Codespaces.