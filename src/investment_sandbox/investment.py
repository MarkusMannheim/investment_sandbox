"""The investment decision: a firm builds when the certainty equivalent of a plant's uncertain income covers the plant's cost."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .config import Settings, TechCost, Unit
from .forward import Forecast, View, forecast, life_weights
from .weather import Weather

# A caution setting of 1 is a coefficient of 1 per $100,000 a megawatt a year
CAUTION_UNIT = 100_000.0


def coefficient(caution: float) -> float:
    return float(caution) / CAUTION_UNIT


def certainty_equivalent(payoffs: np.ndarray, weights: np.ndarray, a: float) -> float:
    """The certain sum worth as much as the uncertain payoffs to a firm with risk aversion a."""
    if not np.isclose(float(weights.sum()), 1.0, atol=1e-9):
        raise ValueError("weights must be a probability distribution")
    if a <= 0:
        return float(payoffs @ weights)
    # Measuring from the worst payoff keeps every exponent at or below zero, so a year at the price cap cannot overflow
    worst = float(payoffs.min())
    return worst - np.log(float(weights @ np.exp(-a * (payoffs - worst)))) / a


@dataclass(frozen=True)
class Test:
    """One technology against its hurdle in one forecast."""

    technology: str
    fixed_cost: float
    expected: float
    certainty_equivalent: float
    contract_years: int

    @property
    def caution_cost(self) -> float:
        return self.expected - self.certainty_equivalent

    @property
    def hurdle(self) -> float:
        """The expected income a plant needs before a firm builds it."""
        return self.fixed_cost + self.caution_cost

    @property
    def passes(self) -> bool:
        return self.certainty_equivalent >= self.fixed_cost

    @property
    def surplus(self) -> float:
        return self.certainty_equivalent - self.fixed_cost


def certain(tech: TechCost, view: View, caution: float, contract_years: int = 0) -> float:
    """The certainty equivalent of a plant's income in the years no contract covers, with caution charged once over every combination of the variables' cases."""
    share, incomes = life_weights(tech)[contract_years:], view.combined[tech.technology][contract_years:]
    # Good and bad weather years average out over a plant's life, so caution is charged on the cases alone
    return certainty_equivalent(share @ incomes, view.odds, coefficient(caution))


def appraise(tech: TechCost, view: View, caution: float, contract_years: int = 0) -> Test:
    """Test a technology against its hurdle, with caution charged on its income in the years no contract covers."""
    share, incomes = life_weights(tech)[:contract_years], view.combined[tech.technology][:contract_years]
    # A contract fixes the income of the plant's first years, taken here at what the forecast expects of them
    covered = float(share @ incomes @ view.odds)
    ce = covered + certain(tech, view, caution, contract_years)
    return Test(tech.technology, tech.fixed_cost_per_mw_year, view.expected(tech), ce, contract_years)


def block_mw(peak_mw: float, settings: Settings) -> float:
    """One block of new plant, in whole megawatts: a share of peak demand."""
    return float(max(1, round(float(settings.investment["block_fraction_of_peak"]) * peak_mw)))


def new_unit(tech: TechCost, name: str, mw: float, year: int) -> Unit:
    """A plant committed in a year, which starts up after the technology's lead time."""
    start = year + tech.lead_years
    return Unit(unit=name, technology=tech.technology, capacity_mw=mw, availability=tech.availability,
                srmc_per_mwh=tech.srmc_per_mwh, commissioned_year=start,
                retirement_year=start + tech.life_years, fom_per_kw_year=tech.fom_per_kw_year,
                duration_h=tech.duration_h, emissions_t_per_mwh=tech.emissions_t_per_mwh,
                gas_gj_per_mwh=tech.gas_gj_per_mwh,
                annual_capital_per_mw=tech.capex_per_kw * 1000.0 * tech.crf)


@dataclass(frozen=True)
class Build:
    """A block a firm committed, with the test it passed in the forecast that holds it."""

    unit: Unit
    test: Test
    decided_year: int


@dataclass(frozen=True)
class Decision:
    """A year's building by the firms, with the forecast before any of it and after all of it."""

    builds: list[Build]
    first_view: View
    last_view: View
    first_tests: list[Test]
    stopped: bool
    forecast: Forecast


def decide(units: tuple[Unit, ...], year: int, average_mw: float, peak_mw: float, settings: Settings,
           weather: Weather, caution: float | None = None, arriving: float | None = None,
           last: Forecast | None = None) -> Decision:
    """Commit one block at a time of the technology furthest past its hurdle that still clears it with the block in the forecast, until none does."""
    caution = float(settings.investment["caution"]) if caution is None else float(caution)
    limit = int(settings.investment["max_blocks_per_year"])
    block = block_mw(peak_mw, settings)
    first = current = forecast(units, year, average_mw, block, settings, weather, arriving, last)
    first_tests: list[Test] = []
    builds: list[Build] = []
    stopped = False
    while True:
        tests = [appraise(tech, current.view, caution) for tech in settings.tech_costs]
        first_tests = first_tests or tests
        passing = [t for t in tests if t.passes]
        if not passing:
            break
        if len(builds) >= limit:
            stopped = True
            break
        committed = False
        for candidate in sorted(passing, key=lambda t: t.surplus, reverse=True):
            tech = settings.tech(candidate.technology)
            unit = new_unit(tech, f"{tech.technology}_{year}_{len(builds) + 1}", block, year)
            after = current.adding(unit)
            test = appraise(tech, after.view, caution)
            if test.passes:
                builds.append(Build(unit, test, year))
                current, committed = after, True
                break
        if not committed:
            break
    return Decision(builds, first.view, current.view, first_tests, stopped, current)
