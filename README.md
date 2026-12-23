# esilv-marketpulse-if3-t01
Final MarketPulse project - ESILV A4 - IF3 T01

## Project overview

The goal of MarketPulse is to compare two financial instruments
with the same benchmark.

We will use Yahoo Finance to get market data. The results will
be displayed in a Dash dashboard with performance indicators
and base-100 charts.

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

## Project structure

- `src/data/`: get and prepare market data.
- `src/analytics/`: financial calculations.
- `src/app/`: dashboard.
- `tests/`: unit tests.
- `scripts/`: scripts for the project.
- `.github/workflows/`: continuous integration.

## Project status

The project is still in development.
