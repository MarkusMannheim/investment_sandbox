"""The government's tender: firm plant bought under long contracts when the forecast shows more unmet demand than the reliability standard allows."""

from __future__ import annotations

from dataclasses import dataclass

from .config import TechCost, Unit
from .forward import Forecast, View, central_path, life_weights, outlook_growth, year_ahead
from .investment import block_mw, certainty_equivalent, coefficient, new_unit


@dataclass(frozen=True)
class Contract:
    """A contract that pays a plant a fixed sum each year and takes its market income in return."""

    unit: Unit
    fixed_per_mw_year: float
    expected_income_per_mw_year: float      # what the forecast expected the plant to earn when the contract was signed
    start_year: int
    end_year: int       # the first year the plant is back on the market

    def live(self, year: int) -> bool:
        return self.start_year <= year < self.end_year

    @property
    def expected_cost(self) -> float:
        """What the contract was expected to cost its underwriter over its whole term when it was signed."""
        years = self.end_year - self.start_year
        return (self.fixed_per_mw_year - self.expected_income_per_mw_year) * self.unit.capacity_mw * years

    def cost(self, market_income: float) -> float:
        """What the contract costs its underwriter in a year, negative when the plant earned more than the fixed sum."""
        return self.fixed_per_mw_year * self.unit.capacity_mw - market_income


def income_under(tech: TechCost, view: View, contract_years: int) -> float:
    """What the forecast expects a megawatt to earn a year over the years a contract covers."""
    share = life_weights(tech)[:contract_years]
    return float((share @ view.life[tech.technology][:contract_years]) @ view.weights) / float(share.sum())


def fixed_sum(tech: TechCost, view: View, caution: float, contract_years: int) -> float:
    """The lowest yearly sum per megawatt at which a firm would build under a contract of this length."""
    share = life_weights(tech)
    if contract_years >= tech.life_years:
        return tech.fixed_cost_per_mw_year
    # The firm counts the years after the contract at their certain worth, and the fixed sums make up the rest of the plant's cost
    rents, weights = view.by_path(share[contract_years:] @ view.life[tech.technology][contract_years:])
    later = certainty_equivalent(rents, weights, coefficient(caution))
    return (tech.fixed_cost_per_mw_year - later) / float(share[:contract_years].sum())


def hold(market: Forecast, peak_mw: float, caution: float) -> tuple[list[Contract], bool, Forecast]:
    """Buy blocks of plant, cheapest for consumers first, until unmet demand on the central demand path, with only committed plant counted, is back at the reliability standard."""
    settings, year = market.settings, market.year
    standard = float(settings.tender["reliability_standard"])
    limit = int(settings.investment["max_blocks_per_year"])
    bidders = [settings.tech(name) for name in settings.tender["technologies"]]
    if not bidders:
        return [], False, market
    term = {tech.technology: min(int(settings.tender["contract_years"]), tech.life_years) for tech in bidders}
    # The government reads the first year by which every bidder could be running
    ahead = max(tech.lead_years for tech in bidders)
    growth = outlook_growth(settings, market.arriving)[[p.path for p in settings.growth].index(central_path(settings))]
    # Like AEMO's reliability forecast, it counts only plant standing or committed, not the plant the firms assume will come
    read = lambda units: year_ahead(units, {}, year, ahead, market.average_mw, growth, settings, market.weather)
    reading = read(market.units)
    bought: list[Unit] = []
    stopped = False
    while reading.unserved_share > standard:
        if len(bought) >= limit:
            stopped = True
            break
        best = None
        for tech in bidders:
            name = f"tender_{tech.technology}_{year}_{len(bought) + 1}"
            unit = new_unit(tech, name, block_mw(peak_mw, settings), year)
            after = read(market.units + (unit,))
            removed = float(reading.unserved_mwh.mean() - after.unserved_mwh.mean()) / unit.capacity_mw
            if removed <= 0:
                continue
            # A bidder prices its contract on the forecast the firms use
            priced = market.adding(unit)
            years = term[tech.technology]
            net_cost = fixed_sum(tech, priced.view, caution, years) - income_under(tech, priced.view, years)
            # A contract expected to cost consumers nothing is ranked on the unmet demand it removes
            score = max(net_cost, 1.0) / removed
            if best is None or score < best[0]:
                best = (score, unit, after, priced)
        if best is None:
            break
        _, unit, reading, market = best
        bought.append(unit)
    # Every contract of the year is priced on the firms' forecast with all of the year's plant in it
    contracts = []
    for unit in bought:
        tech, years = settings.tech(unit.technology), term[unit.technology]
        contracts.append(Contract(unit, fixed_sum(tech, market.view, caution, years), income_under(tech, market.view, years),
                                  unit.commissioned_year, unit.commissioned_year + years))
    return contracts, stopped, market
