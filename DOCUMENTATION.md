# How the model works

The model follows one region, hour by hour, for 20 years, from 2027 to 2046. Firms decide what to build, a year at a time, without knowing how fast demand will grow or what gas will cost. The numbers quoted below come from the notebook's default run, which follows the central demand path with the weather drawn by seed 1.

## What happens in a year

1. Dispatch works out which plant runs in each hour of the year and what the price is.
2. A forecast shows what new plant would earn.
3. Firms commit plant, one block at a time, for as long as a block still clears its hurdle once it is in the forecast.
4. If the government's forecast shows too much unmet demand, a tender buys enough plant to close the gap.
5. Demand grows and the next year begins.

At the start of each year, plant that has been finished starts up and plant at the end of its life closes.

## How prices are set

Each hour, the plant available is stacked cheapest first, and the price is the running cost of the last plant needed. Wind and solar offer at zero. Every plant offers at its running cost, so no one bids strategically.

Batteries work within a calendar day. Each day they move energy from the cheapest hours to the dearest, wherever the gap in price covers their losses. They deliver 85% of what they store. They charge only from spare capacity, either wind and solar that would otherwise be curtailed or coal and gas plant not running at full output, and never from demand response. The model does not track how full a battery is. It requires only that each day's charging and discharging balance, so a battery can discharge in the small hours with energy it charges later the same day.

Customers are paid to use less where that is cheaper than running the dearest plant. This demand response comes in four steps, priced from $300 to $10,000 per megawatt hour, and each step takes its place in the stack by its price. How much there is follows AEMO's projection for New South Wales under Step Change, as a share of peak demand, which rises from 2.57% in 2027 to 3.96% in 2046. The share is applied to the model's own peak in each year, so demand response grows with demand. Past the last step the price is the cap of $20,300, and demand that still cannot be met is counted at that price.

The table shows the stack in 2027, the first year of the run, at the default gas price of $13 per gigajoule. It leaves out batteries, which have no offer price.

| Step | Capacity (MW) | Offer ($/MWh) |
| --- | --- | --- |
| Wind and solar | 6,000 | 0 |
| Coal | 8,800 | 44 to 52 |
| Combined cycle gas | 1,000 | 96 |
| Gas peakers | 2,600 | 181 |
| Demand response, first step | 1 | 300 |
| Distillate peaker | 600 | 480 |
| Demand response, three further steps | 318 | 500 to 10,000 |
| Price cap | | 20,300 |

## The forecast and foresight

The forecast looks 10 years ahead. It dispatches three of those years, the third, the sixth and the tenth, in five outlooks. The central outlook has demand growing at the rate that is arriving and gas at the run's price. Two outlooks change demand growth alone, to a slower and a faster rate, and two change the gas price alone, to a lower and a higher price. Each outlook is dispatched in three historical weather years.

The three rates of demand growth are centred on the growth that is arriving. One is that rate, one is 1.4 percentage points a year slower and one 1.4 percentage points faster. On the central path, which grows 1.9% a year, they are 0.5%, 1.9% and 3.3%. They are treated as equally likely.

The three gas prices are set around the run's price. One is $3 per gigajoule below it, one is the run's price and one is $6 above it, which at the default of $13 makes them $10, $13 and $19. They are treated as equally likely, and the two distances are stylised.

Inside an outlook everything is known and the cheapest plant runs first, as in a least-cost model. No firm knows which outlook will arrive.

The plant in a forecast year is the plant standing or already committed, less what will have retired, plus what other firms would add by then. The model works out what they add in each outlook, from the tenth year back. In the tenth year they add each technology until one megawatt more would not earn its cost of owning. In an earlier year they add as much as pays in that year, but no more of a technology than they hold in the year after, and nothing that could not be running by then if it were committed next year. They add more in an outlook where demand grows faster. They weigh no risk and count on no tender.

Every firm uses the same forecast. What a firm takes from it is the income per megawatt that each technology would earn above its running cost in each year of its life, in each outlook and weather year. A year between two forecast years is read on a straight line between them, and a solar plant's first year, the second ahead, takes the third year's income. In a forecast year where others add a technology and are free to add more, the technology earns its cost of owning. It can earn more only in a year others cannot reach in time, or one where more plant would not pay later. After the tenth year a plant's income moves to its cost of owning over 10 years and stays there. New plant keeps arriving while it pays, and a surplus of plant clears only as plant closes and demand grows.

The firm judges a plant on the level yearly income worth as much as the income of its life, discounted at the cost of capital.

## The investment hurdle

A plant is built when the income it expects clears a hurdle: the cost of owning the plant plus the firm's caution. The cost of owning is the plant's capital cost spread over its life at a cost of capital of 7%, plus its yearly maintenance. A firm that ignored risk would build whenever expected income covered that cost.

The firms here dislike risk. A firm values an uncertain income at the certain sum it would accept in its place, which is less than the average, and the gap between the two is its caution. The caution setting fixes how strong the dislike is, and at 0 there is none. At 1, a firm facing an even chance of gaining or losing $100,000 per megawatt a year would give up about $43,000 a year to be rid of the gamble.

A firm weighs two risks, how fast demand will grow and what gas will cost. A plant meets many weather years in its life and the good and bad ones average out, so the firm first averages each outlook's income over the three weather years.

Three rates of demand growth and three gas prices make nine combinations, and the firm treats them as equally likely. The forecast dispatches five of them, the central outlook and the four that move one variable. It fills in the other four, in which both variables move, from those five.

The four are filled in for each year of the plant's life. A case that lowers the year's income leaves a share of it, and it leaves the same share at every case of the other variable. If slow demand leaves 60% of the central outlook's income and dear gas leaves 20%, the two together leave 12%. A case that raises the year's income adds a sum, and it adds the same sum at every case of the other variable. Two rises are added together. Where one case raises the income and the other lowers it, the rise is added first and the fall then takes its share.

Falls are taken as shares because two sums taken off together can leave a plant with less than nothing. Rises are added as sums because a rise can be many times the central outlook's income in a year when that income is small, and two such rises multiplied together would put the combination far above any income the forecast dispatched.

The firm then tests the plant once on the nine combinations. The income it expects is their average. Its caution is the gap between that average and the certain sum it would accept in place of the nine.

Filling in the four combinations is a stopgap, which a richer forecast is meant to replace. Dispatching all nine would take 1.8 times the computing. The filling in assumes that a case moves income by the same share, or the same sum, at every case of the other variable.

The default of 1 is a round number. [How caution decides what gets built](CAUTION.md) walks through the calculation using a forecast from the default run.

## Caution and the cost of capital

The cost of capital is 7% for every technology. That is the discount rate GenCost applies to every technology, and it is the technology-neutral rate in AEMO's inputs and assumptions for its Integrated System Plan.

A least-cost model can represent risk by giving each technology its own cost of capital. AEMO's inputs do so, at 7% for solar, 7.5% for wind, 8% for batteries, 9% for gas peakers and 10.5% for combined cycle gas in the central scenario. A higher rate makes a plant dearer by a share of its capital cost, however widely its income is spread, and the plant is still built once prices rise to cover it.

Caution depends on how widely a plant's income is spread. It is large for a gas peaker, a plant that runs only when supply is tight and so earns in a few hours that may not come. It is small for a wind farm, which earns in most hours in every outlook.

A cost of capital adds the same share to a plant's capital cost in every year of a run. What caution adds is worked out from each forecast, so it changes from year to year with what has been built and what is about to close.

The table compares the two against firms with no caution.

| | No caution | No caution, AEMO's rates by technology | Caution at 1 |
| --- | --- | --- | --- |
| Unmet demand (GWh) | 27.4 | 60.8 | 54.3 |
| Years over the reliability standard (of 20) | 4 | 9 | 9 |
| Resource cost ($bn) | 140.5 | 149.6 | 139.7 |
| Gas committed (MW) | 13,484 | 13,130 | 13,654 |
| Wind committed (MW) | 9,788 | 11,029 | 8,593 |

With AEMO's rates the system costs $9.1bn more and leaves 60.8 GWh of demand unmet, against 27.4 GWh at the single rate. With caution it costs $0.8bn less and leaves 54.3 GWh unmet.

The model keeps the single 7% and charges caution on top, so caution takes the place of the premium that differs by technology. The 7% still includes a general return for risk, so the two may overlap.

## What the firms build

When any technology clears its hurdle, a firm tries one block of the technology furthest past it in dollars per megawatt. A block is 4% of peak demand, about 500 MW in 2027. The forecast is then made again with the block in it. The block takes the place of as much of the same technology as others would have added, so it lowers what the plant can expect to earn only in the years where others would have added less than a block. The firm commits the block only if the plant still clears its hurdle, and otherwise tries the technology next furthest past it. The firms look again after each block committed, and the year's building stops when no technology's block clears its hurdle once it is in the forecast.

Five technologies can be built: gas peakers, combined cycle gas, wind, solar and batteries of 4 hours. Solar takes 2 years to build, wind and batteries 3, gas peakers 5 and combined cycle gas 6. These lead times are AEMO's, from the inputs to its Integrated System Plan.

The starting fleet has four coal stations, which close in 2029, 2033, 2036 and 2040. They are 8,800 MW of the model's 22,000 MW of plant in 2027, so the firms have to replace them as well as meet growing demand.

No firm can build its way out of a shortfall that is nearer than the lead times. In the default run the first closure takes out 3,000 MW in 2029, when the only new plant that can be running is solar, and 7.3 GWh goes unmet that year in all three runs.

## How the tender works

The tender is held each year after the firms decide, so it buys only what they leave short. The government makes its own forecast 6 years ahead, which is far enough for any bidder to be built in time. It counts only plant standing or already committed, without the plant that others add in the firms' forecast, and it reads unmet demand in the central outlook, averaged over the three weather years. AEMO's reliability forecast also tests the standard on a central scenario, counting only plant existing, committed or anticipated. The model has nothing that stands for AEMO's anticipated projects. The tender is held when unmet demand in the government's forecast is above the reliability standard, which is 0.002% of demand, as in the National Electricity Market, and it buys plant a block at a time until unmet demand is back at the standard.

Each block goes to the technology whose contract is expected to cost least for each megawatt hour of unmet demand it removes. The model adds each bid in turn to the government's forecast, for the unmet demand it removes, and to the firms' forecast, for what the plant is expected to earn. Gas peakers, combined cycle gas and batteries can bid.

A contract pays the plant a fixed sum each year and takes the plant's market income in return, for 12 years. After that the plant earns what the market pays. The fixed sum is the lowest at which a firm would build, judged on the firms' forecast. The firm counts what it expects to earn in the years after the contract, less its caution on those years, and the fixed sums make up the rest of what the plant costs over its life.

The government that runs the tender pays the fixed sums and receives the market income. The difference is the underwriting cost, and the model reports it apart from the consumers' bill.

The plant the tender buys enters later forecasts and lowers what new plant can expect to earn, so the firms build less for themselves.

## The length of the contract

The tender keeps buying plant until the government's forecast meets the reliability standard, so the length of the contracts does not change when it stops.

A contract fixes a plant's income in the years it covers, and the firm charges caution only on the years after it. A short contract leaves uncertain years to the market, and the firm counts them at the certain sum it would accept in their place. Its fixed sum is above the plant's cost of owning if those years are worth less than the plant costs in them, and below it if they are worth more.

From 20 years ahead the forecast has every plant earning its cost of owning in every outlook. A contract that runs to that point, or to the end of the plant's life, leaves the firm no uncertain income, and its fixed sum is the plant's cost of owning. That takes 14 years for combined cycle gas and 15 years for a gas peaker or a battery. The default of 12 years leaves each bidder a few years in which the outlooks have not yet met. The gap between them has narrowed by then, so little caution is left.

The model puts no price on the risk the government carries under the contracts, and a longer contract moves more of that risk to the government.

## The gas price

Gas plant pays the gas price on the gas it burns, and the price is the same in every year of a run. The default is $13 per gigajoule, which is the price in AEMO's Step Change scenario for a new combined cycle plant in New South Wales, averaged over 20 years and rounded.

The running costs in the model's data are stated at that price. At another price a plant's running cost moves by the gas it burns for each megawatt hour, which in AEMO's inputs is 7.25 gigajoules for a new combined cycle plant and 10.93 for a new gas peaker. At $10 per gigajoule a new peaker runs at $148 per megawatt hour, against $181 at the default, and a new combined cycle plant at $74, against $96. The peaker that burns distillate pays no gas price.

The run's price is the central case of the forecast's three gas prices in every year.

## The carbon price

From a chosen year, coal and gas pay a carbon price on each tonne they emit, which adds to their running cost and so to their offer. The price is a share of the Australian Energy Regulator's value of emissions reduction, which in the model's dollars rises from $89 a tonne in 2027 to $344 in 2046. At 100% they pay the full value, and at 0%, the default, there is no price. A full price in 2030 adds $99 a megawatt hour to the offer of coal and $41 to that of a new combined cycle plant, which puts combined cycle gas ahead of coal in the stack. The money goes to the government and is reported as the carbon price paid.

The firms know the price and when it starts, as they know when coal closes. The forecast looks 10 years ahead, so a price that starts in 2040 first enters it in 2030. The AER's values end in 2050, and the forecast holds the last of them in later years. Coal still closes on its fixed dates.

## The outputs

- Unmet demand is the energy that could not be supplied.
- The average price paid is what a megawatt hour cost consumers at the spot price.
- Hours at the price cap count how often plant and demand response ran out.
- The bill is what consumers pay for energy: supply at the spot price and unmet demand at the price cap.
- Underwriting is reported on two measures. One is what the contracts cost during the 20 years of the run. The other is what they were expected to cost over their whole terms when they were signed, which counts the years after the run ends.
- The carbon price paid is what coal and gas pay the government on their emissions.
- The resource cost is what it costs to build and run the system: fuel and demand response, the maintenance of plant and the capital cost of plant committed during the run.
- Emissions are the tonnes of carbon dioxide equivalent from coal and gas. The emissions intensity divides them by the energy that coal, gas, wind and solar generated, and the renewable share is the part of that energy from wind and solar.
- Megawatts committed are reported by technology, for the firms and for the tender.

Unmet demand is small in energy, and it is best read against the reliability standard. With caution at 1 it is 54.3 GWh over the run, which is 0.0037% of demand, against a standard of 0.002%. It falls in nine of the 20 years, and all nine are over the standard. The resource cost leaves it out. Planning studies count it separately, at about $31,000 per megawatt hour for New South Wales in AEMO's inputs, which would put it at $1.7bn with caution at 1.

The bill and the resource cost can move apart. With caution at 1 the average price rises from $138 to $144 per megawatt hour and the bill from $203.4bn to $212.9bn, while the resource cost falls from $140.5bn to $139.7bn. Consumers pay more through high prices in the hours when supply is short.

## Settings to change

| Setting | What it changes | What to look for |
| --- | --- | --- |
| Caution | How strongly the firms dislike risk | From a setting of 0.5, unmet demand and the price are higher than at 0, and the resource cost is 0.6% to 0.9% lower |
| Demand path | Whether the low, central or high path arrives | How much is built and how much the contracts cost |
| Seed | The weather year drawn for each year of the run | Prices and unmet demand change, and what is built changes little |
| Bidders | The technologies that can bid in the tender | What the tender buys and whether it closes the gap |
| Contract length | The years a contract fixes a plant's income for | Below 15 years the fixed sum moves away from the plant's cost of owning |
| Reliability standard | The unmet demand the government accepts in its forecast | How much the tender buys |
| Gas price | What gas plant pays for each gigajoule of gas it burns | What gas plant is built, and the price in the hours when gas sets it |
| Carbon price | The share of the AER's value of emissions reduction that coal and gas pay on each tonne they emit | Emissions fall and wind and solar take a larger share of generation. The price and the resource cost rise |
| First year of the carbon price | The year coal and gas start to pay it | The price enters the forecast 10 years before it starts |

## What the model leaves out

This model is a much simplified version of a larger model of the whole National Electricity Market that follows the same yearly loop.

It simplifies the market in these ways.

- There is one region, with no network inside it and no interconnectors to other regions.
- Dispatch is hourly, and nothing limits how quickly a plant starts or changes its output.
- The weather comes from three historical years.
- The plant is 21 stylised stations, with five technologies to build.
- Storage is batteries of 4 hours, which move energy within a day. There is no pumped hydro and there are no dams.
- The forecast's three demand paths keep the same spread and the same odds every year, whatever demand has done.
- The forecast's three gas prices keep the same distances from the run's price and the same odds every year.
- The forecast dispatches no outlook in which demand growth and the gas price both move. It fills those combinations in, as a stopgap, and gives all nine combinations the same odds, which treats the two variables as independent.
- The forecast dispatches three of the 10 years it looks ahead and reads the years between them on a straight line.
- The other firms in the forecast weigh no risk and count on no tender, and a new plant takes the place only of plant of the same technology that they would have added.
- The firms are identical. They share one forecast and one caution setting.
- A firm judges each plant on its own income and ignores the rest of its portfolio. Whether a new plant would complement or undermine the income from what the firm already owns does not change that plant's hurdle.
- Firms sell at the spot price alone. There is no market in contracts between generators and retailers.
- The government has one instrument, a reliability tender held once a year.
- Plant closes on its retirement date and never earlier because it is losing money.
- Costs do not change during the run. A plant costs the same to build in 2046 as in 2027, and fuel prices do not move.
