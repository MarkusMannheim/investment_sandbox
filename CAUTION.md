# How caution decides what gets built

A firm in the model does not know what a new plant will earn, because it does not know how fast demand will grow or what gas will cost. The forecast gives it three rates of demand growth and three gas prices, which make nine combinations, and treats the nine as equally likely. For each combination the firm has the level yearly income, after running costs, that is worth as much as the plant's income over its life. A firm with no caution values the plant at the average of the nine. A cautious firm values it at less, because it gives more weight to the combinations in which the plant earns little.

The sum the firm would accept for certain in place of the nine incomes is called the certainty equivalent, and caution is how far it falls below the average. The firm builds the plant if the certainty equivalent covers the cost of owning it. Put the other way round, the average must cover the cost of owning plus caution. [How the model works](DOCUMENTATION.md#the-investment-hurdle) calls that sum the hurdle.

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

## Nine combinations from five outlooks

The forecast dispatches five outlooks. In the central one demand grows at the rate that is arriving and gas is at the run's price. Two outlooks move demand growth alone and two move the gas price alone. Each is dispatched in three weather years. A plant meets many weather years in its life and the good and bad ones average out, so the firm averages each outlook's income over the three. The forecast dispatches no outlook in which demand growth and the gas price both move, and it fills in those four combinations from the five outlooks it has.

The grid shows a gas peaker's income in the nine combinations in the forecast made in 2031, after that year's building, in the notebook's default run with caution at 1 and no tender. The solid cards are the five outlooks dispatched and the dashed boxes are the four combinations filled in.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/caution_grid_2031_phone_dark.svg">
  <source media="(max-width: 600px)" srcset="figures/caution_grid_2031_phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="figures/caution_grid_2031_dark.svg">
  <img alt="A grid of nine incomes for a gas peaker, in thousands of dollars per megawatt a year, with rows for slow, central and fast demand growth and columns for gas at $10, $13 and $19. The middle row and the middle column are solid cards, the five outlooks dispatched: 175 in the central outlook, 141 with slow demand, 199 with fast demand, 278 with gas at $10 and 159 with gas at $19. The four corners are dashed boxes, filled in: 186 with slow demand and gas at $10, 134 with slow demand and gas at $19, 302 with fast demand and gas at $10 and 175 with fast demand and gas at $19." src="figures/caution_grid_2031.svg">
</picture>

The four are filled in for each year of the plant's life. A case that lowers the year's income leaves a share of it, and it leaves the same share at every case of the other variable. Suppose a plant earns $100,000 in a year in the central outlook, $60,000 with slow demand and $20,000 with dear gas. Slow demand leaves 60% and dear gas leaves 20%, so the two together leave 12%, which is $12,000. A case that raises the year's income adds a sum, and it adds the same sum at every case of the other variable. If fast demand adds $30,000 and cheap gas adds $50,000, the two together add $80,000. Where one case raises the income and the other lowers it, the rise is added first and the fall then takes its share.

Falls are taken as shares because sums can leave a plant with less than nothing. In that example the two falls are $40,000 and $80,000, which together are more than the $100,000 the plant earns. Rises are added as sums because a rise can be many times the central outlook's income in a year when that income is small, and two such rises multiplied together would put the combination far above any income the forecast dispatched.

Each figure in the grid is a level income over the plant's life, and the four corners are filled in year by year before the level income is taken. A corner therefore need not match what the two rules would give from the grid's other figures. The corner with slow demand and gas at $10 is 106% of the central income, where the rules applied to the grid's figures would give 127%. Slow demand takes its largest share in the peaker's first years, which are the years when cheap gas adds most.

Cheap gas raises the peaker's income in this forecast and dear gas lowers it, because of what the other firms in the forecast build. With gas at $10 they add no wind, solar or batteries. They add combined cycle gas, which takes 6 years to build, so there is less plant than in the central outlook when the peaker starts in the fifth year. With gas at $19 they add more than twice the wind and batteries they add in the central outlook.

Filling in the four combinations is a stopgap, which a richer forecast is meant to replace. Dispatching all nine would take 1.8 times the computing. The filling in assumes that a case moves income by the same share, or the same sum, at every case of the other variable.

## Why gas peakers are held back

The table gives the nine incomes per megawatt for wind and a gas peaker in the same forecast, with the four filled in set in italics. The notebook's last chart opens on this forecast. The rows at the foot work through the test for each technology, with the certainty equivalent from [the formula](#the-formula) at the end of the page.

| Demand growth (% a year) | Gas price ($ per gigajoule) | Wind ($'000/MW a year) | Gas peaker ($'000/MW a year) |
| --- | --- | --- | --- |
| 0.5 | 10 | *291* | *186* |
| 0.5 | 13 | 296 | 141 |
| 0.5 | 19 | *313* | *134* |
| 1.9 | 10 | 298 | 278 |
| 1.9 | 13 | 303 | 175 |
| 1.9 | 19 | 321 | 159 |
| 3.3 | 10 | *307* | *302* |
| 3.3 | 13 | 312 | 199 |
| 3.3 | 19 | *330* | *175* |
| Average | | 308 | 194 |
| Certainty equivalent at 1 | | 307 | 182 |
| Caution (average less certainty equivalent) | | 1 | 13 |
| Cost of owning | | 303 | 184 |
| Hurdle (cost of owning plus caution) | | 303 | 196 |

Figures are rounded to the nearest $1,000, so an average, caution and the hurdle can differ by 1 from the rounded figures they are worked out from.

The peaker's average income is 1.06 times its cost of owning, but its certainty equivalent is 1% below that cost, so the firms build no peakers that year. Its nine incomes run from $134,000 to $302,000, and at a setting of 1 the firm gives the lowest the most weight.

Wind's income is spread less. Its nine incomes run from $291,000 to $330,000 against a cost of $303,000, and its caution is about a twentieth of the peaker's, so wind clears its hurdle in this forecast.

The chart shows each technology's certainty equivalent in the same forecast as a multiple of its cost of owning, as the caution setting rises from 0 to 2. A technology clears its hurdle while its line is above the cost of owning.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="figures/caution_2031_phone_dark.svg">
  <source media="(max-width: 600px)" srcset="figures/caution_2031_phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="figures/caution_2031_dark.svg">
  <img alt="Five lines falling as the caution setting rises from 0 to 2. Combined cycle gas starts at about 1.09 times its cost of owning, gas peakers at 1.06, wind and solar at 1.02 and batteries at 0.99. Gas peakers cross the cost of owning at a setting of about 0.8 and fall to 0.94 at 2. Combined cycle gas falls to 1.02 and batteries to 0.95. Wind and solar fall by less than 0.01." src="figures/caution_2031.svg">
</picture>

At 0 every line but the battery's is above the cost of owning. At 1 the gas peaker is below it too. Combined cycle gas, wind and solar are still above it, and the firms stopped building them that year because one more block of any of the three would have taken its certainty equivalent below its cost of owning. The peaker's line falls furthest, because its incomes are spread widest. [Caution and the cost of capital](DOCUMENTATION.md#caution-and-the-cost-of-capital) compares caution in full runs with the higher cost of capital a least-cost model can give a risky technology.

## Caution under a contract

A tender contract fixes a plant's income for 12 years, and the model charges caution only on the years after it. A peaker committed in 2031 starts up in 2036 and comes off its contract in 2048, 17 years after the forecast was made. Between 10 and 20 years ahead the forecast has every plant's income moving to its cost of owning in every outlook, as [The forecast and foresight](DOCUMENTATION.md#the-forecast-and-foresight) explains. The contract leaves the firm only the last three of those years, when the gap between the outlooks is at most three tenths of what it was in the tenth year.

In the 2031 forecast the contract cuts the peaker's caution from $13,000 per megawatt a year to less than $1. Its hurdle is then its cost of owning, which its average income covers.

## The formula

The certainty equivalent of the nine incomes is

```math
\text{certainty equivalent} = -\frac{1}{a}\ln\left(\sum_{i=1}^{9} p_i\,e^{-a x_i}\right), \qquad a = \frac{\text{caution setting}}{100{,}000}
```

In it, *x*<sub>*i*</sub> is the plant's income in combination *i* and *p*<sub>*i*</sub> its weight, one ninth. This is the certainty equivalent under exponential utility. *a* is the coefficient of absolute risk aversion, and its inverse is called the firm's risk tolerance. The model computes it in `certainty_equivalent` in [investment.py](src/investment_sandbox/investment.py).

In one year of the plant's life, the income filled in for a combination is

```math
x = \left(c + \max(d - c,\,0) + \max(g - c,\,0)\right)\times\min\left(\frac{d}{c},\,1\right)\times\min\left(\frac{g}{c},\,1\right)
```

In it, *c* is the year's income in the central outlook, *d* its income in the outlook with the combination's rate of demand growth and *g* its income in the outlook with the combination's gas price. Where the central outlook earns nothing in the year there is no share to take, and the income is *d* plus *g*. The model computes it in `combinations` in [forward.py](src/investment_sandbox/forward.py).
