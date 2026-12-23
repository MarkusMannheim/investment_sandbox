"""The forecast: on each outlook, the plant others add in the years ahead until no more pays, and what a megawatt committed now would earn over its life."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, replace
from functools import cached_property
from typing import Callable

import numpy as np

from .config import Settings, TechCost, Unit
from .dispatch import battery_income_per_mw, build_stack, dispatch_year, rent_per_mw
from .weather import Weather, demand_mw

# The most rounds in which others' plant is moved towards the level where no more pays
MOST_ROUNDS = 200
# The blocks a technology moves by in a round: its first and longest step when starting from nothing,
# its first when starting from a nearby answer, and its smallest
COLD_STEP, WARM_STEP, LAST_STEP = 2.0, 0.125, 0.05
# A technology within this share of its cost of owning of breaking even is left where it is
CLOSE_ENOUGH = 0.01
# The weather years of a forecast year are dispatched side by side
WORKERS = ThreadPoolExecutor()


# The outlook in which every variable takes its central case
CENTRAL = "central"
# The odds of the low, central and high cases of a variable whose cases are equally likely
EVEN = (1 / 3, 1 / 3, 1 / 3)


@dataclass(frozen=True)
class Outlook:
    """One future the forecast dispatches in every weather year: the central one, or one variable's low or high case with every other variable central."""

    name: str
    annual_growth: float
    gas_price_per_gj: float

    def settings(self, run: Settings) -> Settings:
        """The run's settings with this outlook's gas price."""
        if self.gas_price_per_gj == float(run.gas["price_per_gj"]):
            return run
        return replace(run, gas={**run.gas, "price_per_gj": self.gas_price_per_gj})


@dataclass(frozen=True)
class Variable:
    """One thing the outlooks differ by, with its low and high outlooks and the odds of its low, central and high cases."""

    name: str
    low: Outlook
    high: Outlook
    odds: tuple[float, float, float]


@dataclass(frozen=True)
class Future:
    outlook: str
    annual_growth: float
    weather_year: int


@dataclass(frozen=True)
class Spread:
    """Where one variable's cases sit among a view's futures, and what each of those futures weighs."""

    variable: str
    futures: np.ndarray     # the positions of its low, central and high outlooks' futures, in that order
    weights: np.ndarray     # each of those futures' share of the variable's odds


@dataclass(frozen=True)
class Ahead:
    """One year ahead on one outlook, with one entry a weather year in every array."""

    rents: dict[str, np.ndarray]        # technology -> $ per MW above running cost in the year
    unserved_mwh: np.ndarray
    demand_mwh: np.ndarray

    def pays(self, tech: TechCost) -> float:
        """What a megawatt earns in the year, averaged over the weather years, less its yearly cost of owning."""
        return float(self.rents[tech.technology].mean()) - tech.fixed_cost_per_mw_year

    @property
    def unserved_share(self) -> float:
        """Unmet demand as a share of demand, averaged over the weather years."""
        return float(self.unserved_mwh.mean() / self.demand_mwh.mean())


@dataclass(frozen=True)
class View:
    """What a megawatt of each technology committed in a year is forecast to earn, with one entry a future in every array."""

    year: int
    futures: tuple[Future, ...]
    spreads: tuple[Spread, ...]
    life: dict[str, np.ndarray]         # technology -> (year of the plant's life, future), $ per MW above running cost
    rents: dict[str, np.ndarray]        # technology -> the level yearly income worth as much as the life's
    others: dict[str, dict[int, dict[str, float]]]      # outlook -> years ahead -> technology -> MW others have added by then

    def cases(self, spread: Spread, values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """A variable's low, central and high cases of a future array, each averaged over its weather years, with the odds of each."""
        held = values[..., spread.futures] * spread.weights
        odds = spread.weights.reshape(3, -1).sum(axis=1)
        return held.reshape(*held.shape[:-1], 3, -1).sum(axis=-1) / odds, odds

    def combinations(self, values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Every combination of the variables' cases of a year's incomes, filled in from the outlooks dispatched, with the odds of each."""
        by_variable = [self.cases(spread, values) for spread in self.spreads]
        central = by_variable[0][0][..., 1:2]
        # A case that lowers the year's income leaves the same share of it at every case of the other variables,
        # and a case that raises it adds the same sum
        rises, left, odds = np.zeros_like(central), np.ones_like(central), np.ones(1)
        for cases, case_odds in by_variable:
            share = np.divide(cases, central, out=np.ones_like(cases), where=central > 0)
            rises = (rises[..., :, None] + np.maximum(cases - central, 0.0)[..., None, :]).reshape(*central.shape[:-1], -1)
            left = (left[..., :, None] * np.minimum(share, 1.0)[..., None, :]).reshape(*central.shape[:-1], -1)
            odds = (odds[:, None] * case_odds[None, :]).ravel()
        return (central + rises) * left, odds

    @cached_property
    def odds(self) -> np.ndarray:
        """The odds of each combination of the variables' cases."""
        return self.combinations(np.zeros(len(self.futures)))[1]

    @cached_property
    def combined(self) -> dict[str, np.ndarray]:
        """Each technology's income in each year of its life on every combination of the variables' cases."""
        return {name: self.combinations(life)[0] for name, life in self.life.items()}

    def expected_of(self, values: np.ndarray) -> float:
        """What the forecast expects of a year's incomes, over every combination of the variables' cases."""
        income, odds = self.combinations(values)
        return float(income @ odds)

    def level(self, tech: TechCost) -> np.ndarray:
        """The level yearly income worth as much as the plant's life, on every combination of the variables' cases."""
        return life_weights(tech) @ self.combined[tech.technology]

    def expected(self, tech: TechCost) -> float:
        return float(self.level(tech) @ self.odds)


def outlook_growth(settings: Settings, arriving: float | None = None) -> list[float]:
    """Each demand path's growth rate, with the paths' spread centred on the growth that is arriving."""
    rates = [path.annual_growth for path in settings.growth]
    shift = 0.0 if arriving is None else arriving - float(np.median(rates))
    return [rate + shift for rate in rates]


def outlooks(settings: Settings, arriving: float | None = None) -> tuple[tuple[Outlook, ...], tuple[Variable, ...]]:
    """The outlooks the forecast dispatches, the central one first, and the variables they differ by."""
    rate = dict(zip((path.path for path in settings.growth), outlook_growth(settings, arriving)))
    low, middle, high = sorted(settings.growth, key=lambda path: path.annual_growth)
    price = float(settings.gas["price_per_gj"])
    central = Outlook(CENTRAL, rate[middle.path], price)
    demand = Variable("demand", replace(central, name="demand_low", annual_growth=rate[low.path]),
                      replace(central, name="demand_high", annual_growth=rate[high.path]),
                      (low.weight, middle.weight, high.weight))
    below, above = float(settings.gas["outlook_below_per_gj"]), float(settings.gas["outlook_above_per_gj"])
    gas = Variable("gas", replace(central, name="gas_low", gas_price_per_gj=max(price - below, 0.0)),
                   replace(central, name="gas_high", gas_price_per_gj=price + above), EVEN)
    variables = (demand, gas)
    return (central,) + tuple(outlook for variable in variables for outlook in (variable.low, variable.high)), variables


def life_weights(tech: TechCost) -> np.ndarray:
    """The share of a plant's value that falls in each year of its life, discounted at its cost of capital."""
    discount = (1.0 + tech.wacc) ** -np.arange(1, tech.life_years + 1)
    return discount / discount.sum()


def life_income(tech: TechCost, years: list[int], incomes: np.ndarray, tail_years: int) -> np.ndarray:
    """A plant's income in each year of its life, from its income in the forecast years, with one column a future."""
    life = np.arange(tech.lead_years, tech.lead_years + tech.life_years)
    # A year between two forecast years is read on a straight line between them
    income = np.array([np.interp(life, years, column) for column in incomes.T]).T
    # After the last forecast year a plant's income moves to the cost of a new plant
    past = np.clip((life - years[-1]) / tail_years, 0.0, 1.0)[:, None]
    return income + past * (tech.fixed_cost_per_mw_year - income)


def year_ahead(units: tuple[Unit, ...], others: dict[str, float], year: int, ahead: int, average_mw: float,
               outlook: Outlook, settings: Settings, weather: Weather) -> Ahead:
    """Dispatch one year ahead on one outlook in every weather year and work out what a megawatt of each technology would earn."""
    settings = outlook.settings(settings)
    target = year + ahead
    average = average_mw * (1.0 + outlook.annual_growth) ** ahead
    fleet = units + tuple(
        Unit(f"others_{t.technology}", t.technology, others[t.technology], t.availability, t.srmc_per_mwh, target,
             target + 1, t.fom_per_kw_year, t.duration_h, t.emissions_t_per_mwh, gas_gj_per_mwh=t.gas_gj_per_mwh)
        for t in settings.tech_costs if others.get(t.technology, 0.0) > 0)
    # A battery is priced on what batteries of its length earn, so a length not yet in the fleet gets one megawatt
    lengths = {u.duration_h for u in fleet if u.is_storage and u.in_service(target)}
    fleet += tuple(Unit(f"first_{t.technology}", t.technology, 1.0, t.availability, t.srmc_per_mwh, target, target + 1,
                        t.fom_per_kw_year, t.duration_h) for t in settings.tech_costs
                   if t.duration_h and t.duration_h not in lengths)

    def in_weather(w: int) -> tuple[list[float], float, float]:
        demand = demand_mw(weather.demand_shape[w], average)
        # Demand response follows each outlook's own peak
        stack = build_stack(fleet, target, settings, float(demand.max()))
        result = dispatch_year(stack, demand, weather.wind_cf[w], weather.solar_cf[w], settings)
        stored = battery_income_per_mw(result, stack)
        rents = [stored[tech.duration_h] if tech.duration_h
                 else rent_per_mw(result.price, tech, weather.wind_cf[w], weather.solar_cf[w], stack.carbon_price,
                                  stack.gas_price_change)
                 for tech in settings.tech_costs]
        return rents, result.unserved_mwh, float(demand.sum())

    rents, unserved, energy = zip(*WORKERS.map(in_weather, range(len(weather))))
    return Ahead({tech.technology: np.array(column) for tech, column in zip(settings.tech_costs, zip(*rents))},
                 np.array(unserved), np.array(energy))


def settle(look: Callable[[dict[str, float]], Ahead], open_to: list[TechCost], start: dict[str, float],
           most: dict[str, float] | None, first_step_mw: float, last_step_mw: float,
           longest_step_mw: float) -> tuple[dict[str, float], Ahead]:
    """The megawatts of each technology others add to one forecast year, at which no more of any would pay and none loses money."""
    ceiling = {t.technology: float("inf") if most is None else most.get(t.technology, 0.0) for t in open_to}
    added = {name: min(start.get(name, 0.0), top) for name, top in ceiling.items()}
    step = {name: first_step_mw for name in added}
    heading: dict[str, float] = {}
    state = look(added)
    for _ in range(MOST_ROUNDS):
        moved = dict(added)
        searching = False
        for tech in open_to:
            name = tech.technology
            gain = state.pays(tech) / tech.fixed_cost_per_mw_year
            if abs(gain) <= CLOSE_ENOUGH:
                continue
            way = 1.0 if gain > 0 else -1.0
            # A technology that has gone past its level turns back with half the step, and one still short of it lengthens its step
            turned = heading.get(name, way) != way
            if name in heading:
                step[name] = max(step[name] / 2.0, last_step_mw) if turned else min(1.5 * step[name], longest_step_mw)
            moved[name] = min(max(added[name] + way * step[name], 0.0), ceiling[name])
            if moved[name] != added[name]:
                heading[name] = way
                # One hour at the price cap moves a plant's income by more than any tolerance, so a technology
                # that turns back and forth at the smallest step has found its level
                searching = searching or not (turned and step[name] == last_step_mw)
        if not searching:
            break
        added, state = moved, look(moved)
    return added, state


@dataclass(frozen=True)
class Forecast:
    """A year's forecast: the plant committed, the plant others add on each outlook, and each year ahead dispatched."""

    units: tuple[Unit, ...]
    year: int
    average_mw: float
    settings: Settings
    weather: Weather
    arriving: float | None
    others: tuple[dict[int, dict[str, float]], ...]     # outlook -> years ahead -> technology -> MW others have added by then
    aheads: tuple[dict[int, Ahead], ...]                # outlook -> years ahead -> that year dispatched

    def adding(self, unit: Unit) -> Forecast:
        """The forecast with one more plant committed, which takes the place of as much of its technology as others would have added."""
        others, aheads = [], []
        for outlook, added, dispatched in zip(outlooks(self.settings, self.arriving)[0], self.others, self.aheads):
            fewer, again = {}, {}
            for ahead, mw in added.items():
                running = unit.in_service(self.year + ahead)
                displaced = min(mw.get(unit.technology, 0.0), unit.capacity_mw) if running else 0.0
                fewer[ahead] = {**mw, unit.technology: mw.get(unit.technology, 0.0) - displaced}
                # Where others would have added as much, the fleet is the same and the year stands as dispatched
                again[ahead] = (
                    year_ahead(self.units + (unit,), fewer[ahead], self.year, ahead, self.average_mw, outlook,
                               self.settings, self.weather)
                    if running and displaced < unit.capacity_mw else dispatched[ahead])
            others.append(fewer)
            aheads.append(again)
        return Forecast(self.units + (unit,), self.year, self.average_mw, self.settings, self.weather, self.arriving,
                        tuple(others), tuple(aheads))

    @cached_property
    def view(self) -> View:
        """What a megawatt of each technology committed now would earn over its life in each future."""
        settings, count = self.settings, len(self.weather)
        years = [int(k) for k in settings.forward["years_ahead"]]
        lineup, variables = outlooks(settings, self.arriving)
        futures = tuple(Future(outlook.name, outlook.annual_growth, weather_year)
                        for outlook in lineup for weather_year in self.weather.years)
        place = {outlook.name: at for at, outlook in enumerate(lineup)}
        spreads = []
        for variable in variables:
            at = np.concatenate([place[name] * count + np.arange(count)
                                 for name in (variable.low.name, CENTRAL, variable.high.name)])
            weights = np.repeat(np.array(variable.odds) / count, count)
            spreads.append(Spread(variable.name, at, weights / weights.sum()))
        life, rents = {}, {}
        for tech in settings.tech_costs:
            name = tech.technology
            incomes = np.array([np.concatenate([dispatched[k].rents[name] for dispatched in self.aheads]) for k in years])
            # Others add a technology until it earns its cost, so it earns its cost wherever they add some and are free to add more
            for at, added in enumerate(self.others):
                for row, k in enumerate(years):
                    most = added[years[row + 1]].get(name, 0.0) if row + 1 < len(years) else float("inf")
                    if 0.0 < added[k].get(name, 0.0) < most:
                        incomes[row, at * count:(at + 1) * count] = tech.fixed_cost_per_mw_year
            life[name] = life_income(tech, years, incomes, int(settings.forward["tail_years"]))
            rents[name] = life_weights(tech) @ life[name]
        others = {outlook.name: added for outlook, added in zip(lineup, self.others)}
        return View(self.year, futures, tuple(spreads), life, rents, others)


def forecast(units: tuple[Unit, ...], year: int, average_mw: float, block_mw: float, settings: Settings,
             weather: Weather, arriving: float | None = None, last: Forecast | None = None) -> Forecast:
    """Forecast each year ahead on each outlook, with the plant others would add by the last year arriving as early as it pays."""
    years = [int(k) for k in settings.forward["years_ahead"]]
    others, aheads = [], []
    for at, outlook in enumerate(outlooks(settings, arriving)[0]):
        added: dict[int, dict[str, float]] = {}
        dispatched: dict[int, Ahead] = {}
        most = None
        # The last year is settled first, and each year before it holds no more of a technology than the year after
        for ahead in reversed(years):
            look = lambda extra: year_ahead(units, extra, year, ahead, average_mw, outlook, settings, weather)
            # Plant others commit next year at the earliest can run a year after its lead time
            open_to = [t for t in settings.tech_costs if t.lead_years < ahead]
            # The search starts from last year's forecast of the same year where there is one, and from the year after otherwise
            before = None if last is None else last.others[at].get(ahead + 1, last.others[at][ahead])
            start = before if before is not None else most or {}
            first = WARM_STEP if before is not None or most is not None else COLD_STEP
            added[ahead], dispatched[ahead] = settle(look, open_to, start, most, first * block_mw, LAST_STEP * block_mw,
                                                     COLD_STEP * block_mw)
            most = added[ahead]
        others.append({k: added[k] for k in years})
        aheads.append({k: dispatched[k] for k in years})
    return Forecast(units, year, average_mw, settings, weather, arriving, tuple(others), tuple(aheads))
