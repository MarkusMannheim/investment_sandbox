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

The table gives the incomes per megawatt in the forecast made in 2030, after that year's building, in the notebook's default run with caution at 1 and no tender. The notebook's last chart opens on the same forecast. Each path's average over its weather years has its own row, and the rows at the foot work through the test for each technology, with the certainty equivalent from [the formula](#the-formula) at the end of the page.

| Demand growth (% a year) | Weather year | Wind ($'000/MW a year) | Gas peaker ($'000/MW a year) |
| --- | --- | --- | --- |
| 0.5 | 2016 | 293 | 146 |
| 0.5 | 2019 | 290 | 100 |
| 0.5 | 2021 | 292 | 100 |
| 0.5 | Path average | 292 | 115 |
| 1.9 | 2016 | 312 | 245 |
| 1.9 | 2019 | 302 | 121 |
| 1.9 | 2021 | 302 | 102 |
| 1.9 | Path average | 305 | 156 |
| 3.3 | 2016 | 330 | 401 |
| 3.3 | 2019 | 324 | 253 |
| 3.3 | 2021 | 315 | 192 |
| 3.3 | Path average | 323 | 282 |
| Average | | 307 | 184 |
| Certainty equivalent at 1 | | 306 | 163 |
| Caution (average less certainty equivalent) | | 1 | 21 |
| Cost of owning | | 303 | 184 |
| Hurdle (cost of owning plus caution) | | 303 | 205 |

Figures are rounded to the nearest $1,000, so an average, caution and the hurdle can differ by 1 from the rounded figures they are worked out from.

The peaker's average income covers its cost of owning by less than $1,000, and its certainty equivalent is 11% below that cost, so the firms build no more peakers that year. Its path averages run from $115,000 with slow demand growth to $282,000 with fast growth, and at a setting of 1 the firm gives the slow path the most weight.

Wind's income is spread less. Its slow path averages $292,000 against a cost of $303,000, and its caution is less than a twentieth of the peaker's, so wind clears its hurdle in this forecast.

The chart shows each technology's certainty equivalent in the same forecast as a multiple of its cost of owning, as the caution setting rises from 0 to 2. A technology clears its hurdle while its line is above the cost of owning.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/caution_2030_phone_dark.svg">
  <source media="(max-width: 600px)" srcset="figures/caution_2030_phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="figures/caution_2030_dark.svg">
  <img alt="Five lines falling as the caution setting rises from 0 to 2. Combined cycle gas starts at about 1.14 times its cost of owning, and the other four start between 1.00 and 1.01. Gas peakers cross the cost of owning at a setting of about 0.03 and fall to 0.82 at 2. Batteries cross at about 0.15 and fall to 0.93. Combined cycle gas, wind and solar stay above it up to 2." src="figures/caution_2030.svg">
</picture>

At 0 every line is above the cost of owning. At 1 the gas peaker and the battery are below it. The other three are still above it, and the firms stopped building them that year because one more block of any of the three would have taken its certainty equivalent below its cost of owning. The peaker's line falls furthest, because its income is spread widest. [Caution and the cost of capital](DOCUMENTATION.md#caution-and-the-cost-of-capital) compares caution in full runs with the higher cost of capital a least-cost model can give a risky technology.

## Caution under a contract

A tender contract fixes a plant's income for 12 years, and the model charges caution only on the years after it. A peaker committed in 2030 starts up in 2035 and comes off its contract in 2047, 17 years after the forecast was made. From 13 years ahead the forecast has every plant earning its cost of owning on every demand path, as [The forecast and foresight](DOCUMENTATION.md#the-forecast-and-foresight) explains, so the contract leaves the firm no uncertain income.

In the 2030 forecast the contract cuts the peaker's caution from $21,000 per megawatt a year to nothing. Its hurdle falls to its cost of owning, which its average income covers.

## The formula

The certainty equivalent of the three path incomes is

```math
\text{certainty equivalent} = -\frac{1}{a}\ln\left(\sum_{i=1}^{3} p_i\,e^{-a x_i}\right), \qquad a = \frac{\text{caution setting}}{100{,}000}
```

In it, *x*<sub>*i*</sub> is the income on demand path *i*, averaged over the three weather years, and *p*<sub>*i*</sub> its weight, one third. This is the certainty equivalent under exponential utility. *a* is the coefficient of absolute risk aversion, and its inverse is called the firm's risk tolerance. The model computes it in `certainty_equivalent` in [investment.py](src/investment_sandbox/investment.py).
