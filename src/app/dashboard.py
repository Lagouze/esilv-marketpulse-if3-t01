import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.app.market import build_market_snapshot, load_market_data


def build_figure(snapshot):
    """Build the base 100 comparison chart."""
    figure = go.Figure()

    nvda_dates = []
    nvda_values = []

    for row in snapshot["nvda_base_100"]:
        nvda_dates.append(row["date"])
        nvda_values.append(row["value"])

    amd_dates = []
    amd_values = []

    for row in snapshot["amd_base_100"]:
        amd_dates.append(row["date"])
        amd_values.append(row["value"])

    ndx_dates = []
    ndx_values = []

    for row in snapshot["ndx_base_100"]:
        ndx_dates.append(row["date"])
        ndx_values.append(row["value"])

    figure.add_trace(
        go.Scatter(x=nvda_dates, y=nvda_values, mode="lines", name="NVIDIA (NVDA)")
    )

    figure.add_trace(
        go.Scatter(x=amd_dates, y=amd_values, mode="lines", name="AMD (AMD)")
    )

    figure.add_trace(
        go.Scatter(x=ndx_dates, y=ndx_values, mode="lines", name="Nasdaq-100 (NDX)")
    )

    figure.update_layout(
        title="Performance comparison - Base 100",
        xaxis_title="Date",
        yaxis_title="Base 100",
    )

    return figure


def build_error_dashboard(message):
    """Display an error when market data cannot be loaded."""
    app = Dash(__name__)

    app.layout = html.Div(
        [
            html.H1("MarketPulse"),
            html.H2("NVIDIA and AMD vs Nasdaq-100"),
            html.P("Source: Yahoo Finance"),
            html.H3("Data unavailable"),
            html.P(message),
        ]
    )

    return app


def build_dashboard(nvda, amd, ndx, warning):
    """Create the interactive dashboard."""
    app = Dash(__name__)

    app.layout = html.Div(
        [
            html.H1("MarketPulse"),
            html.H2("NVIDIA and AMD vs Nasdaq-100"),
            html.P("Source: Yahoo Finance"),
            html.P("Frequency: Daily"),
            html.P(warning),
            html.P("Select a period:"),
            dcc.Dropdown(
                id="period",
                options=[
                    {"label": "1 month", "value": 1},
                    {"label": "3 months", "value": 3},
                    {"label": "6 months", "value": 6},
                    {"label": "1 year", "value": 12},
                ],
                value=12,
                clearable=False,
            ),
            html.Div(id="performance"),
            dcc.Graph(id="comparison-chart"),
        ]
    )

    @app.callback(
        Output("performance", "children"),
        Output("comparison-chart", "figure"),
        Input("period", "value"),
    )
    def update_dashboard(months):
        try:
            snapshot = build_market_snapshot(nvda, amd, ndx, months)
        except ValueError as error:
            performance = [
                html.H3("Comparison unavailable"),
                html.P(str(error)),
            ]
            return performance, go.Figure()

        start_date = snapshot["start_date"]
        end_date = snapshot["end_date"]

        nvda_return = snapshot["nvda_return"]
        amd_return = snapshot["amd_return"]
        ndx_return = snapshot["ndx_return"]

        nvda_relative = snapshot["nvda_relative"]
        amd_relative = snapshot["amd_relative"]

        performance = [
            html.P(f"Period: {start_date} to {end_date}"),
            html.H3("Period returns"),
            html.P(f"NVIDIA (NVDA): {nvda_return:.2f}%"),
            html.P(f"AMD (AMD): {amd_return:.2f}%"),
            html.P(f"Nasdaq-100 (NDX): {ndx_return:.2f}%"),
            html.H3("Relative performance vs Nasdaq-100"),
            html.P(f"NVIDIA: {nvda_relative:.2f} percentage points"),
            html.P(f"AMD: {amd_relative:.2f} percentage points"),
        ]

        figure = build_figure(snapshot)

        return performance, figure

    return app


if __name__ == "__main__":
    try:
        nvda, amd, ndx, warning = load_market_data()
    except (ValueError, OSError) as error:
        app = build_error_dashboard(str(error))
    else:
        app = build_dashboard(nvda, amd, ndx, warning)

    app.run(host="0.0.0.0", debug=False)
