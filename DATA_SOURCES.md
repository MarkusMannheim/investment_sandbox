# Data sources

The code is under the MIT [licence](LICENCE). The data files in `src/investment_sandbox/data/` are stylised figures drawn from the published sources below and stay under those sources' terms. The fleet is about the size of the New South Wales fleet and is not that fleet. Every row of the four small tables gives its derivation.

| File | Source |
| --- | --- |
| `weather.csv` | AEMO's 2026 Integrated System Plan traces for New South Wales: demand, wind and solar in three weather years, averaged to hours |
| `tech_costs.csv` | Capital and fixed costs based on CSIRO's GenCost report, cited below. Lead times and the 7% cost of capital are from AEMO's 2025 inputs and assumptions workbook |
| `fleet.csv` | Stylised from AEMO's generation information and its workbook, with fixed costs based on GenCost |
| `dsr.csv` | The demand side participation table in AEMO's workbook |
| `growth.csv` | Stylised growth rates |
| `settings.toml` | The AEMC's market price cap of $20,300 per megawatt hour and the National Electricity Market's reliability standard of 0.002% |

AEMO is the author of its material, which is used under AEMO's general copyright permission. Neither AEMO nor CSIRO has endorsed this work.

> Graham, P., Hayward, J. and Foster, J. 2026, GenCost 2025-26: Final report, CSIRO, Australia.