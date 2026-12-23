"""Sum up runs of the model and put them side by side."""

from __future__ import annotations

from typing import Any

from .config import Settings, load_settings
from .simulate import Run, draw, run
from .weather import load_weather

FEWEST_RUNS, MOST_RUNS = 2, 5
# The settings a run in the notebook can change, by the notebook's names for them
SETTINGS = ("caution", "tender", "bidders", "contract_years", "reliability_standard", "gas_price", "carbon_price",
            "carbon_from")
TECHNOLOGY = {"coal": "Coal", "ccgt": "Combined cycle gas", "ocgt": "Gas peakers", "wind": "Wind",
              "solar": "Solar", "battery_4h": "Four-hour batteries",
              "demand_response": "Demand response"}
HEADLINE = {"unserved_gwh": "Unmet demand (GWh)", "price_paid": "Average price paid ($/MWh)",
            "cap_hours": "Hours at the price cap", "bill_bn": "The bill ($bn)",
            "underwriting_bn": "Underwriting paid in the run ($bn)",
            "expected_underwriting_bn": "Underwriting expected over the contracts' terms ($bn)",
            "carbon_bn": "Carbon price paid ($bn)",
            "resource_cost_bn": "Resource cost ($bn)",
            "emissions_mt": "Emissions (Mt CO2-e)", "emissions_intensity": "Emissions intensity (kg/MWh)",
            "renewable_share": "Renewable share of generation (%)",
            "built_mw": "Committed by firms (MW)", "bought_mw": "Bought by tender (MW)"}


def summary(result: Run) -> dict[str, float]:
    """The numbers that sum up a run."""
    out = {
        "unserved_gwh": result.unserved_gwh,
        "price_paid": result.price_paid,
        "cap_hours": float(result.cap_hours),
        "bill_bn": result.bill / 1e9,
        "underwriting_bn": result.underwriting_cost / 1e9,
        "expected_underwriting_bn": result.expected_underwriting_cost / 1e9,
        "carbon_bn": result.carbon_cost / 1e9,
        "resource_cost_bn": result.resource_cost / 1e9,
        "emissions_mt": result.emissions_t / 1e6,
        "emissions_intensity": result.emissions_intensity * 1e3,
        "renewable_share": result.renewable_share * 100,
        "built_mw": sum(result.built_mw.values()),
        "bought_mw": sum(result.bought_mw.values()),
    }
    committed = result.committed_mw
    for tech in result.settings.tech_costs:
        out[f"{tech.technology}_mw"] = committed.get(tech.technology, 0.0)
    return out


def headline(runs: dict[str, Run]) -> dict[str, dict[str, float]]:
    """The summary of each run under plain labels, one column a run."""
    out = {}
    for name, result in runs.items():
        numbers = summary(result)
        column = {label: numbers[key] for key, label in HEADLINE.items()}
        for tech in result.settings.tech_costs:
            column[f"{TECHNOLOGY[tech.technology]} committed (MW)"] = numbers[f"{tech.technology}_mw"]
        out[name] = column
    return out


def settings_of(chosen: dict[str, Any]) -> Settings:
    """The model's settings for one run, from the notebook's names and units for them."""
    return load_settings({
        "investment": {"caution": chosen["caution"]},
        "tender": {"technologies": chosen["bidders"], "contract_years": chosen["contract_years"],
                   "reliability_standard": chosen["reliability_standard"] / 100},
        "gas": {"price_per_gj": chosen["gas_price"]},
        "carbon": {"share": chosen["carbon_price"] / 100, "first_year": chosen["carbon_from"]},
    })


def scenarios(base: dict[str, Any], runs: dict[str, dict[str, Any]], seed: int = 1, path: str | None = None,
              years: int | None = None) -> dict[str, Run]:
    """Run the model once for each named run, with the base settings and the run's own changes, all on one draw."""
    if not FEWEST_RUNS <= len(runs) <= MOST_RUNS:
        raise ValueError(f"set between {FEWEST_RUNS} and {MOST_RUNS} runs, not {len(runs)}")
    missing = set(SETTINGS) - set(base)
    if missing:
        raise ValueError(f"the base settings lack {', '.join(sorted(missing))}")
    for name, changes in [("the base settings", base), *runs.items()]:
        unknown = set(changes) - set(SETTINGS)
        if unknown:
            raise ValueError(f"{name}: no setting called {', '.join(sorted(unknown))}. "
                             f"The settings are {', '.join(SETTINGS)}")
    chosen = {name: {**base, **changes} for name, changes in runs.items()}
    settings = {name: settings_of(each) for name, each in chosen.items()}
    weather = load_weather()
    the_draw = draw(next(iter(settings.values())), weather, seed, path)
    return {name: run(settings[name], seed, tender=bool(chosen[name]["tender"]), the_draw=the_draw, years=years,
                      weather=weather) for name in runs}


def sweep(section: str, key: str, values: list[Any], seed: int = 1,
          base: dict[str, dict[str, Any]] | None = None, years: int | None = None,
          tender: bool = True, path: str | None = None) -> list[dict[str, Any]]:
    """Run the model once for each value of one setting, all on the same draw."""
    weather = load_weather()
    rows = []
    for value in values:
        overrides = {k: dict(v) for k, v in (base or {}).items()}
        overrides.setdefault(section, {})[key] = value
        settings = load_settings(overrides)
        result = run(settings, seed=seed, tender=tender, the_draw=draw(settings, weather, seed, path),
                     years=years, weather=weather)
        rows.append({key: value, **summary(result)})
    return rows
