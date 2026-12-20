# How caution decides what gets built

A firm in the model does not know what a new plant will earn. The forecast gives it nine possible incomes after running costs, one for each of three paths for demand growth in each of three weather years, and treats them as equally likely. Each is the level yearly income worth as much as the plant's income over its life. A plant meets many weather years in its life and the good and bad ones average out, so the firm first averages each path's income over the three weather years. A firm with no caution values the plant at the average of the three paths. A cautious firm values it at less, because it gives more weight to the paths on which the plant earns little.

The sum the firm would accept for certain in place of the three incomes is called the certainty equivalent, and caution is how far it falls below the average. The firm builds the plant if the certainty equivalent covers the cost of owning it. Put the other way round, the average must cover the cost of owning plus caution. [How the model works](DOCUMENTATION.md#the-investment-hurdle) calls that sum the hurdle.

## The caution setting

The caution setting says how much a firm dislikes uncertain income. At 0 the firm values every plant at its average income. The higher the setting, the larger its caution on any plant whose income is uncertain. The setting has no upper limit.

A coin toss shows what a setting means in dollars. Suppose a firm is offered an even gamble: on the toss of a coin it gains or loses $100,000 per megawatt a year. On average the gamble is worth nothing, the same as turning it down, so a firm at 0 does not mind whether it plays. A cautious firm would pay to avoid it, and that payment is its caution on the gamble. The table shows what the firm would give up at each setting.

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

What the firm gives up depends only on how far the outcomes sit from the average. An even chance of earning $100,000 or $300,000 puts each outcome $100,000 from the average of $200,000, as in the coin toss. A firm at 1 would accept $156,622 for certain in its place, so it gives up $43,378, the same as on the coin toss. On an even chance of earning $1.9 million or $2.1 million it would accept $1,956,622 and again give up $43,378. Economists call this constant absolute risk aversion.

## Why gas peakers are held back

The table gives the incomes per megawatt in the forecast made in 2035, after that year's building, in the notebook's default run with caution at 1 and no tender. The notebook's last chart opens on the same forecast. Each path's average over its weather years has its own row, and the rows at the foot work through the test for each technology, with the certainty equivalent from [the formula](#the-formula) at the end of the page.

| Demand growth (% a year) | Weather year | Wind ($'000/MW a year) | Gas peaker ($'000/MW a year) |
| --- | --- | --- | --- |
| 0.5 | 2016 | 297 | 235 |
| 0.5 | 2019 | 286 | 92 |
| 0.5 | 2021 | 287 | 72 |
| 0.5 | Path average | 290 | 133 |
| 1.9 | 2016 | 305 | 324 |
| 1.9 | 2019 | 295 | 105 |
| 1.9 | 2021 | 296 | 76 |
| 1.9 | Path average | 299 | 169 |
| 3.3 | 2016 | 326 | 427 |
| 3.3 | 2019 | 322 | 229 |
| 3.3 | 2021 | 325 | 174 |
| 3.3 | Path average | 324 | 276 |
| Average | | 304 | 193 |
| Certainty equivalent at 1 | | 303 | 177 |
| Caution (average less certainty equivalent) | | 1 | 16 |
| Cost of owning | | 303 | 184 |
| Hurdle (cost of owning plus caution) | | 304 | 200 |

Figures are rounded to the nearest $1,000, so an average, caution and the hurdle can differ by 1 from the rounded figures they are worked out from.

The peaker's average income is 1.05 times its cost of owning, but its certainty equivalent is 4% below that cost, so the firms build no peakers that year. Its path averages run from $133,000 with slow demand growth to $276,000 with fast growth, and at a setting of 1 the firm gives the slow path the most weight.

Wind's income is spread less. Its slow path averages $290,000 against a cost of $303,000, and its caution is less than a tenth of the peaker's, so wind clears its hurdle in this forecast.

The chart shows each technology's certainty equivalent in the same forecast as a multiple of its cost of owning, as the caution setting rises from 0 to 2. A technology clears its hurdle while its line is above the cost of owning.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/caution_2035_phone_dark.svg">
  <source media="(max-width: 600px)" srcset="figures/caution_2035_phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="figures/caution_2035_dark.svg">
  <img alt="Five lines falling as the caution setting rises from 0 to 2. Batteries start at about 1.12 times their cost of owning, combined cycle gas at 1.06, gas peakers at 1.05 and wind at 1.01. Solar starts just below 1.0 and stays there. Gas peakers cross the cost of owning at a setting of about 0.5 and fall to 0.90 at 2. Batteries cross at about 1.5 and wind at about 1.8. Combined cycle gas stays above it up to 2." src="figures/caution_2035.svg">
</picture>

At 0 every line but solar's is above the cost of owning. At 1 the gas peaker is below it too. Combined cycle gas, wind and batteries are still above it, and the firms stopped building them that year because one more block of any of the three would have taken its certainty equivalent below its cost of owning. The peaker's line and the battery's fall furthest, because their incomes are spread widest. [Caution and the cost of capital](DOCUMENTATION.md#caution-and-the-cost-of-capital) compares caution in full runs with the higher cost of capital a least-cost model can give a risky technology.

## Caution under a contract

A tender contract fixes a plant's income for 12 years, and the model charges caution only on the years after it. A peaker committed in 2035 starts up in 2040 and comes off its contract in 2052, 17 years after the forecast was made. Between 10 and 20 years ahead the forecast has every plant's income moving to its cost of owning on every demand path, as [The forecast and foresight](DOCUMENTATION.md#the-forecast-and-foresight) explains. The contract leaves the firm only the last three of those years, when the gap between the paths is at most three tenths of what it was in the tenth year.

In the 2035 forecast the contract cuts the peaker's caution from $16,000 per megawatt a year to less than $1. Its hurdle is then its cost of owning, which its average income covers.

## The formula

The certainty equivalent of the three path incomes is

```math
\text{certainty equivalent} = -\frac{1}{a}\ln\left(\sum_{i=1}^{3} p_i\,e^{-a x_i}\right), \qquad a = \frac{\text{caution setting}}{100{,}000}
```

In it, *x*<sub>*i*</sub> is the income on demand path *i*, averaged over the three weather years, and *p*<sub>*i*</sub> its weight, one third. This is the certainty equivalent under exponential utility. *a* is the coefficient of absolute risk aversion, and its inverse is called the firm's risk tolerance. The model computes it in `certainty_equivalent` in [investment.py](src/investment_sandbox/investment.py).
