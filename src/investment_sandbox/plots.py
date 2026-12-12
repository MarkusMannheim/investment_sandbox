"""The notebook's charts, drawn with Plotly from runs of the model."""

from __future__ import annotations

import plotly.graph_objects as go
import plotly.io as pio
from plotly.subplots import make_subplots

from .explore import CASE, TECHNOLOGY
from .investment import appraise, exposure
from .simulate import Run

INK, MUTED, GRID = "#333333", "#708090", "#e5e5e5"
COLOUR = {"coal": "#333333", "ccgt": "#fb6542", "ocgt": "#fda58f", "battery_4h": "#375e97",
          "wind": "#3bb16a", "solar": "#ffbb00", "demand_response": "#708090"}
CASE_COLOUR = {"risk_neutral": "#708090", "cautious": "#fb6542", "tender": "#375e97"}
# The order technologies stack in, bottom to top
ORDER = ("coal", "ccgt", "ocgt", "battery_4h", "wind", "solar", "demand_response")
PANEL_HEIGHT = 240
EACH_RUN, DIFFERENCES = "Each run", "Differences between runs"
# A chart with no width set stretches to fill a wide screen
WIDTH, HEIGHT = 800, 450

# A chart drawn while its browser tab is hidden measures its text as zero and keeps those sizes, which clips its
# labels and piles up its legend, so the notebook renderers hold each chart until its tab is shown
DRAW_WHEN_SHOWN = ("(function () { return function () { var args = arguments; return new Promise(function (resolve) {"
                   " function draw() { resolve(Plotly.newPlot.apply(Plotly, args)); }"
                   " if (!document.hidden) { draw(); return; }"
                   " document.addEventListener('visibilitychange', function shown() {"
                   " if (document.hidden) { return; }"
                   " document.removeEventListener('visibilitychange', shown); draw(); }); }); }; })()(")


def _draw_when_shown(render):
    """Wrap a renderer so that a chart it sends to a hidden tab is drawn when the tab is shown."""
    def to_mimebundle(fig_dict):
        bundle = render(fig_dict)
        if "text/html" in bundle:
            bundle["text/html"] = bundle["text/html"].replace("Plotly.newPlot(", DRAW_WHEN_SHOWN, 1)
        return bundle
    return to_mimebundle


for _name in pio.renderers:
    if hasattr(pio.renderers[_name], "to_mimebundle"):
        pio.renderers[_name].to_mimebundle = _draw_when_shown(pio.renderers[_name].to_mimebundle)


def _finish(fig: go.Figure, height: int, unit: str, rows: int = 1) -> go.Figure:
    """Apply the house layout: no title, a fixed width, the unit on the value axis and the legend below."""
    fig.update_layout(
        template="plotly_white", width=WIDTH, height=height, margin=dict(l=10, r=10, t=30, b=10),
        font=dict(family="Open Sans, Arial, sans-serif", size=13, color=INK),
        legend=dict(orientation="h", x=0, y=-0.12 / rows, yanchor="top", traceorder="normal"),
        paper_bgcolor="white", plot_bgcolor="white", hovermode="x unified", modebar_remove=["lasso", "select"])
    fig.update_xaxes(gridcolor=GRID, tickformat="d")
    fig.update_yaxes(gridcolor=GRID, zerolinecolor=MUTED, title_text=unit, title_font_color=MUTED)
    return fig


def _panels(runs: dict[str, Run]) -> go.Figure:
    """One panel a run on a shared value axis, stacked down the page so that it reads on a phone."""
    fig = make_subplots(rows=len(runs), cols=1, shared_xaxes=True, shared_yaxes="all",
                        vertical_spacing=0.1 / len(runs) + 0.04,
                        subplot_titles=[CASE.get(name, name) for name in runs])
    fig.update_annotations(font_size=13, x=0, xanchor="left")
    return fig


def _stacked(runs: dict[str, Run], picks: dict, unit: str, scale: float = 1.0) -> go.Figure:
    """Stacked bars by technology and year, one panel a run, with buttons for the differences between runs."""
    fig = _panels(runs)
    names = list(runs)
    years = [y.year for y in runs[names[0]].years]
    values = {name: {(tech, hatch): [pick(y).get(tech, 0.0) / scale for y in result.years]
                     for tech in ORDER for hatch, pick in picks.items()} for name, result in runs.items()}
    panels = {EACH_RUN: [values[name] for name in names]}
    titles = {EACH_RUN: [CASE.get(name, name) for name in names]}
    if len(names) > 2:
        # Each run less the one before it, then the last less the first
        pairs = [*zip(names[1:], names), (names[-1], names[0])]
        panels[DIFFERENCES] = [{key: [a - b for a, b in zip(values[later][key], values[earlier][key])]
                                for key in values[later]} for later, earlier in pairs]
        titles[DIFFERENCES] = [f"{CASE.get(later, later)} minus {CASE.get(earlier, earlier).lower()}"
                               for later, earlier in pairs]
    for view, rows in panels.items():
        shown: set[str] = set()
        for row, bars in enumerate(rows, start=1):
            for (tech, hatch), series in bars.items():
                if not any(series):
                    continue
                # VS Code and Colab draw with plotly.js 2, which cannot read a + in a hover format, so the
                # differences carry their text with them
                signed = [f"{value:+,.0f}" if round(value) else "0" for value in series] if view == DIFFERENCES else None
                fig.add_trace(go.Bar(x=years, y=series, name=TECHNOLOGY[tech], legendgroup=f"{view} {tech}",
                                     marker=dict(color=COLOUR[tech], pattern_shape=hatch, pattern_fgcolor="white"),
                                     showlegend=tech not in shown, meta=view, visible=view == EACH_RUN,
                                     customdata=signed,
                                     hovertemplate="%{y:,.0f}" if view == EACH_RUN else "%{customdata}"),
                              row=row, col=1)
                shown.add(tech)
    if "/" in picks and any(result.contracts for result in runs.values()):
        fig.add_trace(go.Bar(x=[None], y=[None], name="Hatched: bought by tender",
                             marker=dict(color=MUTED, pattern_shape="/", pattern_fgcolor="white")), row=1, col=1)
    fig.update_layout(barmode="relative")
    _finish(fig, PANEL_HEIGHT * len(runs) + 110, unit, len(runs))
    if DIFFERENCES in panels:
        buttons = [dict(label=view, method="update",
                        args=[{"visible": [trace.meta in (view, None) for trace in fig.data]},
                              {f"annotations[{i}].text": text for i, text in enumerate(titles[view])}])
                   for view in panels]
        fig.update_layout(updatemenus=[dict(type="buttons", direction="right", buttons=buttons, showactive=True,
                                            x=1, xanchor="right", y=1, yanchor="bottom", pad=dict(b=26),
                                            bgcolor="white", bordercolor=GRID, font=dict(color=INK))])
    return fig


def capacity(runs: dict[str, Run]) -> go.Figure:
    """Plant in service each year, by technology."""
    return _stacked(runs, {"": lambda y: y.capacity_mw}, "MW in service")


def generation(runs: dict[str, Run]) -> go.Figure:
    """Energy supplied each year, by technology."""
    return _stacked(runs, {"": lambda y: y.generation_mwh}, "GWh supplied", scale=1e3)


def committed(runs: dict[str, Run]) -> go.Figure:
    """Megawatts committed each year by technology, with plant bought by tender hatched."""
    return _stacked(runs, {"": lambda y: y.built_mw, "/": lambda y: y.bought_mw}, "MW committed")


def _lines(runs: dict[str, Run], pick, unit: str, hover: str) -> go.Figure:
    """One line a run through a yearly figure, on a value axis from zero."""
    fig = go.Figure()
    for name, result in runs.items():
        fig.add_trace(go.Scatter(x=[y.year for y in result.years], y=[pick(y) for y in result.years],
                                 name=CASE.get(name, name), mode="lines+markers",
                                 line=dict(color=CASE_COLOUR.get(name, INK), width=2.5), hovertemplate=hover))
    fig.update_yaxes(rangemode="tozero")
    return _finish(fig, HEIGHT, unit)


def prices(runs: dict[str, Run]) -> go.Figure:
    """The average price paid for a megawatt hour in each year of each run."""
    return _lines(runs, lambda y: y.price_paid, "$/MWh", "$%{y:,.0f}")


def emissions(runs: dict[str, Run]) -> go.Figure:
    """The emissions from a megawatt hour generated in each year of each run."""
    return _lines(runs, lambda y: y.emissions_intensity * 1e3, "kg CO2-e per MWh generated", "%{y:,.0f} kg")


def renewables(runs: dict[str, Run]) -> go.Figure:
    """The share of energy generated by wind and solar in each year of each run."""
    fig = _lines(runs, lambda y: y.renewable_share * 100, "% of generation from wind and solar", "%{y:.1f}%")
    return fig.update_yaxes(range=[0, 100])


def reliability(runs: dict[str, Run]) -> go.Figure:
    """Unmet demand in each year as a share of demand, against the reliability standard."""
    fig = go.Figure()
    for name, result in runs.items():
        share = [100.0 * y.unserved_mwh / (y.served_mwh + y.unserved_mwh) for y in result.years]
        fig.add_trace(go.Bar(x=[y.year for y in result.years], y=share, name=CASE.get(name, name),
                             marker_color=CASE_COLOUR.get(name, INK), hovertemplate="%{y:.4f}%"))
    standard = 100.0 * float(next(iter(runs.values())).settings.tender["reliability_standard"])
    fig.add_hline(y=standard, line=dict(color=INK, width=1.5, dash="dot"),
                  annotation_text="Reliability standard", annotation_position="top left")
    fig.update_layout(barmode="group")
    return _finish(fig, HEIGHT, "% of demand unmet")


def costs(runs: dict[str, Run]) -> go.Figure:
    """The bill, underwriting, the carbon price paid and the resource cost of each run, summed over its years."""
    fig = go.Figure()
    labels = ["The bill", "Underwriting", "Carbon price paid", "Resource cost"]
    for name, result in runs.items():
        values = [result.bill / 1e9, result.underwriting_cost / 1e9, result.carbon_cost / 1e9,
                  result.resource_cost / 1e9]
        fig.add_trace(go.Bar(x=labels, y=values, name=CASE.get(name, name),
                             marker_color=CASE_COLOUR.get(name, INK), hovertemplate="$%{y:,.1f}bn"))
    fig.update_layout(barmode="group")
    return _finish(fig, HEIGHT, "$bn over the run")


def hurdle(result: Run, year: int | None = None, contract_years: int | None = None) -> go.Figure:
    """Each technology's hurdle after the firms have built, with and without a contract, with a slider for the year."""
    settings = result.settings
    term = int(settings.tender["contract_years"]) if contract_years is None else contract_years
    labels = [TECHNOLOGY[tech.technology] if length == 0 else f"with a {term}-year contract"
              for tech in settings.tech_costs for length in (0, term)]
    by_year = {}
    for y in result.years:
        tests = [appraise(tech, y.last_view, result.caution, exposure(length, tech.life_years, tech.wacc))
                 for tech in settings.tech_costs for length in (0, term)]
        by_year[y.year] = [[getattr(test, field) / 1e3 for test in tests]
                           for field in ("fixed_cost", "caution_cost", "expected")]
    first = result.years[0].year if year is None else year
    cost, caution, expected = by_year[first]
    # Rows are placed by number because the contract rows share one label
    rows = list(range(len(labels)))
    fig = go.Figure()
    fig.add_trace(go.Bar(y=rows, x=cost, orientation="h", name="Cost of owning the plant", marker_color=MUTED,
                         hovertemplate="$%{x:,.0f}k"))
    fig.add_trace(go.Bar(y=rows, x=caution, orientation="h", name="Caution", marker_color="#fb6542",
                         hovertemplate="$%{x:,.0f}k"))
    fig.add_trace(go.Scatter(y=rows, x=expected, mode="markers", name="Expected income",
                             marker=dict(symbol="line-ns", size=16, line=dict(color=INK, width=3)),
                             hovertemplate="$%{x:,.0f}k"))
    fig.update_layout(barmode="stack")
    _finish(fig, 150 + 40 * len(labels), None)
    steps = [dict(label=str(each), method="restyle", args=[{"x": series}, [0, 1, 2]])
             for each, series in by_year.items()]
    fig.update_layout(hovermode="closest", sliders=[dict(
        steps=steps, active=list(by_year).index(first), x=0, len=1, y=1, yanchor="bottom", pad=dict(b=10),
        currentvalue=dict(prefix="Forecast made in ", font=dict(size=13, color=INK)),
        bgcolor="white", activebgcolor=MUTED, bordercolor=GRID, tickcolor=MUTED, font=dict(color=MUTED))])
    fig.update_yaxes(autorange="reversed", title_text=None, tickvals=rows, ticktext=labels, zeroline=False)
    # One range for every year, so that the bars can be compared as the slider moves
    longest = max(max(a + b, c) for series in by_year.values() for a, b, c in zip(*series))
    fig.update_xaxes(title_text="$ thousand per megawatt a year", title_font_color=MUTED, tickformat=",",
                     range=[0, 1.05 * longest])
    return fig
