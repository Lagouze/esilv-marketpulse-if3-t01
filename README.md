# esilv-marketpulse-if3-t01
Final MarketPulse project - ESILV A4 - IF3 T01

## Project overview

The goal of MarketPulse is to compare two financial instruments
with the same benchmark.

We will use Yahoo Finance to get market data. The results will
be displayed in a Dash dashboard with performance indicators
and base-100 charts.

## Installation

We work with Python 3.12 on GitHub Codespaces.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

If ensurepip is missing, install python3.12-venv before creating
the virtual environment.

## Project structure

- `src/data/`: get and prepare market data.
- `src/analytics/`: financial calculations.
- `src/app/`: dashboard.
- `tests/`: unit tests.
- `scripts/`: scripts for the project.
- `.github/workflows/`: continuous integration.

## Project status

The project is still in development.
