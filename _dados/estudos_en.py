# -*- coding: utf-8 -*-
"""Negócios em Dados em inglês. Mesma marcação de estudos.py; "pt" é o slug do artigo em português."""
EN = [
dict(pt="imposto-das-janelas-limites-tributarios-empresa", slug="window-tax-thresholds-brazil-business", area="Tax", crumb="Window tax",
 title="The window tax and the thresholds that steer a business",
 h1="England's window tax and the tax thresholds that make decisions for your company",
 desc="In 18th-century England, families bricked up windows to pay less tax. A study of 493 houses helps companies in Brazil decide about tax brackets and limits.",
 curta="when a tax jumps at a threshold, people stop just short of it, even when that makes them worse off. It happened with English windows and it happens with Brazil's Simples Nacional regime. Before you hold back growth to stay in a bracket, compare the cost of crossing with the cost of staying.",
 corpo="""
In 1696 England began taxing windows. The idea looked reasonable. A house with many windows belonged to someone rich, and the inspector could count them from the street. The tax was meant to last three years. It was repealed in 1851, after 155.

FOTO|imposto-das-janelas

What families did about it will sound familiar to any company that has considered billing less in December to stay in a tax bracket.

## What 493 houses show
Between 1747 and 1757, a house with fewer than ten windows did not pay the per-window charge. With ten, the family paid six pence on every window. With 15, nine pence. With 20, one shilling. The tenth window made the first nine taxable too.

Economists Wallace Oates and Robert Schwab found records of 493 houses from that period. If the tax had influenced nobody, the number of windows would spread out smoothly. Instead, houses pile up just below each threshold.

GRAF|Houses stopped one window before the tax|Share of houses in the sample, by number of windows (1747 to 1757)|Oates and Schwab, Lincoln Institute of Land Policy
: 8 windows = 3.9 | 3.9%
: 9 windows (last exempt number) = 18.4 | 18.4% | *
: 10 windows = 4.6 | 4.6%
: 14 windows (before the 9 pence rate) = 16.6 | 16.6% | *
: 19 windows (before the 1 shilling rate) = 7.1 | 7.1% | *

When the exemption fell to fewer than eight windows in the 1760s, the pile moved with it. In a second sample of 170 houses, 28.2% had exactly seven.

FICHA
: Authors = Wallace Oates and Robert Schwab, published by the Lincoln Institute of Land Policy
: Data = Tax records of 493 English houses from 1747 to 1757 and 170 houses from 1761 to 1765
: Result = Houses cluster at the last number before each increase
: Limits = Small sample of surviving records; the cost is estimated with an economic model

## The expensive part never appeared on the bill
A family that bricked up a window saved tax and then lived in a dark house. That second cost earned the government nothing. Economists call it deadweight loss. For houses sitting at a threshold, the authors estimate a loss of about 62% of the tax paid. Across all houses, 14%.

CTAM|Hello! I read the article on tax thresholds and would like to review our company's tax regime in Brazil.|Is your Brazilian company close to a revenue limit? We calculate the cost of crossing it and the cost of staying.

## Where the windows are in Brazil
Simples Nacional is the simplified regime for companies with revenue up to R$ 4.8 million a year. Moving between its brackets is gradual, because the table includes a deduction. Earning one more real does not cost you money. The real steps are elsewhere:

- **Factor R.** Many service companies pay under a cheaper table if payroll reaches 28% of revenue, and under a dearer one if it does not.
- **R$ 3.6 million sublimit.** Above it, state tax (ICMS) and city tax (ISS) leave the single payment and are calculated separately.
- **R$ 4.8 million ceiling.** Cross it and the company leaves the regime.

### An example with Factor R
A service company bills R$ 360,000 in 12 months. Under the 2026 tables:

| | Payroll at 27% | Payroll at 28% |
| Payroll in 12 months | R$ 97,200 | R$ 100,800 |
| Table that applies | V | III |
| Effective rate | 16.75% | 8.60% |
| Tax for the year | R$ 60,300 | R$ 30,960 |

For lack of R$ 3,600 in payroll, the company pays R$ 29,340 more. Here the step punishes whoever is not looking.

## When holding back costs more than the tax
The opposite mistake is more common. The owner turns down an order in November, delays an invoice or opens a second company in a relative's name just to stay in the regime. The window is closed. The tax is smaller, and so is the company.

Suppose a company has billed R$ 4.7 million this year and receives a R$ 300,000 order in December, with a 25% margin. Refusing it costs R$ 75,000 for certain. If the change of regime would add R$ 40,000 in tax next year, accepting was the better choice. If it would add R$ 120,000, try delivering in January or raising the price.

In our reading, holding back sales for more than a few months rarely pays. And splitting an operation between companies that share cash, staff and management can be treated as a sham by the tax authorities.

## What to do before March 2027
1. **Add up the last 12 months** Revenue and payroll by month, with a projection to June.
2. **Mark the distance to each limit** Less than 10% calls for a detailed calculation.
3. **Calculate both sides** Tax, payroll charges and the margin on the sale you would refuse.
4. **Include CBS and IBS** From March 1 to 31, 2027, companies in Simples decide whether to pay the two new taxes separately in the second half of the year. The choice changes the tax credit your customer receives.

If the result is close to a tie, choose the path that lets the company grow. Our page on [Brazil tax reform consulting](/en/brazil-tax-reform-consulting/) explains how we work with your accountant on this.
""",
 pitch="We review revenue, payroll and contracts for the last 12 months and tell you in writing which regime fits your company in Brazil. Your accountant takes part in the calculation.",
 msg="Hello! I read the article on the window tax and would like to review our tax regime in Brazil.",
 chamada="Is your company holding back growth in Brazil because of tax? The first conversation has no cost.",
 faq=[("Did the window tax really exist?", "Yes. England introduced it in 1696 and repealed it in 1851. Some British buildings still have bricked-up windows, although not all of them were closed because of the tax."),
      ("Can billing more under Simples Nacional leave a company with less money?", "Not within the brackets, because the deduction smooths the change. The problem appears at Factor R, at the R$ 3.6 million sublimit and at the R$ 4.8 million ceiling."),
      ("Can a foreign-owned company use Simples Nacional?", "In general, no. The law bars companies that have a partner resident abroad or another company as a partner. Check the structure before choosing the regime.")]),

dict(pt="preco-ou-volume-1-por-cento-lucro-operacional", slug="price-or-volume-1-percent-operating-profit", area="Finance", crumb="Price or volume",
 title="Price or volume: what 1% does to operating profit",
 h1="Price, volume or cost: where 1% adds the most profit",
 desc="A study of 2,463 companies found that a 1% higher price raises operating profit by 11.1%, against 3.3% for volume. See the math on discounts for your company.",
 curta="across 2,463 companies, a 1% higher price raised operating profit by 11.1% on average. The same 1% in volume added 3.3%. The reverse applies to discounts. Cutting the price by 5% can require 14% more sales just to break even.",
 corpo="""
When profit gets tight, the usual reaction is to sell more. Hire a salesperson, spend more on ads, run a promotion. A study published in the Harvard Business Review suggests looking elsewhere first.

In 1992, McKinsey consultants Michael Marn and Robert Rosiello used average figures from 2,463 companies to answer a simple question. If you improve one thing by 1% and keep the rest unchanged, how much does profit move?

GRAF|Price weighs more than volume|Average increase in operating profit for each 1% improvement|Marn and Rosiello, Harvard Business Review, 1992
: Price = 11.1 | 11.1% | *
: Variable cost = 7.8 | 7.8%
: Sales volume = 3.3 | 3.3%
: Fixed cost = 2.3 | 2.3%

An extra real of price reaches profit almost whole. An extra real of sales brings goods, commission and freight with it.

FICHA
: Authors = Michael Marn and Robert Rosiello, Harvard Business Review, September and October 1992
: Data = Average economics of 2,463 companies
: Result = A 1% higher price, with no loss of volume, raises operating profit by 11.1%
: Limits = An average of large companies in the early 1990s; it assumes customers do not buy less at the new price

## Redo the math with your numbers
Suppose a company sells R$ 100,000 a month, with R$ 60,000 in variable costs and R$ 32,000 in fixed costs. It keeps R$ 8,000.

| 1% change | Effect per month | New profit | Change |
| Price 1% higher | + R$ 1,000 | R$ 9,000 | 12.5% |
| Variable cost 1% lower | + R$ 600 | R$ 8,600 | 7.5% |
| Volume 1% higher | + R$ 400 | R$ 8,400 | 5.0% |
| Fixed cost 1% lower | + R$ 320 | R$ 8,320 | 4.0% |

The example leaves out sales tax, which takes back part of the gain from price. The thinner the margin, the wider the gap between the rows. A distributor earning 3% feels each point of discount far more than a firm earning 30%.

CTAM|Hello! I read the article on price and profit and would like to review our margins in Brazil.|Do you know the margin on each product or contract in Brazil? We work it out with you and your accountant.

## The 5% discount nobody wrote down
In the same company, a salesperson gives 5% to close the deal. The price falls to R$ 95,000, costs stay where they were and profit drops from R$ 8,000 to R$ 3,000. That is 62.5% less.

GRAF|How much more you must sell to offset a discount|Extra volume needed with a 40% contribution margin|Calculation by Soléo Business Consulting
: 3% discount = 8.1 | 8.1%
: 5% discount = 14.3 | 14.3% | *
: 10% discount = 33.3 | 33.3%
: 15% discount = 60 | 60.0%

The 1992 article also warns about reductions that never appear on the invoice, such as longer terms, free freight, bonuses and card fees. Add them up by customer. The largest buyer is often the one that leaves the least.

## Payment terms are a discount too
A customer asks for 60 days on a R$ 100,000 purchase, and your company borrows at 2% a month. Waiting costs about R$ 4,000. Giving 60 days for free equals a 4% discount that nobody called a discount.

| Terms offered | Approximate cost on R$ 100,000 |
| Paid now with 3% off | R$ 3,000 |
| 30 days, no surcharge | R$ 2,000 |
| 60 days, no surcharge | R$ 4,040 |
| 90 days, no surcharge | R$ 6,120 |

Interest rates in Brazil are high, so this table deserves a review whenever your bank changes its rate.

## Raising prices without losing the customer
The study assumes constant volume. Real life does not. The useful question is how many customers you can afford to lose. With the margin in the example, a 5% increase pays off even if sales fall by up to 11.1%.

1. **Start where nobody compares** Custom service, urgent work, low-value items. Leave the product customers quote in three places for last.
2. **Trade discounts for something** Payment up front, minimum volume or a longer contract.
3. **Give sales a limit** Up to 3% alone. Above that, with approval and a recorded reason.
4. **Review long contracts** Without an adjustment clause, inflation cuts your price every month.

## Why 2027 is the year to do this in Brazil
The new federal tax, CBS, replaces PIS and Cofins on March 1, 2027, and will be charged on top of the price. A company that simply repeats the old price list may give a discount without noticing, or raise the price without meaning to. You can test the effect in our [CBS and IBS simulator](/en/cbs-ibs-simulator/).

Take your 20 largest sales in November and calculate the margin on each one after discount, freight and terms. We bet at least one will surprise you.
""",
 pitch="We measure margin by product, customer and contract, show where discounts consume the profit and deliver a written pricing policy that already accounts for CBS and IBS.",
 msg="Hello! I read the article on price and volume and would like to review our prices in Brazil.",
 chamada="How much is 1% of price worth in your Brazilian operation? Bring last month's revenue and costs to the first conversation, which has no cost.",
 faq=[("Is it better to raise prices or sell more?", "In the short run, price usually adds more per percentage point because it brings no variable cost. The limit is customer loss, so work out first how many you can lose without reducing profit."),
      ("How do I calculate the extra volume a discount requires?", "Divide the discount by the contribution margin that remains. With a 40% margin and a 5% discount, divide 5 by 35. The answer is 14.3% more volume."),
      ("Is a 1992 study still useful?", "The logic is. The exact 11.1% belongs to that sample, so redo the math with your own margin.")]),

dict(pt="tempo-para-cobrar-contrato-na-justica-por-estado", slug="time-to-enforce-contract-brazil-by-state", area="Contracts", crumb="Enforcing a contract",
 title="How long it takes to enforce a contract in Brazil, by state",
 h1="Enforcing a contract takes 538 days in Sergipe and 1,516 in Espírito Santo",
 desc="The World Bank measured the time and cost of enforcing a contract in every Brazilian state. See what to write before signing so you depend less on the courts.",
 curta="for an ordinary commercial claim, the World Bank estimated from 538 days in Sergipe to 1,516 in Espírito Santo. The national average was about 32 months. You can avoid much of that time before signing, with proof of delivery, a document that allows direct enforcement and a settlement step with a deadline.",
 corpo="""
A company sells custom goods, the buyer says they arrived defective and refuses to pay. The seller sues, an expert examines the goods, the court rules and the search for the money begins. How long until the last step?

The World Bank asked that question about the same standard case in Brazil's 26 states and the Federal District. The answer depends on the address.

GRAF|The same contract, almost three years apart|Days from the start of the claim to payment, standard case|World Bank, Doing Business Subnational Brazil 2021
: Sergipe, the fastest = 538 | 538 days | *
: Brazil, approximate average = 960 | 32 months
: Espírito Santo, the slowest = 1516 | 1,516 days | *

FICHA
: Author = World Bank, Doing Business Subnational Brazil 2021
: Measured = Time, cost and quality of proceedings to collect on a disputed sale, with expert evidence
: Where = Capitals of the 26 states and the Federal District
: Limits = A standard case estimated with local specialists, with 2021 data

## The latest national figures
The 2021 picture helps compare states. For the current situation, the data comes from Brazil's National Council of Justice. According to its Justice in Numbers 2026 report, the country has 75.5 million pending cases and received 40.9 million new ones. In the trial courts, the first phase, in which the judge decides who is right, takes 1 year and 3 months on average to reach a judgment. In enforcement, the phase of collecting, the average time to judgment rises to 4 years and 11 months.

The report also measures how long the cases still open have been in court: 2 years and 5 months in the first phase and 4 years and 9 months in enforcement. That is the age of pending cases and does not show how long they still have to run. The averages cover every branch of the courts, and the enforcement figure includes tax collection. They are a national reference and do not predict how long one case will take.

Getting paid takes almost four times as long as getting a judgment. So the more useful question before signing is what this customer owns that you could reach.

## The cost of waiting
Court expenses ranged from 3.7% of the claim in Rio Grande do Norte to 13.4% in Piauí, before lawyers' fees.

Then there is the idle money. A R$ 100,000 invoice that takes 32 months costs R$ 32,000 to a company that pays 1% a month at the bank, in simple interest. With a 10% margin, it must sell R$ 320,000 more just to cover the wait.

CTAM|Hello! I read the article on contract enforcement and would like to review our contracts in Brazil.|Does your contract let you enforce directly, without first arguing that the debt exists? Send us a template and we will check.

## What to write before you sign
You do not control the court's schedule. You do control the starting point. A contract that qualifies as an enforceable instrument skips the first phase, which takes 1 year and 3 months on average to reach a judgment, and starts at enforcement.

| Problem in court | What solves it in the contract |
| Arguing whether the debt exists | Signature of the debtor and two witnesses, or an electronic signature whose integrity a provider verifies |
| Arguing whether the goods arrived | Signed receipt or electronic acceptance, with name, date and a short deadline for complaints |
| Arguing whether they were defective | Technical specification attached and an expert chosen by both sides |
| Finding no assets | Personal guarantee, fiduciary lien, insurance or retention |
| Case far from your office | Forum clause tied to a party's domicile or to the place of performance |

The rule on forum clauses changed in 2024. Since Law 14,879, choosing a court with no link to the parties or the obligation can be treated as an abusive practice, and the judge may send the case elsewhere. Copying the fastest state from the chart will not work.

If you are signing from abroad, also decide the language of the contract, the governing law and how the other side will be served. A foreign court decision needs recognition by Brazil's Superior Court of Justice before it can be enforced.

## The step almost nobody writes
A stepped settlement clause takes one paragraph. First, a meeting between decision-makers within ten days. Then mediation within thirty. Only then court or arbitration. A company that owed because it was disorganized usually pays at the first step. One that does not intend to pay is identified in 40 days.

Arbitration is faster but expensive. For small contracts we prefer good security and direct enforcement.

## How much to require from each customer
| Open balance per customer | Suggested minimum |
| Up to R$ 5,000 | Written order, invoice and proof of delivery |
| R$ 5,000 to R$ 50,000 | Signed contract and credit check before delivery |
| R$ 50,000 to R$ 200,000 | The above, personal guarantee and staged delivery |
| Above R$ 200,000 | Security over an asset or receivables, credit insurance or partial prepayment |

These amounts are a starting point. Lower them if your cash is thin. The test is how well your cash flow survives a 32-month wait.

## Review these contracts first
1. **Your five largest customers** That is where a delay threatens cash.
2. **The unsigned ones** An order by WhatsApp proves the relationship and still leaves the amount open to argument.
3. **Those running past March 2027** The CBS tax takes effect, and a contract with no pass-through rule becomes another dispute.

If a Brazilian counterpart is already suing you, see [litigation defense](/en/consumer-litigation-defense-brazil/). For contracts and local representation, start with [support for foreign companies](/en/foreign-companies-brazil/).
""",
 pitch="We review your standard contract, proof of delivery and security, and return a template ready to use in Brazil, with instructions in English for your sales team.",
 msg="Hello! I read the article on contract enforcement in Brazil and would like to review our contracts.",
 chamada="Would you rather settle in the contract what would take years in court? Contact us. The first conversation has no cost.",
 faq=[("Can we choose any Brazilian city as the forum?", "No. Since Law 14,879/2024, the chosen forum must relate to the domicile or residence of one of the parties, or to the place of the obligation."),
      ("Does an electronically signed contract need witnesses?", "To be an enforceable instrument, Brazil's Civil Procedure Code waives witnesses when the provider verifies the integrity of the signature."),
      ("Are the 2021 times still the same?", "Not necessarily. They are useful for comparing states on the same case. For the current national picture, use the annual Justice in Numbers report.")]),

dict(pt="produtividade-agropecuaria-brasil-por-bioma", slug="brazil-farm-productivity-by-biome", area="Agribusiness", crumb="Farm productivity",
 title="Farm productivity in Brazil: what explains the gains",
 h1="Why Brazil's Cerrado doubled its farm productivity and the Caatinga stood still",
 desc="Four farm censuses over 32 years show where productivity grew in Brazil, how much came from public research and what this means for land contracts.",
 curta="from 1985 to 2017, farm productivity in Brazil grew 1.56% a year. In the Cerrado it grew 2.43%, and in the Caatinga 0.07%. Public research explains about 42% of the national gain. On a single farm, the difference shows up in adopted techniques, contracts that allow investment and known costs per plot.",
 corpo="""
Producing more with more land, fertilizer and machinery is scale. Producing more with the same resources is productivity. Economists measure it with total factor productivity, which compares everything that leaves the farm with everything that goes in.

FOTO|cerrado

A study published by the Inter-American Development Bank did this for all of Brazil using four farm censuses, from 1985 to 2017.

GRAF|Each biome grew at its own pace|Annual growth in total factor productivity, 1985 to 2017|Inter-American Development Bank
: Cerrado = 2.43 | 2.43% | *
: Brazil = 1.56 | 1.56%
: Atlantic Forest = 1.25 | 1.25%
: Amazon = 1.02 | 1.02%
: Caatinga = 0.07 | 0.07%

One percentage point a year sounds small. Over 32 years, the Cerrado came to produce about 2.2 times as much with the same set of resources. In the Caatinga, the accumulated gain was close to 2%.

FICHA
: Author = Study published by the Inter-American Development Bank
: Data = Farm censuses of 1985, 1995/96, 2006 and 2017, covering about 3,800 territorial units
: Result = 1.56% a year, close to 60% of all output growth
: Limits = Averages by territory; it does not measure a single farm or crop

## Where the gain came from
Public farm research, led by Embrapa, accounted for 0.67 percentage points a year, about 42% of the total. Schooling in rural areas added 0.27. Climate took away 0.56.

GRAF|Research added, climate subtracted|Effect on productivity, in percentage points a year|Inter-American Development Bank
: Public research (added) = 0.67 | + 0.67 | *
: Schooling (added) = 0.27 | + 0.27
: Climate (subtracted) = 0.56 | − 0.56

Without the worsening of rainfall and temperature, growth would have been more than a third higher. Farmers are already paying that cost, insured or not.

## The gap between the average farm and the best
Earlier work by the US Department of Agriculture measured the distance between Brazilian producers. From 1985 to 2006, the most efficient farms gained 4.4% a year. The average farm gained 2.5%. In 21 years, the first group multiplied its result by 2.5 and the second by 1.7. Both had access to the same public research. What differed was adoption.

CTAM|Hello! I read the article on farm productivity in Brazil and would like to discuss a land contract.|Are you investing in leased land in Brazil? We check whether the contract protects what you put into the soil.

## A contract can block productivity
Soil correction, irrigation and no-till farming take years to pay back. A tenant with a one-season lease will not correct the soil, because the next tenant keeps the gain. Three points in a Brazilian rural lease change the decision to invest:

- **Term.** The Land Statute and its regulation set minimum terms by activity. A term that matches the payback is worth more than a small rent discount.
- **Improvements.** Write down which ones the owner authorizes, who pays and how compensation is calculated at the end.
- **Preference.** The tenant has priority in renewal and purchase, within legal deadlines. Missing the date means losing the right.

### The cost of correcting soil
A tenant spends R$ 3,000 per hectare on soil correction expected to last five seasons. On 200 hectares that is R$ 600,000, or R$ 120,000 a season. If the lease ends after the second, the tenant used R$ 240,000 of the investment and left R$ 360,000 in someone else's land.

A five-season term solves it. So does lower rent in the first years, or compensation for the unused part on a scale that falls each season. Finding out when it is time to hand back the land solves nothing.

## If the investor is foreign
Brazil restricts the purchase and lease of rural land by foreigners and by Brazilian companies under foreign control, with limits on area and registration requirements. Check the structure before you sign or pay a deposit. A contract that ignores these rules can be void.

## What to measure next season
Conab, the national supply agency, puts the 2025/26 grain harvest at a record 361.7 million tonnes. A national record pays nobody's bills. The number that matters is your cost per bag and per plot.

1. **Separate costs by area** One bad plot hidden in the average consumes the profit of the others.
2. **Compare with yourself** Three seasons, same crop, same plot.
3. **Set aside a test area** A small one, with the result recorded, before changing the whole farm.
4. **Budget for climate** Insurance or a separate reserve, chosen before planting.
5. **Review the structure** Individual, company or partnership changes the tax and, from March 2027, the CBS credit on inputs.

See how we support [foreign companies with interests in Brazil](/en/foreign-companies-brazil/), from structure to contracts.
""",
 pitch="We review land leases and partnerships, the farm's structure and its taxes, together with your accountant and your agronomist in Brazil.",
 msg="Hello! I read the article on farm productivity in Brazil and would like to discuss a rural investment.",
 chamada="Do you want to invest in Brazilian farmland with the contract and the tax settled first? The first conversation is online and has no cost.",
 faq=[("What is total factor productivity?", "It compares everything a farm produces with everything it uses, such as land, labor, machinery and inputs. When it rises, the farm produces more with the same resources."),
      ("How much did public research contribute in Brazil?", "In the study, 0.67 percentage points a year between 1985 and 2017, about 42% of productivity growth."),
      ("Can foreigners lease farmland in Brazil?", "Yes, within limits. The law restricts area and requires registration, and it also reaches Brazilian companies under foreign control. Review the case before signing.")]),

dict(pt="pratica-de-gestao-produtividade-estudo-fabricas", slug="management-practices-productivity-experiment", area="Management", crumb="Management and productivity",
 title="Does management matter? The test in 28 factories",
 h1="Does better management raise results? The test that compared 28 factories in India",
 desc="Researchers drew lots to decide which factories got management consulting. Productivity rose 17% in the first year. See what changed and what applies to you.",
 curta="yes, and a randomized test shows it. Among 28 Indian factories, those that received consulting were 17% more productive in the first year, with 43% fewer defects. What changed were simple routines, such as recording, meeting and deciding with the number in hand.",
 corpo="""
It is hard to prove that management pays. A well-run company usually also has more money, a more experienced owner and a better product. Comparing it with another does not tell you what caused what.

A group of economists including Nicholas Bloom, of Stanford, solved this with a method common in medicine. They chose family-owned textile plants near Mumbai and drew lots to decide which would receive five months of consulting. The others served as a comparison.

GRAF|What changed in the factories that got consulting|Difference from the comparison plants|Bloom, Eifert, Mahajan, McKenzie and Roberts
: Quality defects = 43 | 43% fewer | *
: Inventory = 21.7 | 21.7% less
: Productivity in year 1 = 17 | 17% more | *

FICHA
: Authors = Nicholas Bloom, Benn Eifert, Aprajit Mahajan, David McKenzie and John Roberts
: Method = Plants drawn at random to receive consulting, with a comparison group
: Where = 28 plants of 17 family-owned textile firms in India
: Limits = Small sample in one industry and one country; an early version of the study indicated an 11% gain

## No expensive technology
The consultants brought no new machines. They tracked 38 routine practices, such as logging each stoppage, measuring defects per shift, labeling inventory and holding a short daily meeting about the previous day's numbers. At first, the plants used 25.6% of them. At the end, 63.4%.

GRAF|Management practices in use|Share of the 38 practices adopted in plants that got consulting|Bloom and co-authors
: Before = 25.6 | 25.6%
: After = 63.4 | 63.4% | *

Why had nobody done this before? The owners told the researchers that they did not know the practice or did not believe it was worth it. Many thought the plant was already good.

## Owners grade themselves badly
Another line of research, linked to the London School of Economics, asked managers to score their own management. The scores had no relation to the company's productivity. Those doing badly rated themselves as well as those doing well. An owner's opinion of the company weighs less than three numbers measured every week.

CTAM|Hello! I read the article on management and productivity and would like to organize our operation in Brazil.|Would you like an outside view of your Brazilian operation? The first diagnosis shows where it loses time and money.

## Bringing it to a small team
A company with 15 people does not need 38 practices. Start with these:

| Routine | How to begin | What it shows |
| Failure log | A spreadsheet with date, product, cause and cost | The error that repeats |
| Ten-minute daily meeting | Sales, late deliveries and cash | The problem on the day it happens |
| Written roles | One page per position, with what it decides alone | What only moves with the owner |
| Counted inventory or schedule | Weekly sample check | Idle money and empty hours |
| Goals with a deadline | One per area, reviewed monthly | Who needs help |

A workshop with R$ 80,000 in monthly costs and 6% rework spends R$ 4,800 a month redoing jobs. Cutting defects by 43%, as in the study, would save R$ 2,064 a month, close to R$ 25,000 a year. Your reduction may be half that. It still pays for the note-taking.

## The cost of a company that waits for its owner
The Indian owners made nearly every decision themselves. A foreign parent company can create the same bottleneck when the Brazilian team needs approval from another time zone for everything.

Try this for a week. Write down each interruption and how long it took. Twelve a day at 8 minutes is 96 minutes daily and more than 35 hours a month. At R$ 150 an hour, R$ 5,250 a month goes into decisions that half a page of rules would solve. Set limits for discounts, purchases and repairs that the local team can decide alone, and review them after 60 days.

## What the study does not prove
These are 17 firms in one industry and one country. The gain in Brazil may be smaller or larger. When the authors returned in 2017, about half the adopted practices had been dropped, mostly because managers left or owners lacked time. That is why we prefer to start with few and keep them.

## A 90-day plan
1. **Month one, measure** Pick three numbers and record them every day. Fix nothing yet.
2. **Month two, one cause** Take the costliest failure and change the process that produces it. Write the new way on one page.
3. **Month three, delegate** Give the routine to someone other than the owner, with a review date.

When the failure comes from a badly defined role or a vague supplier contract, the fix is legal and administrative at once. See how we support [companies operating in Brazil](/en/foreign-companies-brazil/).
""",
 pitch="We map the company's routines, choose the few that change the result and put process, roles and contracts in writing, with follow-up.",
 msg="Hello! I read the article on management practices and would like to organize our operation in Brazil.",
 chamada="Does your Brazilian operation depend on one person for everything? Tell us about its week. The first conversation has no cost.",
 faq=[("Does management consulting work for small companies?", "The best-known test was done with mid-sized family firms. For smaller ones, the principle holds. Use few routines, measured weekly, with one person responsible."),
      ("Where should we start?", "Log failures for a month. The log shows which process costs most and keeps you from changing what already works."),
      ("How long until results appear?", "In the study, plants received five months of consulting, and the productivity gain was measured in the first year.")]),

dict(pt="sucessao-familiar-desempenho-da-empresa-estudo", slug="family-succession-company-performance", area="Succession", crumb="Family succession",
 title="Family succession: what 5,334 companies show",
 h1="A son, a daughter or an executive? What 5,334 successions show about results",
 desc="In Denmark, replacing the outgoing chief with a relative cut the company's return by at least 4 points. See the study and how to prepare a succession in Brazil.",
 curta="in the Danish study, handing control to a relative reduced return on assets by at least 4 percentage points. The result does not condemn the heir. It condemns choosing by surname alone. Separate who will own from who will manage, and decide with written criteria.",
 corpo="""
The family company is doing well and the children work there. Should one of them take over? The answer usually comes from the heart, from birth order or from an illness nobody expected.

Four economists wanted to know what happens to results after the change. The usual problem got in the way. Families may hand the company to a child when it is doing well and call an outsider when it is not, or the reverse. Comparing the two groups would mislead.

## The way out was the first child
They used a fact no family controls, the sex of the departing chief's first child. When it was a boy, control stayed in the family 39% of the time. When it was a girl, 29.4%. That says a lot about the customs of the period. For statistics it works like a draw, because a baby's sex does not depend on the company's health.

GRAF|Family succession depended on the first child|Share of family successions in Denmark, 1994 to 2002|Bennedsen, Nielsen, Pérez-González and Wolfenzon
: First child a boy = 39 | 39.0% | *
: First child a girl = 29.4 | 29.4%
: All companies = 33.3 | 33.3%

With this method, passing control to a relative cut operating return on assets by at least four percentage points. A simple comparison showed only 1.4 points and hid much of the cost.

FICHA
: Authors = Morten Bennedsen, Kasper Nielsen, Francisco Pérez-González and Daniel Wolfenzon
: Data = 5,334 changes of chief executive in Danish companies, 1994 to 2002
: Result = A fall of at least 4 points in return on assets after a family succession
: Limits = Denmark, more than 20 years ago; it shows an average, and some family successors do very well

## Where the loss was larger
The gap grew in fast-changing industries, with skilled labor, and in larger companies. The more a business depends on technical decisions, the more it costs to choose among three or four people.

A company with R$ 5 million in assets and a 12% return makes R$ 600,000 a year. With four points less, R$ 400,000. The R$ 200,000 difference would pay for a good hired director.

CTAM|Hello! I read the article on family succession and would like to discuss a family company in Brazil.|Is the succession plan still only in the founder's head? We help turn it into written rules, with the family at the same table.

## Owner and manager are different jobs
An heir has a right to the inheritance. The manager's post is not part of it. Many conflicts start when a family treats the two as one package.

| Decision | Question | Where it is recorded in Brazil |
| Ownership | Who receives shares, when and with what protection? | Holding company, gift with reserved usufruct, will |
| Command | Who manages, with what goals and for how long? | Articles of association, management contract |
| Family rules | Which relatives may work there, and on what pay? | Family protocol |
| Exit | How does an heir sell their part? | Shareholders' agreement, with a price formula |

A family holding company settles the first row. The other three need rules of their own. If some heirs live abroad, add tax residence and powers of attorney to the list.

## Three ways to organize command
| Model | When it tends to fit | Take care with |
| Heir as manager | Someone is prepared, wants the post and has been tested | The same goals and reviews an executive would have |
| Hired executive | Nobody in the family fits, or siblings disagree | Limits of authority in the contract and family on the board |
| Mixed transition | The heir is promising but not ready | A set term and exit terms for the executive |

The third works only if the founder stops deciding from outside. Once employees learn that a call to the former boss is enough, the new command is over.

## Only 30% have written rules
PwC heard 1,325 family companies in 62 territories between April and June 2025. Only 30% said they had a family protocol. The others rely on the goodwill of people who will be grieving or in dispute when the time comes.

## A two-year plan
1. **First three months, describe the post** What the founder does, decides and signs.
2. **By month six, set the criteria** Training, outside experience, minimum results. The same for relatives and outsiders.
3. **In year one, test** The candidate runs a unit with a target. Someone outside the family evaluates.
4. **In year two, transfer in stages** Operations first, then the bank, and the casting vote last.
5. **Write the emergency plan** Who signs tomorrow if the founder cannot? This answer cannot wait two years.

If you are buying into or partnering with a Brazilian family company, ask for these documents before you sign. See how we support [foreign companies in Brazil](/en/foreign-companies-brazil/).
""",
 pitch="We organize both halves of a succession. Ownership, with a holding company, gifts and shareholders' agreement, and command, with written criteria, goals and stages.",
 msg="Hello! I read the article on family succession and would like to discuss a family company in Brazil.",
 chamada="Would you rather plan a succession calmly than have someone decide it in a hurry? The first conversation has no cost.",
 faq=[("Does the study prove children should not take over?", "No. It shows an average fall when the choice is restricted to the family. A prepared heir, assessed by the same criteria as an executive, may be the best option."),
      ("What is a family protocol?", "A document in which the family defines who may work in the company, how leaders are chosen, how profit is distributed and how conflicts are settled."),
      ("Does a holding company settle the succession?", "It settles the transfer of shares and part of the tax and probate. Choosing who manages needs separate rules.")]),

dict(pt="custo-de-vazamento-de-dados-brasil-2026", slug="cost-of-data-breach-brazil-2026", area="Data protection", crumb="Cost of a data breach",
 title="What a data breach costs in Brazil in 2026",
 h1="A data breach costs R$ 7.44 million in Brazil. What about your company?",
 desc="IBM puts the average cost of a data breach in Brazil at R$ 7.44 million. See what goes into the bill, the three-day notice rule and how to estimate yours.",
 curta="the 2026 average in Brazil was R$ 7.44 million per incident, 3.5% above 2025. The figure comes from 42 organizations and does not apply directly to a small company. What does apply is the list of costs. You stop selling, find out what leaked, notify people and answer complaints.",
 corpo="""
R$ 7.44 million is the average cost of a data breach in Brazil in 2026, according to IBM's annual study. It rose 3.5% from R$ 7.19 million the year before.

If your company bills R$ 200,000 a month, that number seems to come from another planet. Partly it does. It also hides information that is useful at any size.

GRAF|Health care pays the highest bill|Average cost per breach in Brazil, in millions of reais, 2026|IBM, Cost of a Data Breach, Brazil data
: Health care = 12.55 | R$ 12.55 m | *
: Technology = 8.96 | R$ 8.96 m
: Services = 8.63 | R$ 8.63 m
: Brazil average = 7.44 | R$ 7.44 m

FICHA
: Author = IBM, annual report on the cost of data breaches
: Data = 602 organizations worldwide, 42 of them in Brazil
: Period = Incidents from March 2025 to February 2026
: Limits = Small Brazilian sample of organizations with large incidents; it does not represent small companies

## What raises the cost and what lowers it
The first finding concerns systems nobody approved. When a team uses programs and accounts outside the company's control, the average cost rises by R$ 720,300. Think of a customer list in a personal inbox or a file pasted into an AI website.

The second works in your favor. Organizations that used automation and artificial intelligence in security paid about 30% less. They found out sooner.

## The small company's bill
A small company rarely gets a million-real fine. It loses days. Take a clinic with R$ 200,000 in monthly revenue, 22 working days and a system blocked for four:

| Cost | How to estimate | In the example |
| Days closed | 4 days of revenue | R$ 36,364 |
| Technician to recover systems | 40 hours at R$ 250 | R$ 10,000 |
| Notices and patient support | 60 staff hours at R$ 40 | R$ 2,400 |
| Legal guidance and filings | Hired in a hurry | R$ 8,000 |
| Customers who do not return | 2% of a year's revenue | R$ 48,000 |
| Total | | R$ 104,764 |

These amounts are our assumptions, for you to replace with your own. Nearly half the loss comes after the repair, when customers go elsewhere.

CTAM|Hello! I read the article on the cost of a data breach and would like to review our data protection in Brazil.|Do you know who in your company can open the full customer list in Brazil? It is the first question in our review.

## You have three business days
When an incident may cause relevant risk or harm to people, the company must notify Brazil's data protection authority (ANPD) and the people affected within three business days. The deadline is in ANPD Resolution 15/2024 and doubles for small-scale processing agents.

Three days go fast when nobody knows where the data is, and faster when headquarters is in another time zone. Decide in advance who may notify the authority without waiting for approval.

## Does Brazilian law reach a company abroad?
It can. The data protection law, LGPD, applies to processing carried out in Brazil, to the offer of goods or services to people located in Brazil and to data collected there. A company with no office in the country may still be covered.

## Five measures that fit in a month
1. **List where the data is** Systems, spreadsheets, WhatsApp, paper, accountant, marketing agency.
2. **Remove access** People who left and people who changed roles. It is the cheapest measure here.
3. **Turn on two-step verification** Start with email and the bank.
4. **Test the backup** Restore one file and note how long it took.
5. **Write the AI rule** Which tools the team may use and which data never goes into them.

Then consider cyber insurance. Check the waiting period for business interruption, the deductible, the security conditions and whether it covers payments made to a false supplier.

## The contract with whoever stores your data
The management system, the agency and the collection firm keep your customer list. Brazilian law can hold liable both the company that decides about the data and the one that only processes it. Ask for:

- notice of an incident within 24 hours, so you have time left;
- a list of who else receives the data;
- return or deletion at the end;
- a split of liability and, if possible, insurance.

In our assessment, that contract protects a company more than a twenty-page privacy policy nobody read. If a consumer claim has already arrived, see [litigation defense in Brazil](/en/consumer-litigation-defense-brazil/).
""",
 pitch="We map the data your company keeps in Brazil, review supplier contracts and leave a response plan with names, phone numbers and deadlines.",
 msg="Hello! I read the article on the cost of a data breach and would like to organize our data protection in Brazil.",
 chamada="How much would four days offline cost your operation in Brazil? We estimate it in the first conversation, at no cost.",
 faq=[("How much does a data breach cost in Brazil?", "The average was R$ 7.44 million in 2026, according to IBM, with 42 Brazilian organizations in the sample. In small companies, lost days and lost customers weigh most."),
      ("Must every company notify the ANPD?", "When the incident may bring relevant risk or harm to people, yes. The deadline is three business days, doubled for small-scale agents. Keep an internal record in every case."),
      ("Are we liable if our supplier had the leak?", "You may be. The law reaches whoever decides how data is used and whoever processes it for them. The contract defines how the companies share the loss.")]),

dict(pt="vender-para-o-governo-faz-empresa-crescer-estudo", slug="selling-to-government-brazil-firm-growth", area="Public contracts", crumb="Selling to government",
 title="Does selling to the government make a company grow?",
 h1="Does selling to the government make a company grow? What 42,000 firms in Brazil show",
 desc="A study of electronic auctions in Brazil shows that winning firms grow more and win again. See the numbers, the cash needed and how to prepare a first bid.",
 curta="yes, according to a large study of Brazilian electronic auctions. Winning raises a firm's employment growth by 2.2 percentage points in the quarter, and the effect lasts more than two years. Winners also bid more often afterward. The risk is cash, because the government pays later.",
 corpo="""
Many companies think public tenders are for giants or for people with connections. Three economists tested what happens to the winners, using records of federal electronic auctions in Brazil from 2004 to 2010.

Some auctions end with a difference of cents. The firm in first place and the one in second were, in practice, equals. What happens to each one afterward shows the effect of the contract.

GRAF|Winning almost doubles the pace of hiring|Employment growth in the quarter|Ferraz, Finan and Szerman, NBER
: Average pace of firms = 2.4 | 2.4%
: With an auction won = 4.6 | 4.6% | *

The gain does not vanish when the contract ends. The authors still found an effect nine quarters later.

FICHA
: Authors = Claudio Ferraz, Frederico Finan and Dimitri Szerman, National Bureau of Economic Research
: Data = About 42,400 firms in federal electronic auctions, 2004 to 2010
: Method = Winners compared with runners-up in close auctions
: Limits = It measures employment, not profit; procurement rules have changed since then, with Law 14,133/2021

## Winners come back
In the following three months, the winner takes part in about 40% more auctions than the runner-up. A year later the gap is still 20%. The first win teaches the company to read a tender and puts its certificates in order.

Of the new hires, 93% had been unemployed, informal or out of the labor force. Nearly all of the growth brought in people from outside formal employment.

## The market today
Micro and small companies sold about R$ 60 billion to the public sector in 2024. In 2025, according to Sebrae, the small business agency, it was about R$ 106 billion, 77% more.

GRAF|Public purchases from micro and small companies in Brazil|Contracted in the year, in billions of reais|Agência Sebrae
: 2024 = 60 | R$ 60 bn
: 2025 = 106 | R$ 106 bn | *

CTAM|Hello! I read the article on selling to the government and would like to know if our company can bid in Brazil.|Would you like to know which public purchases in Brazil match what you sell? Send us your product and we will look.

## The number missing from the study
The paper measures employment. An owner wants to know if money is left over. Take a contract of R$ 50,000 a month with a 12% margin, paid 45 days after the invoice.

| Item | Amount |
| Expected monthly profit | R$ 6,000 |
| Idle capital, a month and a half of costs | R$ 66,000 |
| Cost of that money at 2% a month | R$ 1,320 |
| Profit left per month | R$ 4,680 |

The contract is still good. But a company without R$ 66,000 available delivers the first month and stalls in the second. If we had to check a single row before the bid, it would be this one.

## Can a foreign company bid?
Brazilian law allows international tenders and, in general, the participation of foreign companies. Each tender sets the documents, the currency and whether a representative in Brazil is required. Many foreign suppliers choose to open a company, appoint a local distributor or join a consortium. Read the qualification section first, because it decides which of these is possible. See [legal representative in Brazil](/en/brazil-legal-representative/).

## How to prepare the first bid
1. **Choose a small purchase** It asks for fewer documents and teaches the process.
2. **Read the end of the tender first** Delivery deadline, penalties and payment terms are in the annexes.
3. **Set a minimum price and stop there** In the heat of an auction, a few cents become twelve months of losses.
4. **Keep certificates valid** Small companies get extra time to fix tax and labor certificates, but must present them even if expired.
5. **Keep proof of everything** Delivery, service orders, messages from the inspector. Adjustments and claims for late payment depend on it.

## The contract that loses value in year two
Brazilian law offers two remedies for rising costs, and companies often confuse them.

| | Annual adjustment | Rebalancing |
| Purpose | Restore inflation | Correct an unforeseen event |
| When | Every 12 months, by the contract index | Whenever the event happens |
| What to file | A request with the index | Cost sheet before and after, invoices and proof of the event |

In the example, with R$ 44,000 in monthly costs, an 8% rise takes R$ 3,520 out of R$ 6,000 in profit. File on time. Extending the contract without reserving the adjustment may lead the agency to argue that you waived it.

## When to walk away
Pass if the tender asks for a certificate only one company holds, if the estimated price does not cover your cost or if the agency has a record of paying late. You can also challenge the terms, up to three business days before the opening of bids.

The CBS tax arrives in March 2027 and may justify a price review, as long as the company asks and shows the math.
""",
 pitch="We read the tender, calculate the minimum price and the capital required, prepare the documents and follow appeals, performance and adjustments.",
 msg="Hello! I read the article on selling to the government in Brazil and would like to prepare our company for tenders.",
 chamada="Have you found a tender in Brazil and are not sure about it? Send us the link. The first conversation has no cost.",
 faq=[("Does winning a tender make a company grow?", "In the study of federal auctions from 2004 to 2010, winners' employment grew 2.2 percentage points more in the quarter, with an effect for at least nine quarters."),
      ("Can foreign companies take part in Brazilian tenders?", "In general, yes. The tender defines the documents and whether a local representative is needed. Check the qualification section before calculating the price."),
      ("What is the main risk?", "Cash. The company pays suppliers and staff before it gets paid. Work out the capital for at least 45 days of operation.")]),

dict(pt="primeira-marca-registrada-bass-valor-da-marca", slug="first-registered-trademark-bass-brand-value", area="Trademarks", crumb="Trademark value",
 title="UK trade mark No. 1 and the value of registration",
 h1="The trademark registered in 1876 that is still valid, and what it teaches",
 desc="The red triangle of Bass brewery became UK trade mark No. 1 in 1876. European data shows what registration is associated with today, and how Brazil works.",
 curta="UK trade mark No. 1, owned by the Bass brewery, was registered in 1876 and is still in force. In Europe, small and mid-sized companies with a registered trademark have 47% higher revenue per employee. That does not prove registration causes the revenue. It does show that companies that grow tend to register.",
 corpo="""
The United Kingdom's trademark register opened on January 1, 1876. Tradition says that a Bass employee spent New Year's Eve at the office door to be first in line. The documented part is the outcome. The red triangle of Bass is trade mark number 1, and it is still valid 150 years later.

FOTO|bass

In 1882, Édouard Manet painted A Bar at the Folies-Bergère. On the counter, beside the champagne, stand bottles with a red triangle on the label. Anyone who knew the beer recognized it from a distance, without reading the name.

## What a registered trademark is worth
The European Patent Office and the European Union Intellectual Property Office compared 119,000 companies. Their 2025 study matches each one's registrations with its revenue per employee.

GRAF|Companies with a registered trademark earn more per person|Annual revenue per employee, companies of all sizes, 2019 to 2022 average|EPO and EUIPO, 2025
: With a registered trademark = 181.56 | €181,600 | *
: With no registration at all = 147.23 | €147,200

FICHA
: Authors = European Patent Office (EPO) and EUIPO, 2025 report
: Data = 119,000 European companies
: Result = Revenue per employee 41% higher in companies with any registration; 47% in small and mid-sized ones with a trademark
: Limits = It shows an association. The authors do not claim that registration causes higher revenue. The chart shows simple averages; the percentages already control for country, sector and size

Even so, only 9.2% of small and mid-sized European companies had a registered trademark.

Our reading is modest. Registering does not raise sales. A company that invests in its name, product and customers has more to lose, and so it protects them.

CTAM|Hello! I read the article on trademarks and would like to know if our brand can be registered in Brazil.|Is your brand free in Brazil? We search before filing and tell you what the risk is.

## Your home registration does not cover Brazil
Trademark rights are territorial. A registration in the United States or in Europe does not, on its own, give you the exclusive right to the name in Brazil. The Brazilian system favors the first to file at the national office, INPI, with exceptions for well-known marks and for prior good-faith use.

Brazil joined the Madrid Protocol in 2019, so an international application can include it. You can also file directly at INPI. An applicant based abroad needs an attorney in Brazil with powers to receive notices.

## The cost of arriving late
A chain opens two stores in Brazil and discovers that someone else owns the name. Changing it means:

| Item | Estimate |
| Signs for two stores | R$ 16,000 |
| Packaging and uniforms | R$ 9,000 |
| Website, domain and visual identity | R$ 8,000 |
| Ads to tell customers | R$ 12,000 |
| Total, before lost sales | R$ 45,000 |

These amounts are our assumption, to give a sense of scale. The dispute over the name may cost more than the change.

## A registered mark can earn money
Once registered, a trademark can be sold, licensed and given as security. If you license it to four stores that bill R$ 60,000 a month each, a 5% royalty brings in R$ 12,000 a month, or R$ 144,000 a year. If the package includes method and training, it is probably a franchise, and Brazilian law requires an offering document before signing.

## What the Bass story teaches about filing
- **A name that describes the product gets little protection.** Common words of the trade are not reserved for one company.
- **A symbol helps.** When the name is common, a figure registered with it adds strength.
- **Use counts.** In Brazil, a mark unused for five years can be cancelled at the request of an interested party. Keep dated invoices, photos and ads.
- **Registration expires.** It lasts ten years and can be renewed without limit. That is how number 1 got here.

## Before you file in Brazil
1. **Search INPI** The exact name, similar pronunciation in Portuguese and the translation.
2. **Define the class** The mark protects the line of business you indicate.
3. **Choose the owner** Parent company, local subsidiary or holding company. This affects licensing, royalties and any future sale.
4. **Follow the publications** Missing a response deadline shelves the application.

For the rest of your entry into the country, see [support for foreign companies](/en/foreign-companies-brazil/).
""",
 pitch="We search the name, define class and owner, file at INPI and follow each publication until the certificate, with reports in English.",
 msg="Hello! I read the article on the first registered trademark and would like to register our brand in Brazil.",
 chamada="Is your brand still unregistered in Brazil? Send us the name and the line of business. The first conversation has no cost.",
 faq=[("What was the first registered trademark in the UK?", "The red triangle of the Bass brewery, registered on January 1, 1876. The registration is still in force."),
      ("Does a foreign trademark protect us in Brazil?", "As a rule, no. You need a Brazilian filing or an international application under the Madrid Protocol that includes Brazil."),
      ("How long does registration last in Brazil?", "Ten years from the grant, renewable for equal periods.")]),

dict(pt="controle-de-aluguel-sao-francisco-efeitos", slug="rent-control-san-francisco-lessons-brazil", area="Real estate", crumb="Rent control",
 title="Rent control: what San Francisco showed",
 h1="Rent control in San Francisco: who gained and who paid the bill",
 desc="A 1994 law protected tenants in San Francisco and cut the supply of those rentals by 15%. See the study and how rents and lease renewals work in Brazil.",
 curta="the law protected people already living in the buildings, who gained stability. Owners responded by selling or redeveloping, the supply of those rentals fell 15% and citywide rents rose 5.1%. In Brazil the initial rent is free, and both sides depend on the contract.",
 corpo="""
In 1994, San Francisco voters extended rent control to small buildings of up to four units. There was a cutoff date. The rule applied to those built by 1979. The neighbor built in 1980 was left out.

FOTO|sao-francisco

For an economist this is a gift. Nearly identical homes on the same street, under different rules. Rebecca Diamond, Tim McQuade and Franklin Qian, of Stanford, followed both groups for years.

GRAF|What changed with the law|Measured effect on the buildings covered and on the city|Diamond, McQuade and Qian
: Tenants more likely to stay = 20 | 20% | *
: Fall in supply of covered rentals = 15 | 15%
: Rise in citywide rents = 5.1 | 5.1%

FICHA
: Authors = Rebecca Diamond, Tim McQuade and Franklin Qian, Stanford University
: Method = Small buildings built by 1979 compared with those built just after
: Where = San Francisco, United States, with the 1994 change
: Limits = A city with little land and high income; the effect may be smaller elsewhere

## The law worked for those already inside
Protected tenants were about 20% more likely to stay at the same address. For a family with a child in the local school, or for an older person, that has a value statistics capture badly. The authors put the benefit at about US$ 2.9 billion.

The bill arrived elsewhere. Some owners converted buildings into condominiums, sold to people who would live there or rebuilt, because new buildings escaped the rule. With fewer rentals, rents across the city rose 5.1%. The cost to later tenants came close to the gain of the first, also about US$ 2.9 billion.

We find the study honest for that reason. It does not say protecting tenants is wrong. It says who paid, and it was those still looking for a home.

CTAM|Hello! I read the article on rent control and would like to review a lease in Brazil.|Do you own or lease property in Brazil? We review the contract before the next renewal.

## How it works in Brazil
Brazil's Tenancy Law leaves the initial rent free and allows an annual adjustment by an index. Protection comes by other routes:

| Situation | What the law provides |
| Rent far from market value | After three years, either side can ask a court to review it |
| Home leased for 30 months or more | The owner can ask for the property at the end, without giving a reason |
| Home leased for less | Repossession is limited to legal grounds until five years are complete |
| Store with written leases adding up to five years | The tenant can demand renewal after three years in the same trade |
| Registered lease with a validity clause | A buyer of the property must respect the term |

Look at the second and third rows. The 12-month residential lease many people sign out of habit ties the owner for far longer than the 30-month one.

## If you lease a store
A store pays R$ 8,000 in rent and spent R$ 180,000 on fitting out. The leases add up to more than five years, so the right to renewal exists. But the lawsuit must be filed between one year and six months before the contract ends. A company that asks for help five months before the date has already missed it, and the improvements stay with the owner. International retailers miss this window when headquarters tracks only the end date.

## If you own the property
Rent 25% below market on a R$ 6,000 lease costs R$ 2,000 a month, or R$ 24,000 in a year. A proposal backed by three comparable properties usually settles it before court.

An owner living abroad should also plan for a representative in Brazil, withholding tax on the rent and a power of attorney that covers renewals and notices.

### When someone leaves early
A tenant can return the property early by paying the agreed penalty in proportion to the time left. In a 30-month lease with a penalty of three rents, leaving at month 12 costs three times 18 divided by 30, or 1.8 rents. At R$ 3,000 a month, the penalty falls from R$ 9,000 to R$ 5,400. During the agreed term, the owner generally cannot ask for the property back, except by agreement, breach or non-payment.

## What to check before March 2027
1. **Dates** End of the lease, renewal window and adjustment anniversary.
2. **Registration** A high-value commercial lease deserves registration on the property record.
3. **Security** One type per lease. Asking for a guarantor and a deposit at once is prohibited.
4. **Tax** CBS begins on March 1, 2027, and owners with several properties may start paying it on rent. Define in the lease who absorbs what.

The effects of the reform on companies are in our [tax reform page](/en/brazil-tax-reform-consulting/).
""",
 pitch="We review leases for owners, agencies and retailers in Brazil, track renewal deadlines and calculate the effect of the tax reform on rent.",
 msg="Hello! I read the article on rent control and would like to talk about a lease in Brazil.",
 chamada="Is a lease in Brazil about to end? Send us the start date and the term. The first conversation has no cost.",
 faq=[("Does Brazil have rent control?", "Not today. The Tenancy Law leaves the initial rent free, allows an annual index adjustment and provides for court review after three years."),
      ("What is a lease renewal action?", "A lawsuit in which a commercial tenant demands renewal. It requires written leases adding up to five years and three years in the same trade, filed between one year and six months before the end."),
      ("Does rent control always raise prices?", "The study applies to San Francisco. The effect depends on how much land there is to build on and on how the rule is written.")]),

dict(pt="lei-de-falencias-justica-lenta-custo-do-credito", slug="bankruptcy-law-slow-courts-cost-of-credit-brazil", area="Credit", crumb="Courts and credit",
 title="Do slow courts make credit dearer? The case of Brazil",
 h1="One law, two districts: how slow courts reduce credit in Brazil",
 desc="A study of 13,000 manufacturers shows that Brazil's 2005 bankruptcy law raised credit and investment, but mostly where courts moved. See what to do about it.",
 curta="yes. After the 2005 bankruptcy law, manufacturers in less congested judicial districts obtained more secured loans and invested more than those in slow ones. The law was the same for all. For your company, the lesson is to work with security that does not depend on how fast the judge is.",
 corpo="""
In 2005 Brazil replaced its bankruptcy law. Judicial reorganization took the place of the old procedure, and secured creditors moved up the line. The expectation was simple. A bank that recovers more lends more.

The new law applied nationwide. The judges applying it did not all work at the same pace, because some courts had far more cases per judge. Jacopo Ponticelli and Leonardo Alencar saw a chance to measure how much the working of the courts weighs on the economy.

GRAF|How much came back to a secured creditor|Cents recovered per dollar lent, in bankruptcies in Brazil|Ponticelli and Alencar, Quarterly Journal of Economics, 2016
: Before the law, at most = 0.4 | 0.4 cents
: After the law = 12.1 | 12.1 cents | *

The jump is huge and the final number is still low.

FICHA
: Authors = Jacopo Ponticelli and Leonardo Alencar, Quarterly Journal of Economics, 2016
: Data = 13,129 Brazilian manufacturers, 2003 to 2008
: Method = More and less congested districts compared, before and after the law
: Limits = Manufacturers only, in a period of economic growth; the law was amended in 2020

## Where courts moved, money arrived
The authors compared similar manufacturers in different districts. Where congestion was 28.3% lower, the reform produced more:

GRAF|The effect of the same law in less congested districts|Additional gain after 2005|Ponticelli and Alencar
: Secured loans = 5 | 5%
: Output = 2.3 | 2.3%

Investment also grew, by an extra 0.46 percentage points. A good law in an overloaded court yields little.

CTAM|Hello! I read the article on credit and courts and would like to review a loan or security in Brazil.|Are you lending to, borrowing from or selling on credit to a Brazilian company? We check the contract and the security before you sign.

## What the lender calculates
A credit committee works out two things, the chance that you will not pay and how much is left if that happens. The second depends on the security and on the time needed to reach it.

That explains why the fiduciary lien, alienação fiduciária, became so common in Brazil. The asset stays in the creditor's name until the debt is paid, and repossession is shorter. As a rule it also stays outside judicial reorganization.

| Security | For the creditor | For the borrower |
| Partner's personal guarantee | Reaches personal assets | Mixes the home with the company |
| Fiduciary lien on vehicle or machine | Faster repossession | Lower rate, with the risk of losing a productive asset |
| Card receivables or trade notes | Paid at the source | Keeps assets, reduces daily cash |
| Mortgage | Depends more on the courts | Usually a worse rate |

### What better security is worth
On a R$ 300,000 loan over 36 months, the installment at 2.2% a month is about R$ 12,150. At 1.7%, it falls to about R$ 11,200. That is some R$ 950 a month, or R$ 34,000 by the end. Compare the saving with what you would lose if the asset were taken.

## Four clauses to read before signing
- **Cross-default.** A delay in one contract lets the bank call all the others. Ask for a minimum amount and prior notice.
- **Security above the debt.** A R$ 900,000 property for a R$ 300,000 loan stops you from using it elsewhere. Negotiate partial release as the balance falls.
- **Receivables lock.** If all card sales pass through the lending bank, daily cash depends on it. Limit the lock to the installment.
- **Open-ended guarantee.** A partner who leaves the company remains a guarantor until replaced. Bring this into the exit negotiation.

## If you sell on credit to Brazilian companies
Put yourself in the bank's seat. An open invoice makes you an unsecured creditor, near the back of the line. For large amounts, ask for a fiduciary lien, receivables, credit insurance or partial prepayment, and choose documents that allow direct enforcement in Brazil.

## If the debt is already pressing
A creditor that expects to recover little and late will negotiate early. The best time to propose a deal is before the first missed installment, with numbers in hand.

1. **List the debts** Balance, rate, security and maturity.
2. **Show the cash** A 13-week projection convinces more than a promise.
3. **Propose a grace period with something in return** More security or a down payment for more time.
4. **Compare the total** A smaller installment for longer can double the debt.
5. **Know the limit** Judicial reorganization may help when the operation makes money and debt is the problem. When the operation loses money, it only delays the end.

We think security deserves as much negotiating time as the rate. The rate weighs while the company pays. The security weighs on the day it cannot. See our [support for foreign companies in Brazil](/en/foreign-companies-brazil/).
""",
 pitch="We review debts, security and cash, compare the total cost and lead negotiations with banks, suppliers and customers in Brazil, with a written proposal.",
 msg="Hello! I read the article on credit and courts and would like to discuss a debt or a guarantee in Brazil.",
 chamada="Are you about to sign a loan, a guarantee or a debt settlement in Brazil? Send us the contract first. The first conversation has no cost.",
 faq=[("Why is credit expensive in Brazil?", "There are several reasons, and the difficulty of recovering money is one. In the study, secured creditors received at most 0.4 cents per dollar before 2005 and 12.1 cents after."),
      ("Does a fiduciary lien enter judicial reorganization?", "As a rule, no. The creditor stays outside the plan, although repossession of goods essential to the operation may be suspended for a period."),
      ("Can a foreign creditor take security over assets in Brazil?", "Yes, in many cases, with rules that vary by asset. Rural land has specific restrictions. Check the registration requirements before relying on the security.")]),

dict(pt="assumir-o-erro-reduz-processos-estudo-michigan", slug="admitting-mistakes-fewer-lawsuits-michigan", area="Liability", crumb="Admitting a mistake",
 title="Does admitting a mistake reduce lawsuits?",
 h1="Does admitting a mistake to a customer reduce lawsuits? The Michigan case",
 desc="A university hospital began disclosing errors and offering settlements. Lawsuits fell from 2.13 to 0.75 per 100,000 encounters. See when it works in Brazil.",
 curta="in Michigan, admitting the failure, explaining it and offering a settlement came with a 65% fall in the rate of lawsuits. What worked was the combination. Apologizing alone, without investigating or repairing, did not have the same effect in another study. Investigate within days, state facts and put the settlement in writing.",
 corpo="""
The oldest advice in legal defense is to admit nothing. An American university hospital did the opposite and published the numbers.

The University of Michigan set up a three-step program. When something went wrong, the team investigated at once, told the patient what had happened and, if the error was the hospital's, offered compensation without waiting for a lawsuit. If it concluded that care had been proper, it explained why and defended itself to the end.

GRAF|Lawsuits per 100,000 patient encounters|Monthly rate, before and after the program|University of Michigan, Annals of Internal Medicine, 2010
: Before = 2.13 | 2.13
: After = 0.75 | 0.75 | *

Formal claims also fell, from 7.03 to 4.52 per 100,000 encounters. Time to resolution went from 1.36 to 0.95 years. The total cost of liability dropped to 41% of what it had been.

FICHA
: Authors = Researchers connected to the University of Michigan health system
: Published = Annals of Internal Medicine, August 2010
: Result = Fewer claims and lawsuits, faster resolution and lower cost
: Limits = Before-and-after comparison with no control group. Lawsuits were also falling in Michigan late in the period, and the hospital has its own insurer

## An apology alone was not enough
Another group, with authors from Vanderbilt University, studied American states that passed laws to protect doctors who apologize. The expectation was fewer lawsuits. It did not happen. For doctors who were not surgeons, the risk of a lawsuit even rose.

One possible explanation is that the apology tells the patient about an error they did not know of. With no investigation and no offer of repair, the patient keeps the problem and the proof. Admitting works when it comes with a solution.

CTAM|Hello! I read the article on admitting mistakes and we have a customer complaint to resolve in Brazil.|Did a serious complaint arrive from Brazil this week? Contact us before you answer the customer.

## What pride costs
A furniture company delivers a defective cabinet. The customer asks for R$ 4,000. The company finds it excessive and lets the case go to court.

| | Settlement in 15 days | Lawsuit |
| Paid to the customer | R$ 4,000 | R$ 4,000 plus R$ 3,000 for moral damages |
| Staff and owner hours | 4 hours | 30 hours |
| Cost of those hours at R$ 80 | R$ 320 | R$ 2,400 |
| Defense and expenses | R$ 0 | R$ 2,500 |
| Total | R$ 4,320 | R$ 11,900 |

This is our example, with a likely loss in court. If the complaint has no basis, the math changes and the company should defend itself. Michigan did too.

## Doing it safely in Brazil
A written admission can be used as evidence. That does not force you into silence. It forces you to follow an order.

1. **Answer the same day** Say you received the message, who is in charge and when you will reply. No opinion about fault.
2. **Investigate within five days** Photos, invoice, messages, who dealt with the customer.
3. **Notify the insurer** Before any offer. Settling without asking may cost you the coverage.
4. **State the facts** "The part was assembled with the wrong screw" is a fact. Leave the word fault for the legal document.
5. **Offer a repair with a date** Under the Consumer Code, if a defect is not fixed within 30 days, the choice between replacement, refund and discount belongs to the consumer.
6. **Sign the settlement** Amount, deadline and release for the matter discussed, in Portuguese.

### A first reply you can adapt
"We received your message about the cabinet delivered on December 12. We are sorry for the trouble. Carla, from customer service, will check what happened and call you by Thursday at 5 p.m. If you can, please send two photos of the damaged part and keep the packaging."

It shows that someone read the message, gives a name, sets a date and asks for evidence. It does not say who was at fault or promise an amount. If you promised Thursday at 5, call at 4, even if only to say that something is still missing.

## Volume changes the approach
A foreign company with hundreds of small claims in Brazil cannot treat each one as new. Sort them by cause, settle the ones you would lose and defend the others with a standard file of evidence. The cause that repeats is the one to fix. See how we handle [consumer litigation in Brazil](/en/consumer-litigation-defense-brazil/).

## When not to admit
When the cause is still unknown, when someone was seriously hurt or when a supplier may be responsible, say little and investigate more. Give assistance to the person, record everything and get guidance before signing.
""",
 pitch="We write your response script for complaints, lead settlements in Portuguese and defend the company when the claim has no basis. We also review contracts and policies.",
 msg="Hello! I read the article on admitting mistakes and would like to organize how we respond to complaints in Brazil.",
 chamada="Do you have an open complaint in Brazil? Tell us what happened before you answer. The first conversation has no cost.",
 faq=[("Can an apology be used against the company in Brazil?", "Yes, if the text admits fault. Report facts, show care for the person and leave amount, liability and release for the written settlement."),
      ("Does the Michigan program prove that admitting errors reduces lawsuits?", "Not on its own. The study compares before and after, and lawsuits were already falling in the state. The result is consistent with the idea, with that caveat."),
      ("Can we settle without telling the insurer?", "It is risky. Many policies require notice and prior consent, and settling without asking may compromise reimbursement.")]),

dict(pt="origem-da-sociedade-limitada-ltda-no-brasil", slug="origin-of-ltda-limited-company-brazil", area="Corporate", crumb="Origin of the Ltda",
 title="Why Brazilian companies are Ltda: a 1919 decree",
 h1="Why almost every company in Brazil is an Ltda: the story of a decree",
 desc="The limited liability company reached Brazil in 1919 through a short decree. See where it came from, what it protects and when partners still pay personally.",
 curta="the limited liability company was created in Germany in 1892 and reached Brazil on January 10, 1919, through Decree 3,708. It separates the partners' assets from the company's. The protection still holds, but it ends when accounts are mixed, when capital was promised and not paid in, or when a partner signs a personal guarantee.",
 corpo="""
Before 1919, anyone opening a small company with a partner in Brazil had two bad options. They could answer for every debt with their own assets, or set up a corporation, which was expensive and designed for large enterprises.

Germany already had the solution. On April 20, 1892, it created the GmbH, a smaller company in which each partner risks only what they undertook to put in. Portugal adopted the model in 1901.

FOTO|delfim-moreira

## A short decree, signed by an acting president
In Brazil, the jurist Inglês de Souza included the idea in a draft Commercial Code in 1912. The draft stalled. In 1918, congressman Joaquim Luis Osório took out the part that mattered and presented Bill 287.

It passed quickly. On January 10, 1919, Decree 3,708 was signed by Delfim Moreira, the vice president, who held office because the elected president, Rodrigues Alves, was ill. The text had few articles and left almost everything to the contract between partners.

| Year | What happened |
| 1892 | Germany creates the GmbH |
| 1901 | Portugal adopts the quota company |
| 1912 | Inglês de Souza proposes the model in Brazil |
| 1918 | Joaquim Luis Osório presents Bill 287 |
| 1919 | Decree 3,708 creates the Brazilian limited company |
| 2002 | A new Civil Code replaces the decree |
| 2019 | The law begins to allow a limited company with a single partner |

FICHA
: Sources = Text of Decree 3,708/1919 and an academic article in Quaestio Iuris, a journal of Rio de Janeiro State University
: What they show = The foreign origin of the model and the quick approval of a short text
: Limits = Legislative history; it does not measure how much the limited company added to the economy

## Four letters worth money
One requirement explains why companies still write Ltda on the sign. The name had to include the word limited. If it was missing, the managing partners answered without limit. Whoever sold on credit had the right to know who they were dealing with. The rule survives in the Civil Code, so check your contracts, proposals and email signatures.

CTAM|Hello! I read the article on the Ltda and would like to review or set up a company in Brazil.|Are you opening a company in Brazil or buying into one? We review the articles of association before you sign.

## Where the protection ends
Each partner answers for the value of their quotas, and all of them answer together for capital not yet paid in. The exceptions are more frequent than people think.

- **Personal guarantee.** The bank asks, the partner signs, and the Ltda stops protecting for that debt. It is the most common exception.
- **Capital promised and not paid.** If the contract says R$ 100,000 and R$ 20,000 came in, R$ 80,000 is missing. Any partner can be charged for it.
- **Mixed accounts.** Article 50 of the Civil Code lets creditors reach partners' assets in cases of misuse of purpose or commingling.
- **Labor, tax and consumer debts.** They have rules of their own, usually harder on partners who manage.

### An example
Two partners open a distributor with R$ 100,000 in capital, half each. Ana paid her R$ 50,000. Bruno paid R$ 10,000 and promised the rest. The company closes owing R$ 90,000 to suppliers, with no assets. Creditors can charge the missing R$ 40,000 to either of them, including Ana, who did her part. She then has to recover it from Bruno.

## Which type fits a foreign investor
| | Ltda with partners | Single-partner Ltda | Closely held corporation |
| Who uses it | Most companies | Those who want full control | Those bringing in investors |
| Upkeep | Low | Low | Higher, with books and meetings |
| New investor | Requires amending the articles | Stops being single-partner | Simpler, by issuing shares |
| Disputes | Depend on what the contract says | Do not apply | More detailed rules in the law |

A partner resident abroad needs a Brazilian taxpayer number and an attorney in Brazil with powers to receive service of process. Foreign capital also has reporting duties to the Central Bank. The steps are in [legal representative and market entry](/en/brazil-legal-representative/).

## What the contract does not say
The authors of the decree trusted the contract between partners. Today that is the weak point. Most companies use a filing template that does not say how to break a tie, how a partner leaves or what their part is worth. In our opinion, the exit clause is the most important one in an Ltda, and the one most often missing.

## Five questions for a review
1. **Has all the capital been paid in?** Keep the deposit slips.
2. **Who signs what?** Above a set amount, two signatures.
3. **What happens in a tie?** At 50/50, write down who decides or how one buys out the other.
4. **What happens if a partner dies?** Heirs join or receive cash.
5. **Which guarantees are active?** Make the list. A partner who leaves often forgets to ask for release.
""",
 pitch="We review articles of association, capital, guarantees and exit rules, and draft the partners' agreement that the filing template left out.",
 msg="Hello! I read the article on the origin of the Ltda and would like to discuss a company in Brazil.",
 chamada="Would you like to know if your Brazilian Ltda really limits liability? Send us the articles of association. The first conversation has no cost.",
 faq=[("What does Ltda mean?", "It is short for limitada, limited. It shows that partners' liability is limited, as a rule, to the value of their quotas, with all of them answering for unpaid capital."),
      ("When did the limited company appear in Brazil?", "On January 10, 1919, with Decree 3,708. Since 2003 the subject has been in the Civil Code, articles 1,052 to 1,087."),
      ("Can a foreigner own 100% of an Ltda?", "In most sectors, yes, and since 2019 a single partner is enough. Some activities have restrictions, so check yours before filing.")]),

dict(pt="trabalho-hibrido-estudo-1612-funcionarios", slug="hybrid-work-trial-1612-employees", area="Employment", crumb="Hybrid work",
 title="Does hybrid work succeed? A trial with 1,612 people",
 h1="Does hybrid work succeed? What a trial with 1,612 employees showed",
 desc="Two days a week at home cut employee departures by a third with no effect on performance. See the Nature study and what Brazilian labor law requires.",
 curta="in the Trip.com trial, published in Nature, two days a week at home cut departures by a third, from 7.20% to 4.80%, with no harm to reviews or promotions. In Brazil the arrangement must be written into the employment contract, and in most cases you still need to record working hours.",
 corpo="""
In 2021, the Chinese travel agency Trip.com had a question many employers share. Does letting people work from home part of the week hurt results?

Instead of debating, the company drew lots. Of the 1,612 employees in the trial, those born on odd dates could work from home on Wednesdays and Fridays. Those born on even dates went to the office every day. It lasted six months, and reviews were followed for up to two years.

GRAF|A third fewer departures|Share of employees who left within six months|Bloom, Han and Liang, Nature, 2024
: Office = 7.2 | 7.20%
: Hybrid = 4.8 | 4.80% | *

Reviews and promotions showed no difference. Satisfaction rose from 7.84 to 8.19 on a scale of up to 10.

FICHA
: Authors = Nicholas Bloom, Ruobing Han and James Liang, Nature, 2024
: Method = Assignment by date of birth, 1,612 employees, six months
: Result = A third fewer departures and equal performance
: Limits = One technology and travel company in China, with graduate employees. One of the authors is a co-founder of Trip.com

## Who gained most
Among women, departures fell from 9.19% to 4.18%. The effect was also larger for non-managers and for people with long commutes. Among managers, no change appeared.

GRAF|Among women, departures fell by more than half|Share who left within six months|Bloom, Han and Liang
: Women, office = 9.19 | 9.19%
: Women, hybrid = 4.18 | 4.18% | *

Managers changed their minds too. Before the trial they expected a 2.6% loss of productivity. At the end, they estimated a 1.0% gain.

CTAM|Hello! I read the article on hybrid work and would like to set rules for our team in Brazil.|Does your team in Brazil already work from home with nothing signed? We put it in order with a contract amendment and a policy.

## What keeping one person is worth
A company has 40 employees and loses 8 a year. Replacing each one costs severance, hiring and three months until the person performs. At R$ 9,000 per departure, that is R$ 72,000 a year. With a third fewer, it would save about R$ 24,000. Replace the numbers with yours and deduct any allowance for internet and equipment.

The trial applies to work done on a computer. In Brazil, 7.9% of workers worked from home in 2025, according to the statistics office IBGE. That is a small share, concentrated in services.

## What Brazilian law requires
The labor code (CLT) treats hybrid work as telework, even when the person comes to the office some days.

| Point | Rule |
| Contract | Telework must be in the individual contract or an amendment |
| Moving to home | By mutual agreement, with an amendment |
| Return to the office | The company may order it, with at least 15 days of transition |
| Equipment and expenses | The contract says who provides and what is reimbursed |
| Working hours | Only people paid by output or task are exempt from time control |
| Health | The company gives written guidance and the employee signs a statement |

The hours row causes the most lawsuits. Many employers believe telework ends time control. It does so only when pay is by output or task. Anyone hired by the hour must be recorded, and a message at ten at night may become overtime.

### The hour nobody recorded
An analyst earns R$ 4,200 a month. With the 210-hour divisor in force since December 16, 2026, an hour is worth R$ 20, and overtime, with the minimum 50% premium, R$ 30. Answering messages for 30 minutes after work on 22 days makes 11 hours and R$ 330 a month. Over five years, R$ 19,800, before the effect on vacation, the 13th salary and the severance fund. With eight people in the same routine, more than R$ 158,000.

A headquarters several time zones away makes this worse. Set a cutoff for messages in Brazilian time and use time tracking by phone.

## A 90-day trial in your company
1. **Choose the roles** Those whose output can be measured. Start with a small group.
2. **Fix the days** Two at home, the same ones for the team.
3. **Sign the amendment** Days, hours, equipment, confidentiality and the rule for returning.
4. **Measure** On-time delivery, absences and resignations. Record the previous 90 days for comparison.
5. **Decide on a set date** Keep, adjust or end it. Say from the start that it is a trial.

Work at home also has to enter the workplace risk assessment under safety standard NR-1, which now covers psychosocial risks. If you hire in Brazil without a local company, check first who the employer is and who signs. See [support for foreign companies](/en/foreign-companies-brazil/).
""",
 pitch="We prepare the contract amendment, the hybrid work policy, time control and the health statement, and brief your managers before you begin.",
 msg="Hello! I read the article on hybrid work and would like to adopt it safely with our team in Brazil.",
 chamada="Would you like to test hybrid work in Brazil without creating labor claims? The first conversation has no cost.",
 faq=[("Does hybrid work reduce productivity?", "In the Trip.com trial, no. Reviews and promotions were the same in both groups, with a third fewer departures in the hybrid one."),
      ("Must remote employees in Brazil record their hours?", "Yes, if the contract is based on working hours. The labor code exempts only telework paid by output or task."),
      ("Can the company order a return to the office?", "Yes, with notice and a transition of at least 15 days, recorded in an amendment. Check the collective agreement first.")]),
]
