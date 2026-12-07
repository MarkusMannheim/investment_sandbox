# Data sources

The code is under the MIT [licence](LICENCE). The data files in `src/investment_sandbox/data/` are stylised figures drawn from the published sources below and stay under those sources' terms. The fleet is about the size of the New South Wales fleet and is not that fleet. Dollars are real 2025 dollars. GenCost states its costs in dollars of the year to June 2026, and the model takes them to be 2025 dollars, as AEMO's are. Every row of the six small tables gives its derivation.

| File | Source |
| --- | --- |
| `weather.csv` | AEMO's 2026 Integrated System Plan traces for New South Wales: demand, wind and solar in three weather years, averaged to hours |
| `tech_costs.csv` | Capital and fixed costs based on CSIRO's GenCost report, cited below. Lead times, the 7% cost of capital and emissions are from AEMO's 2025 inputs and assumptions workbook |
| `fleet.csv` | Stylised from AEMO's generation information and its workbook, with fixed costs based on GenCost and emissions from the workbook |
| `dsr.csv` | The demand side participation table in AEMO's workbook: how demand response in New South Wales under Step Change splits between four price steps |
| `demand_response.csv` | The same table: demand response in New South Wales under Step Change in summer, as a share of peak demand, with each summer counted in the calendar year in which it ends |
| `growth.csv` | Stylised growth rates |
| `carbon_price.csv` | The AER's interim values of emissions reduction, cited below, by calendar year, converted from real 2023 dollars |
| `settings.toml` | The AEMC's market price cap of $20,300 per megawatt hour and the National Electricity Market's reliability standard of 0.002% |

AEMO is the author of its material, which is used under AEMO's general copyright permission. The AER's guidance is used under a Creative Commons Attribution 3.0 Australia licence. None of AEMO, CSIRO and the AER has endorsed this work.

> Graham, P., Hayward, J. and Foster, J. 2026, GenCost 2025-26: Final report, CSIRO, Australia.

> Australian Energy Regulator 2024, Valuing emissions reduction: AER guidance and explanatory statement, May 2024.
