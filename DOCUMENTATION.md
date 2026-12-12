# How the model works

The model follows one region, hour by hour, for 20 years, from 2027 to 2046. Firms decide what to build, a year at a time, without knowing how fast demand will grow. The numbers quoted below come from the notebook's default run, which follows the central demand path with the weather drawn by seed 1.

## What happens in a year

1. Dispatch works out which plant runs in each hour of the year and what the price is.
2. A forecast shows what new plant would earn.
3. Firms commit plant, one block at a time, for as long as a block still clears its hurdle once it is in the forecast.
4. If the forecast still shows too much unmet demand, a government tender buys enough plant to close the gap.
5. Demand grows and the next year begins.

At the start of each year, plant that has been finished starts up and plant at the end of its life closes.

## How prices are set

Each hour, the plant available is stacked cheapest first, and the price is the running cost of the last plant needed. Wind and solar offer at zero. Every plant offers at its running cost, so no one bids strategically.

Batteries work within a calendar day. Each day they move energy from the cheapest hours to the dearest, wherever the gap in price covers their losses. They deliver 85% of what they store. They charge only from spare capacity, either wind and solar that would otherwise be curtailed or coal and gas plant not running at full output, and never from demand response. The model does not track how full a battery is. It requires only that each day's charging and discharging balance, so a battery can discharge in the small hours with energy it charges later the same day.

Customers are paid to use less where that is cheaper than running the dearest plant. This demand response comes in four steps, priced from $300 to $10,000 per megawatt hour, and each step takes its place in the stack by its price. How much there is follows AEMO's projection for New South Wales under Step Change, as a share of peak demand, which rises from 2.57% in 2027 to 3.96% in 2046. The share is applied to the model's own peak in each year, so demand response grows with demand. Past the last step the price is the cap of $20,300, and demand that still cannot be met is counted at that price.

The table shows the stack in 2027, the first year of the run. It leaves out batteries, which have no offer price.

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

The forecast looks at two years, 3 and 6 years ahead. It dispatches each of them in nine outlooks: three paths for demand growth, each in three historical weather years. The nine are treated as equally likely.

The three paths are centred on the growth that is arriving. One grows at that rate, one 1.4 percentage points a year slower and one 1.4 percentage points faster. On the central path, which grows 1.9% a year, they are 0.5%, 1.9% and 3.3%.

Inside an outlook everything is known and the cheapest plant runs first, as in a least-cost model. No firm knows which outlook will arrive.

The plant in a forecast year is the plant standing or already committed, less what will have retired, plus what others are assumed to add before that year. For each technology the model averages the megawatts committed a year over its lead time, the years it takes to build, and assumes commitments continue at that rate. The average comes to the plant under construction divided by the lead time, and at the start of the run it is worked out from the plant under construction then. The assumed additions are the same on every demand path, and they do not respond to the prices the forecast shows.

There is one forecast at a time, and every firm and the government's tender use the same one. What a firm takes from it is the income per megawatt that each technology would earn above its running cost in each outlook. A plant is judged on the forecast years by which it could be running. Wind, solar and batteries can be built within 3 years, so their income is averaged over the two years. Gas takes 5 or 6 years, so it is judged on the sixth year alone.

## The investment hurdle

A plant is built when the income it expects clears a hurdle: the cost of owning the plant plus the firm's caution. The cost of owning is the plant's capital cost spread over its life at a cost of capital of 7%, plus its yearly maintenance. A firm that ignored risk would build whenever expected income covered that cost.

The firms here dislike risk. A firm values an uncertain income at the certain sum it would accept in its place, which is less than the average, and the gap between the two is its caution. The caution setting fixes how strong the dislike is, and at 0 there is none. At 1, a firm facing an even chance of gaining or losing $100,000 per megawatt a year would give up about $43,000 a year to be rid of the gamble.

The risk a firm weighs is which demand path arrives. A plant meets many weather years in its life and the good and bad ones average out, so the firm first averages each path's income over the three weather years, then charges caution on the spread between the three paths.

The default of 1 is a round number. [How caution decides what gets built](CAUTION.md) walks through the calculation using a forecast from the default run.

## Caution and the cost of capital

The cost of capital is 7% for every technology. That is the discount rate GenCost applies to every technology, and it is the technology-neutral rate in AEMO's inputs and assumptions for its Integrated System Plan.

A least-cost model can represent risk by giving each technology its own cost of capital. AEMO's inputs do so, at 7% for solar, 7.5% for wind, 8% for batteries, 9% for gas peakers and 10.5% for combined cycle gas in the central scenario. A higher rate makes a plant dearer by a share of its capital cost, however widely its income is spread, and the plant is still built once prices rise to cover it.

Caution depends on how widely a plant's income is spread. It is large for a gas peaker, a plant that runs only when supply is tight and so earns in a few hours that may not come. It is small for a wind farm, which earns in most hours on every path.

A cost of capital adds the same share to a plant's capital cost in every year of a run. What caution adds is worked out from each forecast, so it changes from year to year with what has been built and what is about to close.

The table compares the two against firms with no caution.

| | No caution | No caution, AEMO's rates by technology | Caution at 1 |
| --- | --- | --- | --- |
| Years with unmet demand (of 20) | 6 | 6 | 14 |
| Resource cost ($bn) | 139.7 | 148.9 | 141.6 |
| Gas committed (MW) | 17,423 | 16,856 | 11,445 |
| Wind committed (MW) | 8,447 | 7,789 | 12,609 |

With AEMO's rates the system costs $9.3bn more and demand goes unmet in six of the 20 years, as it does with no caution. With caution it costs $1.9bn more and demand goes unmet in 14.

The model keeps the single 7% and charges caution on top, so caution takes the place of the premium that differs by technology. The 7% still includes a general return for risk, so the two may overlap.

## What the firms build

When any technology clears its hurdle, a firm tries one block of the technology furthest past it in dollars per megawatt. A block is 4% of peak demand, about 500 MW in 2027. The forecast is rebuilt with the block in it, which usually lowers what the plant can expect to earn. The firm commits the block only if the plant still clears its hurdle, and otherwise tries the technology next furthest past it. The firms look again after each block committed, and the year's building stops when no technology's block clears its hurdle once it is in the forecast.

Five technologies can be built: gas peakers, combined cycle gas, wind, solar and batteries of 4 hours. Solar takes 2 years to build, wind and batteries 3, gas peakers 5 and combined cycle gas 6. These lead times are AEMO's, from the inputs to its Integrated System Plan.

The starting fleet has four coal stations, which close in 2029, 2033, 2036 and 2040. They are 8,800 MW of the model's 22,000 MW of plant in 2027, so the firms have to replace them as well as meet growing demand.

No firm can build its way out of a shortfall that is nearer than the lead times. In the default run the first closure takes out 3,000 MW in 2029, when the only new plant that can be running is solar, and 7.3 GWh goes unmet that year with or without caution or a tender.

## How the tender works

The tender is held each year after the firms decide, so it buys only what they leave short. It reads the forecast 6 years ahead, which is far enough for any bidder to be built in time. It is held when that forecast shows unmet demand, averaged over the nine outlooks, above the reliability standard, which is 0.002% of demand, as in the National Electricity Market. It buys plant a block at a time until the forecast is back at the standard.

Each block goes to the technology whose contract is expected to cost least for each megawatt hour of unmet demand it removes. The model measures that by adding each bid to the forecast in turn. Gas peakers, combined cycle gas and batteries can bid.

A contract pays the plant a fixed sum each year and takes the plant's market income in return, for 12 years. After that the plant earns what the market pays. The fixed sum is the lowest at which a firm would build. The firm counts what it expects to earn in the years after the contract, less its caution, and the fixed sums make up the rest of what the plant costs over its life.

The government that runs the tender pays the fixed sums and receives the market income. The difference is the underwriting cost, and the model reports it apart from the consumers' bill.

The plant the tender buys enters later forecasts and lowers what new plant can expect to earn, so the firms build less for themselves.

## The length of the contract

Changing the length of the contracts changes their cost and changes reliability very little, because the tender keeps buying plant until the forecast meets the reliability standard.

A longer contract fixes more of a plant's income, and the firm adds caution only for the share left to the market. The model weights each year by its value at the 7% cost of capital, and on that basis a 12-year contract fixes 68% of the income of a plant that lasts 25 years.

A longer contract costs less each year but is paid for more years. The model puts no price on the risk the government carries under the contracts, and a longer contract moves more of that risk to the government.

## The carbon price

From a chosen year, coal and gas pay a carbon price on each tonne they emit, which adds to their running cost and so to their offer. The price is a share of the Australian Energy Regulator's value of emissions reduction, which in the model's dollars rises from $89 a tonne in 2027 to $344 in 2046. At 100% they pay the full value, and at 0%, the default, there is no price. A full price in 2030 adds $99 a megawatt hour to the offer of coal and $41 to that of a new combined cycle plant, which puts combined cycle gas ahead of coal in the stack. The money goes to the government and is reported as the carbon price paid.

The firms know the price and when it starts, as they know when coal closes. They judge a plant on its income 3 and 6 years ahead, so a price that starts in 2035 first enters the forecast in 2029, and a gas plant's test does not see the price keep rising through the plant's life. Coal still closes on its fixed dates.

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

Unmet demand is small in energy, and it is best read against the reliability standard. With caution at 1 it is 266.7 GWh over the run, which is 0.0181% of demand and 9.0 times the standard of 0.002%. The resource cost leaves it out. Planning studies count it separately, at about $31,000 per megawatt hour for New South Wales in AEMO's inputs, which would put it at $8.4bn with caution at 1.

The bill and the resource cost can move apart. With caution at 1 the average price rises from $127 to $178 per megawatt hour and the bill from $188bn to $268bn, while the resource cost rises from $139.7bn to $141.6bn. Consumers pay more through high prices in the hours when supply is short.

## Settings to change

| Setting | What it changes | What to look for |
| --- | --- | --- |
| Caution | How strongly the firms dislike risk | Unmet demand and the price rise with the setting, and the resource cost rises far less |
| Demand path | Whether the low, central or high path arrives | How much is built and how much the contracts cost |
| Seed | The weather year drawn for each year of the run | Prices and unmet demand change, and what is built changes little |
| Bidders | The technologies that can bid in the tender | What the tender buys and whether it closes the gap |
| Contract length | The years a contract fixes a plant's income for | The contracts cost less in each year and run for more years |
| Reliability standard | The unmet demand the government accepts in the forecast | How much the tender buys |
| Carbon price | The share of the AER's value of emissions reduction that coal and gas pay on each tonne they emit | Emissions fall and wind and solar take a larger share of generation. The price and the resource cost rise |
| First year of the carbon price | The year coal and gas start to pay it | The firms build more wind and solar from 6 years before, when the price enters the forecast |

## What the model leaves out

This model is a much simplified version of a larger model of the whole National Electricity Market that follows the same yearly loop.

It simplifies the market in these ways.

- There is one region, with no network inside it and no interconnectors to other regions.
- Dispatch is hourly, and nothing limits how quickly a plant starts or changes its output.
- The weather comes from three historical years.
- The plant is 21 stylised stations, with five technologies to build.
- Storage is batteries of 4 hours, which move energy within a day. There is no pumped hydro and there are no dams.
- The forecast's three demand paths keep the same spread and the same odds every year, whatever demand has done.
- The firms are identical. They share one forecast and one caution setting.
- A firm judges each plant on its own income and ignores the rest of its portfolio. Whether a new plant would complement or undermine the income from what the firm already owns does not change that plant's hurdle.
- Firms sell at the spot price alone. There is no market in contracts between generators and retailers.
- The government has one instrument, a reliability tender held once a year.
- Plant closes on its retirement date and never earlier because it is losing money.
- Costs do not change during the run. A plant costs the same to build in 2046 as in 2027, and fuel prices do not move.
