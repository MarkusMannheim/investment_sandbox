# Investment sandbox

A small agent-based model of an electricity market, in which firms decide what to build. It is designed to show how uncertainty shapes those decisions and how government contracts can change them. The model follows one region, hour by hour, for 20 years. A run takes about 2 minutes, depending on how many scenarios it tests.

A least-cost model asks what an electricity system *should* contain, and whatever is cheapest is built because something is assumed to build it. This model asks who *would* build it. It has no planner, and no one in it knows what the future will be. It plays out a year at a time, and each year the firms decide what to build using a forecast of what new plant might earn.

In a least-cost model, a higher cost of capital makes plant more expensive, but everything still gets built. The firms in this model dislike risk. They build only when a plant's expected earnings clear its cost by a margin for that risk, so the plant with the least certain income is likely to be built late or not at all.

The model is illustrative. Its region is stylised, sized on public data for New South Wales. It is a much simplified version of a larger, higher-fidelity model of the whole National Electricity Market that follows the same yearly loop.

## What it shows

The table compares three runs on the same demand and weather: firms with no caution, cautious firms and cautious firms with a government reliability tender.


| | No caution | Caution | Caution and tender |
| --- | --- | --- | --- |
| Unmet demand (GWh) | 14.9 | 62.2 | 17.3 |
| Years with unmet demand (of 20) | 3 | 10 | 3 |
| Average price paid ($/MWh) | 126 | 143 | 118 |
| Consumers' bill ($bn) | 185.8 | 212.9 | 174.2 |
| Cost of the tender's contracts during the run ($bn) | 0 | 0 | 13.4 |
| Resource cost ($bn) | 141.4 | 139.5 | 140.9 |

Caution leaves more demand unmet and raises what consumers pay, while the system costs 1.3% less to build and run. The tender reduces unmet demand, at a cost to the government that runs it.

The numbers above will change depending on the model run and the parameters used.

## How it works

The model repeats five steps each year.

1. Dispatch sets a price for each hour.
2. A forecast shows what new plant would earn 3, 6 and 10 years ahead, in nine combinations of demand growth and gas price, averaged over three weather years.
3. Firms commit plant for as long as the next plant still clears its hurdle once it is counted in the forecast. The hurdle is the plant's cost plus the firms' caution.
4. If the forecast still shows too much unmet demand, a government tender buys enough plant to close the gap, under long contracts.
5. Demand grows and the next year begins.

[DOCUMENTATION.md](DOCUMENTATION.md) explains each step, the outputs and what the model leaves out. [CAUTION.md](CAUTION.md) explains the caution calculation with an example from the default run.

## Run it

The model is run from a Python notebook. The button below opens it in Colab, which requires a Google account. The notebook runs the three cases under the default settings, which takes about 2 minutes, then shows the table and a set of charts.

[![Open the notebook in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MarkusMannheim/investment_sandbox/blob/main/notebooks/investment_sandbox.ipynb)

To run it on your own machine:

```bash
git clone https://github.com/MarkusMannheim/investment_sandbox.git
cd investment_sandbox
pip install -e ".[notebook]"
jupyter lab notebooks/investment_sandbox.ipynb
```

In VS Code, open the notebook and select the environment you installed into as its kernel.

The model needs Python 3.11 or later. There is no solver to install and no data to download.

## What to change

The notebook's settings sit in one cell. Start with these four.

- Lower `caution` from 1.0 towards 0.0, where the firms build whatever breaks even.
- Change the tender's `contract_years` (default is 12) and see what it does to the government's cost and the hurdle bidders face.
- Change the `DEMAND_PATH` from `central` to `low` or `high`.
- Set a carbon price with `carbon_price` (default is 0, no price; 100 is the full value), and its first year with `carbon_from` (default is 2030).

## Licence and data

Code is [MIT](LICENCE). The data files in [src/investment_sandbox/data/](src/investment_sandbox/data/) are derived from published sources and carry those sources' terms. [DATA_SOURCES.md](DATA_SOURCES.md) names the source, the derivation and the attribution for each. To cite the model, use [CITATION.cff](CITATION.cff).
