# How caution decides what gets built

In the model a plant is built when its expected income clears a hurdle, the cost of owning it plus the firm's caution, as [How the model works](DOCUMENTATION.md#the-investment-hurdle) explains. The forecast gives each technology nine possible incomes above its running cost, one for each outlook for demand growth and weather, and treats the nine as equally likely. The certainty equivalent is the fixed yearly sum the firm would accept in place of those incomes, and caution is the gap between it and their average.

## The caution setting

The setting fixes a yardstick for swings in income, equal to $100,000 per megawatt a year divided by the setting. Economists call the yardstick the firm's risk tolerance. At 0 there is no yardstick and the firm values every plant at its average income. The setting has no upper limit.

The table shows what a firm would give up to avoid an even gamble, an equal chance of gaining or losing $100,000 per megawatt a year, at each setting.

| Caution setting | Given up ($/MW a year) |
| --- | --- |
| 0 | 0 |
| 0.1 | 4,992 |
| 0.25 | 12,372 |
| 0.5 | 24,023 |
| 1 | 43,378 |
| 2 | 66,250 |

The chart shows what the firm gives up to avoid an even gamble of up to $250,000, at three settings. The dashed line is the whole downside, the sum the firm could lose.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/caution_gamble_phone_dark.svg">
  <source media="(max-width: 600px)" srcset="figures/caution_gamble_phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="figures/caution_gamble_dark.svg">
  <img alt="Lines for caution settings of 0.5, 1 and 2, rising with the sum at stake in an even gamble and curving up towards a dashed line for the whole downside. The higher the setting, the more the firm gives up." src="figures/caution_gamble.svg">
</picture>

At 1, the firm gives up 5% of the sum at stake to avoid an even gamble of $10,000, 43% for $100,000 and 66% for $200,000. What it gives up grows faster than the sum at stake but never exceeds the whole downside, because a firm never values a gamble below its worst outcome. A firm at 1 would need an even chance of gaining about $105,000 before it would risk losing $50,000.

What the firm gives up depends only on how far apart the outcomes are in dollars. It gives up the same $43,378 on an even chance of earning $100,000 or $300,000 as on an even gamble of $100,000, and the same again on an even chance of earning $1.9 million or $2.1 million. Economists call this constant absolute risk aversion.

## Why gas peakers are held back

The table gives the incomes per megawatt in the forecast made in 2040, after that year's building, in the notebook's default run with caution at 1 and no tender. The notebook's last chart opens on the same forecast. The peaker is judged on its income in 2046 alone, because it takes 5 years to build, and wind on the average of 2043 and 2046.

| Demand growth (% a year) | Weather year | Wind ($'000/MW a year) | Gas peaker ($'000/MW a year) |
| --- | --- | --- | --- |
| 0.5 | 2016 | 234 | 229 |
| 0.5 | 2019 | 224 | 3 |
| 0.5 | 2021 | 214 | 6 |
| 1.9 | 2016 | 309 | 733 |
| 1.9 | 2019 | 302 | 377 |
| 1.9 | 2021 | 332 | 470 |
| 3.3 | 2016 | 664 | 3,754 |
| 3.3 | 2019 | 599 | 2,217 |
| 3.3 | 2021 | 772 | 4,565 |
| Average | | 406 | 1,373 |
| Certainty equivalent at 1 | | 298 | 148 |
| Cost of owning | | 303 | 184 |

The peaker's average income is 7.5 times its cost of owning, yet its caution of $1.22 million per megawatt a year puts its hurdle above that average, and the firms do not build it. In two of the nine outlooks slow demand growth leaves it earning $3,000 and $6,000, and without those two its certainty equivalent would be more than twice its cost.

Wind's income is spread far less. Its worst outlook earns $214,000 against a cost of $303,000, and its caution is $107,000 per megawatt a year.

The chart shows each technology's certainty equivalent in the same forecast as a multiple of its cost of owning, as the caution setting rises from 0 to 2. A firm builds a technology while its line is above the cost of owning.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/caution_2040_phone_dark.svg">
  <source media="(max-width: 600px)" srcset="figures/caution_2040_phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="figures/caution_2040_dark.svg">
  <img alt="Five lines falling as the caution setting rises from 0 to 2. Gas peakers and combined cycle gas start at about 7.5 and 5.4 times their cost of owning and fall furthest. Batteries, wind and solar start between 1.1 and 1.8 times and fall gently. All five cross the cost of owning between settings of about 0.7 and 0.95." src="figures/caution_2040.svg">
</picture>

At 0 every line is above the cost of owning, so in this forecast a firm with no caution would have gone on building all five technologies. At 1 every line is below it, because the firms had built until nothing cleared. The gas lines fall furthest, because gas income is spread widest. [Caution and the cost of capital](DOCUMENTATION.md#caution-and-the-cost-of-capital) compares caution in full runs with the higher cost of capital a least-cost model can give a risky technology.

## Caution under a contract

A tender contract fixes a plant's income for 12 years. It leaves 32% of a gas peaker's income to the market, as [The length of the contract](DOCUMENTATION.md#the-length-of-the-contract) explains, and the model charges caution on that share alone.

In the 2040 forecast the contract cuts the peaker's caution from $1.22 million to $330,000 per megawatt a year, which brings its hurdle below its average income. The caution falls by 73%, more than the share of income the contract fixes, because what a firm gives up grows faster than the sum at stake.

## The formula

The certainty equivalent of the nine incomes is

```math
\text{certainty equivalent} = -\frac{1}{a}\ln\left(\sum_{i=1}^{9} p_i\,e^{-a x_i}\right), \qquad a = \frac{\text{caution setting}}{100{,}000}
```

In it, *x*<sub>*i*</sub> is the income in outlook *i* and *p*<sub>*i*</sub> its weight, one ninth. This is the certainty equivalent under exponential utility. *a* is the coefficient of absolute risk aversion, and the yardstick is its inverse. The model computes it in `certainty_equivalent` in [investment.py](src/investment_sandbox/investment.py).
