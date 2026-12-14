# PhantomLoad: the 61% of US demand response capacity that goes unrealised is not evidence of waste

[![DOI](https://zenodo.org/badge/1422625198.svg)](https://zenodo.org/badge/latest-doi/1422625198)

**Rule tested:** Demand response capacity that is enrolled but never delivered is wasted money. **Verdict: Fails.**

Does the demand response capacity utilities enrol but never deliver represent
wasted money?

## The question

Every year US utilities report two numbers to the federal government: the peak
reduction their demand response programs *could* deliver, and the reduction they
*actually* delivered. The second is consistently about 39% of the first. The gap
is roughly 19 GW, it has held for twelve years, and it is the empirical basis for
a familiar argument: that a large share of enrolled demand response is capacity
nobody can call on, paid for by ratepayers and counted in reliability filings.

This repository tests that argument against the public record.

## The answer

The gap is real. The argument is not supported, and the reason is more
interesting than either.

Three separate questions stand between the measurement and any interpretation of
it, and the public data settles none of them.

**Is the unrealised capacity absent, or merely uncalled?** The aggregates record
capacity that was not realised, not capacity that failed, and separating them
takes a longer panel than exists: rejecting a one-in-ten-year reserve at 95%
confidence requires 29 years of quiet, and more under realistic weather
persistence, against twelve years of data. That bound is the **rule of three**,
a standard result from 1983, applied here rather than derived here.

The ratio itself is narrower than it looks, and earlier versions of this
repository misdescribed it. EIA's form instructions define the actual figure as
the reduction **measured at the time of the company's annual system peak hour**,
and potential as what could occur in that hour if all demand response were
called. So the dispatch utilization is the share of enrolled capacity running
in one hour a year, not the share used during the year. A program called on ten
other afternoons and not in that hour reports zero. Florida Power & Light says
it has "only activated the program a few times per year for just a short period
time", if at all. The definition does not change any number here. It
changes what a zero can mean, and it makes the reports checkable against what
the same utilities report elsewhere on the same form.

Utility-level data narrows it, by less than this repository first claimed.
Capacity that would fail if called produces *partial* delivery. Capacity never
dispatched produces *exactly zero*, because not calling an event has no partial
version. So a point mass at zero reads as non-dispatch rather than failed
dispatch. Whether that capacity would have delivered is a second question, and
the obvious test of it, whether the same program reports something in another
year, says less than it first appeared to.

EIA's utility-level files for 2016 to 2018 cover every reporting utility. Each
year, utilities reporting exactly zero held **10.0% to 17.8% of enrolled**
capacity, and those reporting no actual figure at all held another
**15.3% to 16.9%**. Among the 304 utilities reporting a figure in all three
years, only **9 of 304** reported zero every year, and **79% of the capacity**
ever reported at zero belonged to utilities that reported something positive in
another year. Earlier versions read that as the signature of available capacity.
Varied 288 ways, it stays a **majority in 202 of 216 capacity-weighted
specifications**, so the number is not fragile. Its meaning is. Reading the 26
utilities behind it, **15% of the capacity ever reported at exactly zero**
belongs to utilities with a measured delivery in another year. The rest stayed at
zero (21%) or rotated only into reports that show nothing about availability
(64%): a program whose enrolled figure fell twentyfold, a report within 0.02% of
enrolled capacity, and positive years under 4% of potential. Followed one year
forward, capacity at zero that reported again delivered **15% of its potential**
the next year, against 45% for capacity that had delivered a measured amount. So the zero mass
is non-dispatch in the peak hour; for a minority of it the capacity has shown it
can deliver, and for the rest three years of data cannot separate a rarely
called reserve from a program that does not operate. The one case whose timing
can be checked fits the uncalled reading. Santee Cooper reported zero in 2016
and 2017 and then 520.4 MW of its 520.5 MW in 2018, the year its annual peak
came from the January 2018 cold, **4.3% above its earlier maximum**; its
planning documents describe that load as non-firm and excluded from reserve
planning. The largest persistent zero is Baltimore Gas and
Electric, which reported zero from 2015 through 2018, and whose program bids into
PJM's wholesale market, so its peak reduction may simply be recorded in the other
accounting. Above zero the distribution is continuous and separates nothing.

![rotation](figures/fig13_rotation.png)

**Nearly a third of reported deliveries are not measurements.** Among utilities
reporting a positive actual figure, **30% of reports set actual exactly equal to
potential**, rising to 55% of the smallest programs, and 67 utilities do it in
every year. A program whose delivered figure equals its enrolled figure three
years running is recording a contract or copying a field. That convention
explains most of a result this repository published and has now withdrawn: an
apparently steep fall in utilization with program size, from 96% of potential in
the smallest quarter of programs to 48% in the largest. On reports that carry a
measurement the gradient is weak (rho -0.13), and the median utility realises
**50% excluding those reports**, close to the capacity-weighted national figure,
not the 67% the raw reports suggest. Size still matters for reading a single
program's number, mainly because small programs so often report a contract
rather than an outcome. `python -m phantomload benchmark` compares against peers
of similar size and flags the convention.

**The gap is three different things, and two of them are mostly one.** In 2018
the unrealised 59.5% splits into partial delivery (34%), capacity with no actual
figure reported (15%), and the zero mass (10%). The blanks are not small
utilities exempt from the question: **none of the 1,104 or more short-form
filers** a year appears in the demand response file. They are mostly the
zero mass entered another way: **73% of the capacity ever left blank** belongs
to utilities that report an exact zero in another year, and half of it to
utilities that never report anything else. Partial delivery is the largest
piece every year, **49% to 57% of the gap**, and whether it responds to system
conditions is the question this repository could not settle. If system need
decided how much of each program got called, utilization would rise and fall
together across utilities in the same footprint. Whether that shows up depends
on two choices made once: whether to include the reports where actual simply
equals potential, and how many utilities a footprint needs before it counts.
Across the nine combinations, the regional common share exceeds what shuffled
labels produce in all nine and is significant in **3 of 9**, with p ranging
from 0.0070 to 0.37. With every report included, as first published, nothing is
detectable (**p = 0.37**); excluding the copied reports, a modest regional
component appears. Two sharper tests, possible once each utility's own peak was
in hand, point the other way. Within a utility, utilization does not rise with
the size of the year's peak: across the 99 utilities whose demand response is
too small to move their own peak, the slope is zero, and a rise of **2 points of
utilization per percent of peak** would have been detected. And the January
2018 cold, which pushed **59 utilities** to new winter peaks, did not raise their
utilization relative to everyone else's. Either most enrolled capacity runs in
either season and is not called harder in a harder year, or the reports do not
follow the single-hour definition, and these files cannot say which. So this
part of the gap is open and the evidence on it is mixed, and it is the most
important open question in the repository.

Whether the zero and unreported shares are wholesale bookkeeping is also open,
and this too was first reported more firmly than the data allows. If they were
reductions recorded in an RTO's settlement instead of the retail filing, they
would cluster inside RTO footprints. Pooled, they cluster outside: **39% outside
RTO footprints against 22% inside**. Dropping one state at a time shows that
difference is mostly Florida, where Florida Power & Light, Duke Energy Florida,
Tampa Electric and the City of Tallahassee reported zero or nothing in every
year, and which holds **53% of the zero-or-unreported capacity outside RTO
footprints**. Without Florida the shares are **25% outside and 22% inside**,
unreported capacity is more common inside footprints than outside, and the
bookkeeping explanation is neither supported nor ruled out. The mechanism ACEEE
proposed in 2017, utilities long on capacity simply not calling, may describe
Florida, where the regulator describes FPL's residential load management as
used in system emergencies; it is not shown to describe anything wider.

![decomposition](figures/fig12_decomposition.png)

An earlier version of this paragraph rested on ACEEE's 2015 table of the 28
largest programs, where 5 of 25 reported exactly zero, including
**Florida Power & Light Co reported 1,666 MW** of potential and none delivered,
with a **median 28%** across the rest. The full population supersedes it and
agrees with it.

**Is it expensive?** Pricing demand response against a peaker requires aligning
three accounting bases, and the public record aligns none of them. Enumerate
every defensible pairing and demand response wins six of eight, including both
pairings that mix nothing. The framing under which it looks expensive is the
framing that haircuts one side and not the other.

That understates the case, and the correction came from reading the resource
adequacy literature. This repository had been haircutting demand response by its
dispatch utilization and treating that as an accreditation factor. It is not one.
The field accredits demand response by effective load carrying capability, which
asks what share of enrolled capacity is dependable in critical hours, while the
dispatch utilization also counts years when nothing was called. Published ELCC
values put a four-hour curtailment program at **about 83% in summer**, against
the 39% this repo had been using, which moves demand response from $128.78 to
**$60.71 per accredited kW**-year, **a factor of 2.12**. On that basis it wins
**5 of 6 cells**. The one it loses is the winter four-hour case, which is the
seasonal problem below arriving by a third route, though narrowly: it loses by
3.5%, and an ELCC of 57% rather than the published 55% would win it.

**Do respondents even mean the same thing?** After holding class mix constant,
reported capacity per enrolled customer varies more than fivefold across census
divisions. Imposing the least intense division's reporting standard on everyone
erases the gap entirely. That is not evidence that the gap *is* a reporting
artefact, since genuinely different programs produce the same signature. What it
means is that nobody can call the gap non-performance without first arguing that
reporting is consistent across respondents, and no such argument appears in the
source.

For part of the population the same form now shows it directly. Potential is
defined in the peak hour, so it cannot exceed the load in that hour, which is the
reported peak plus the savings achieved in it. **18 utility-years** from 8
utilities, cooperatives in North Dakota, Minnesota and Nebraska, report more
potential than that, **3.4% of the capacity** that can be checked; the largest
is Cass County Electric Cooperative, with 467.8 MW of potential against a peak
hour load of 397.4 MW. Their utilization is 24% against 45% for everyone else.
The pattern is consistent with reporting the connected load under a
load-control program rather than savings in the peak hour, and it is evidence of
exactly the inconsistency the fivefold spread could only make room for.

![peak check](figures/fig14_peak_check.png)

What survives is narrower and more useful than the headline. The measurement is
solid. Every reading of it turns on an accounting choice rather than on
evidence. And the quantity that actually decides the economics is *when* demand
response is called, not how much is enrolled: the call window hits the scarcity
tail at 11x to 15x over chance, while the price in those hours is the one number
neither the retail nor the wholesale accounting reports.

![verdicts](figures/fig9_verdicts.png)

## The evidence in one screen

| | |
| --- | --- |
| Dispatch utilization | 39.2% mean, 2013 to 2024, no trend worth reporting |
| What the actual figure measures | the reduction running in one hour, the company's annual system peak hour |
| Exact-zero reporting, every utility, 2016 to 2018 | 10.0% to 17.8% of enrolled capacity per year |
| Zero-reported capacity with a measured delivery in another year | 15%, though 79% reports something positive somewhere |
| Unreported capacity at utilities reporting an exact zero in another year | 73% |
| Zero and unreported capacity, outside against inside RTO footprints | 39% against 22%, but 25% against 22% without Florida |
| Potential above the utility's own load in the peak hour | 18 utility-years, 3.4% of the capacity that can be checked |
| Utilization against the size or timing of the utility's own peak | no response detected; 2 points per percent of peak would have been |
| Cost, enrolled basis | $50.39 per kW-year |
| Cost, delivered basis | $128.78 per kW-year |
| PJM comparator | $149.31 gross CONE, $68.35 net, both per kW-year |
| Accounting pairings favouring demand response | 6 of 8, and 2 of 2 internally consistent |
| That verdict across every cost year, auction and PJM zone | majority in 96.7% of 300 configurations |
| Accredited the way the field accredits, not by dispatch utilization | 5 of 6, losing only the winter four-hour case |
| Reserve share needed to flip the cost verdict | -8.8% against gross CONE, 56.8% against net |
| Regional spread in reported intensity | 5.5-fold, mix-adjusted |
| Residential enrollees who could also be on a time-varying rate, 2018 | 13% to 33% utility by utility, against 0% to 83% from national totals |
| Residential demand response enrolment that is direct load control | at least 45% to 50%, at most 78% to 83% |
| Scarcity targeting of the call window | 11x to 15x over chance |
| Oversupply targeting of the same window | 0.07x to 0.16x |

Full write-ups in [FINDINGS.md](FINDINGS.md), the attacks on all of it in
[FALSIFICATION.md](FALSIFICATION.md), and the rules the work runs on in
[METHOD.md](METHOD.md), most of which are portable to research that has nothing
to do with demand response.

> **Retracted from the first version.** This repo originally swept an assumed comparator range of 80 to 150 dollars per kW-year with a central value of 115, described as the commonly quoted CT range. Pulling PJM's actual planning parameters showed the range was wrong in the way that mattered: net CONE for the RTO is $68.35, below the assumed floor, and it is the number that decides the comparison. The assumed range would have made the cost verdict look like a close call driven by uncertainty. It is not. It is driven by which CONE basis you pick, and that is a choice, not an error bar.

## Who this is for, and what to do with it

**Commission staff and regulators** reviewing demand response filings, integrated
resource plans or capacity claims. Start with [CHECKLIST.md](CHECKLIST.md): eight
questions to ask before reading a potential-versus-actual gap as underperformance,
each with the evidence behind it and the data request that answers it.

**Utility planners and program managers.** Place your program among every US
program of similar size, and check its potential against your own peak, which
the form's definition caps it at:

    python -m phantomload benchmark --potential 120 --actual 45 --peak 2400

With several years of your own records, run the classification the zero-mass
results rest on: `python -m phantomload zero-mass your_data.csv`. It reports how
much of your zero-reported capacity shows a measured delivery in another year,
which is the part that matters, alongside the plain rotation share this
repository first published and then found overstated.

**Resource adequacy and capacity market analysts.** FINDINGS section 9 and the
accreditation correction: the eight pairings of accounting bases, why a
dispatch utilization is not an accreditation factor, and why the winter
four-hour case is the one demand response loses.

**Researchers.** [ROADMAP.md](ROADMAP.md) is a research agenda organised by how
much of the gap each open question carries, with the competing explanations,
the test that would separate them, where the data lives and the function to
start in. The most valuable single question, whether partial delivery responds to
system conditions, accounts for half the gap.

**Journalists and advocates.** The short version: the national shortfall is real,
a large part of what utilities report as delivered is a contract figure rather
than a measurement, and the public data cannot show the shortfall is waste. [CHECKLIST.md](CHECKLIST.md) says what would have to be shown first.

## A note on terminology

The ratio this repository is about, EIA's *actual* peak demand savings divided by
its *potential* peak demand savings, is called **dispatch utilization** here.
That name is coined for this work because the obvious one is taken.

In evaluation practice, **realization rate** means evaluated savings divided by
*claimed* savings for a program that was in fact dispatched, and it measures
measurement error. Dispatch utilization measures something else entirely: how
much of an available capability was called on. A program can have a realization
rate of 1.0 and a dispatch utilization of 0.0 in the same year, by performing
perfectly on every event while being called for none. Most of the gap this
repository studies is the second thing, not the first, and early drafts used the
borrowed term and were wrong to.

Both figures are defined at a single hour. The form asks for potential savings
at the system peak hour and actual savings measured at the company's annual
system peak hour (DATA.md section 1 quotes it), so dispatch utilization is the
share of enrolled capacity running in the hour that set the year's peak. Earlier
versions described it as the share realised during the year, which is a looser
quantity than the one reported.

## Scope, and what was not checked

Everything here measures **utility-administered retail demand response**, the
population EIA-861 collects. Wholesale market registrations reported by the RTOs
and ISOs are a separate and comparably sized accounting, 33,272 MW in 2024
against 30,542 MW of retail potential in 2023. They overlap, the overlap is not
published, and the two totals **must not be added**. Track 7 works through what
the second accounting does and does not settle.

**Part of this was published in 2017 and the repository did not know.** ACEEE
analysed the same EIA series at utility level nine years earlier, reported the
same dispatch utilization, and stated the uncalled-versus-absent problem in one
sentence. The headline here is a reproduction, **not a discovery**. See
[PRIOR_WORK.md](PRIOR_WORK.md), which also records what that work supplied:
the utility-level table now driving the dispersion result above, which this
repository had been listing as unavailable.

**The literature search reached grey literature and open papers, not
journals.** A targeted search across eight questions has been run and is
recorded in PRIOR_WORK.md, with what it confirmed, what it corrected and what it
did not find. It reached government and market monitor reports, evaluation
archives, preprints and open-access papers; paywalled journals only through
their abstracts. Where this repository says something has not been published,
it means no prior published treatment was located, which is a report on a
search rather than a fact about the world.

![utilization](figures/fig1_utilization.png)

## About the name

Two problems with it, and the second is worse than the first.

**It claims more than the findings support.** "PhantomLoad" implies the shortfall
is capacity that does not exist. Three of this repo's own results argue against
reading it that way: the data cannot separate uncalled capacity from
non-performing capacity (track 1), the internally consistent cost comparisons
favour demand response (synthesis), and reported enrolment intensity varies
enough across regions to hold the entire shortfall on its own (track 8, attack
D). Prosecuted cases of literally fabricated capacity exist, at a scale orders of
magnitude too small to carry the aggregate.

**It already means something else in this field.** "Phantom load" is established
usage for standby draw, the few watts a television or charger pulls while
switched off. Someone searching the term wants that, not this. There is also an
exact-name repository on GitHub, `priyajs/phantomload`, about load testing.
Neither is a licensing problem; both are a findability problem, which is the one
that matters for a research repo.

**What it should probably be called, and a correction.** An earlier version of
this section recommended `dr-realization`, on the grounds that realization rate
was the industry term for this ratio. It is not: realization rate means
evaluated over claimed savings for a dispatched program, a different quantity
measuring a different failure, and a name built on it would have mis-described
the work to exactly the evaluators most likely to search for it. See the
terminology note above.

The standard this repository is published against asks for a name that works as
a proper noun for the work rather than the generic term for the phenomenon, so
that citations do not leak to the concept. The candidate that fits what the
findings now say is `dispatchgap`, for the gap between what is enrolled and
what is dispatched, which names the measurement without presuming what it
means. An earlier version also offered `benchstrength`, for capacity sitting on
the bench. That name assumed the capacity was available, and the utility-level
evidence for that was withdrawn in v0.4.3, so it is no longer recommended. Both
were checked and are free on PyPI and unused under the author's GitHub account;
`uncalled` is taken. `tools/rename.sh` performs the rename end to end, including
the package directory, imports, packaging metadata, citation file and every doc
reference, and re-runs the tests and the claims guard afterwards.

The name has been left alone here on purpose. Renaming after the fact would tidy
away how much the conclusion moved, and the tagline is worth reading as the claim
being tested rather than the claim being made. But if this is ever published,
rename it first.

## What is measured, what is calibrated, what is simulated

This matters more here than in most repos, because the tempting version of this analysis is entirely synthetic. Every result row carries a `provenance` column, and the tracks are honest about which bucket they are in.

| Bucket | Tracks | What it rests on |
| --- | --- | --- |
| Measured | 1, 2, 6, 7 | EIA-861 national DR aggregates by sector, 2013-2024, transcribed from published Electric Power Annual tables. Nothing modelled. |
| Measured input, proxy outcome | 4 | Real hourly generation by fuel for CISO, ERCO and PJM from CarbonCast. Curtailment itself is a **proxy for oversupply conditions, not a measurement of curtailed MWh**. |
| Measured, second source | 2's comparator, 1's regional cut, 5's denominator, 7's wholesale check | PJM RPM planning parameters for the 2026/2027 and 2027/2028 auctions, and FERC's 2025 Assessment of Demand Response and Advanced Metering, which carries EIA-861 by census division plus wholesale registrations reported by the RTOs themselves. |
| Assumption, swept | 3, 5, storage comparator | Price elasticities, DLC response rates, storage capacity cost. Every one is a range in `phantomload/shared/calibration.py`, swept end to end, never a point estimate. |
| Identity | the cost algebra in 2, the window math in 1 | True by construction. Reported as identities so they are not mistaken for findings. |

There is no track here whose headline depends on a number this repo invented.

## Findings

| Track | Question | Result |
| --- | --- | --- |
| 1 utilization | What share of enrolled capacity shows up? | 39.2% mean, stable for 12 years. More usefully: a 12-year panel can only rule out reserve resources designed for events more frequent than **4.5 years**. Ruling out a 1-in-10-year reserve at 95% needs **29 years of quiet**, and that closed form assumes independent years: model extreme conditions as persistent and it takes **65 years at persistence 0.6**, **2.2x longer**. Phantom and reserve are not separable here. A shift-share split of the **-4.7 points** since 2013 puts **118% of it** inside sectors rather than in the mix, driven by **commercial, which fell from 2013's 49.7% to 33.4%**. Regionally, class mix alone implies utilization ranging **30.4% in the East South Central to 37.9% in New England**, and three census divisions hold **59.3% of enrolled capacity**. |
| 2 cost | Still cheap per kW delivered? | $50.39 enrolled, $128.78 delivered, against PJM's published $149.31 gross and $68.35 net CONE. Demand response needs **33.7% to clear gross CONE** and **73.7% to clear net CONE**; measured utilization is 39.2%, so it clears one and misses the other by half. In the PL zone net CONE is **$88.89**, the only zone where net CONE fell year over year. Energy revenue is **54.2%** of the RTO peaker's gross cost, which is the size of the netting asymmetry, but correcting it cannot rescue demand response: the gap to net CONE is **$60.43 per kW-year** and closing it would need avoided energy worth **$0.65 per kWh** across every event hour, which is **12.7x the annual load-weighted average** PJM LMP, so **0% of that grid** of plausible hours and prices clears. Priced at the annual average itself the correction covers **7.9% of the gap**. The cheapest sector also flips: **industrial on the enrolled basis and residential on the delivered basis**, and **commercial demand response costs more per delivered kW than building the peaker** on either basis. |
| 3 price vs DLC | Is residential DR mostly price-based? | No. Measured delivery of **0.45 kW** per enrolled customer is **1.8x to 9.0x** what any purely price-based fleet produces, against evaluation values reported on the same per-customer basis. The form's own count of direct load control customers brackets the mix: at least **45% to 50%** of residential enrolment is direct load control and at most **78% to 83%**, depending on whether the many blank lines count as none or all, and utilities whose enrolment is mostly direct load control deliver **0.94 kW** per enrolled customer against 0.40 kW where it is under a tenth. The modeling that tried to infer the mix from the national ratio alone, and the units contradiction it surfaced and resolved, is in [MODELED.md](MODELED.md). |
| 4 curtailment | Can DR absorb curtailed renewables? | Not as currently scheduled. Lift of curtailment-risk hours inside a summer-evening call window is **CISO 0.16, PJM 0.07, ERCO 0.00**, all far below 1. CISO oversupply peaks at local **hour 12** in May, not at the evening peak. Move the window to all-year midday and the lift becomes **2.46x**, but that is a different product: absorbing surplus needs load increase, not load shed. Robust across **24 combinations** of threshold and proxy definition, **max lift 0.45**. The mirror image holds too: the same window captures the scarcity tail with lift **11x to 15x**, containing **59% to 76%** of the top 94 net-load hours, a **68-fold** targeting asymmetry. It was built for the second job. Its blind spot is seasonal, not hourly: **6 of ERCOT's top 200** net-load hours are February 2021, unreachable by a summer-only window, and that count is a floor because generation data cannot see shed load. The gap is structural rather than storm-specific: winter net load reaches **91% of its annual maximum in ERCO**, 85% in PJM. Scoped, though: PJM's wholesale market retired **3 summer-only products** and has required year-round availability **since the 2020/2021 delivery year**, so this applies to the retail population EIA measures, which publishes no seasonal availability at all. |
| 5 double counting | How many customers are exposed to tariff and program double counting? | **18,240,088** customers were on a time-varying rate in 2023 against 10.6 million in DR programs, so from national totals the overlap is between **10.9% and 100%** of DR enrollees, led by **Pacific at 5.76** dynamic-pricing customers per DR customer. The upper end is an artefact of adding up first: computed utility by utility for 2018, the latest year with utility files reachable, **13% to 33%** of residential enrollees could also have been on a time-varying rate, and at most **45% allowing overlap across utilities** within a state, where that year's national totals allowed **83%**. The floor is mostly four Maryland and Delaware utilities whose peak-time rebates reach nearly every residential customer. How much of the claimed reduction the overlap inflates depends on an attribution model, which is in [MODELED.md](MODELED.md). |
| 6 overhead | Does bad utilization come with heavy overhead? | No. The compounding hypothesis fails: pooled correlation across sector-years is **r = +0.10**, the wrong sign. Residential carries **48.9%** of program cost as non-incentive overhead against industrial's **4.9%**, an **8.9x** spread per delivered kW, but residential also has the best utilization. |
| 7 cross-validation | Does the ratio survive a second estimator? | Yes, and the first version of this track was wrong to say otherwise. Within EIA the energy column is not independent: it falls **-69.9%** at the 2023 reclassification while realised peak moves **-5.4%**, and implied event hours split implausibly at **218 hours for residential and 25 for industrial**. But the RTOs report their own registrations, **33,272 MW** in 2024, **1.08x** national retail potential, and PJM deployed at least **46.9%** of its registered demand response at the third-highest peak in its history. Different reporters, different method, same order of magnitude, and the same unresolved ambiguity. Registration double counting and **$38.4M in civil penalties** for capacity that did not exist are both in the regulatory record. |
| 8 falsification | Does the headline hold? | Two attacks survived, two landed. Multi-year windows do not rescue the capacity: the best single year of the whole panel still only realises **44.6%** of mean enrolled. Against the cheapest published comparator demand response still loses on the delivered basis at **$128.78**. But the reserve attack works from both directions: against gross CONE the required reserve share is **-8.8%**, meaning none is needed, and against net CONE it is **56.8%**, meaning most of the shortfall would have to be legitimate insurance. A fourth attack opens a third explanation the repo cannot close: after holding class mix constant, reported MW per enrolled customer varies **5.5-fold** from the **Pacific to the Mountain** division, and imposing the least intense division's standard on everyone moves utilization from **35.2% to 90.6%**. That bounds the room inconsistent reporting has without occupying it, since **genuine program-design differences produce the same signature**, and only **30% of enrolled MW** sits near the national norm. Persistence separates them partway: **7 of 9 divisions** are stable year over year, favouring genuine differences, but **Mountain lost 51.8% of its enrolled customers in one year while its reported capacity rose 8.9%**, which no real fleet does. |
| 9 mechanisms | What produces each part of the gap? | Three components that behave differently. Partial delivery is the largest, **49% to 57% of the gap**, and whether it follows regional conditions is specification-dependent, significant in **3 of 9** specifications. Exact zeros read as non-dispatch, and **15% of the capacity ever reported at exactly zero** shows a measured delivery in another year. Zero and unreported capacity is more common outside RTO footprints mainly because of one state, Florida. Separately, **30% of reports set actual exactly equal to potential**, a contract recorded as a delivery. |
| 10 reporting | Do the reports measure what the form asks for? | Partly. The actual figure is defined at one hour, the company's annual system peak hour. Checked against the same utilities' own peaks, **18 utility-years** report potential above the load in that hour, which the definition rules out. Utilization does not respond to the size or timing of the peak, and each test states what it could have detected. Copying potential into actual is more common without interval meters, **37% against 25%**, but a quarter of fully metered utilities' reports copy too, so inability to measure explains part of the convention, not most of it. The unreported group is mostly the zero mass under another label. |

Full write-ups in [FINDINGS.md](FINDINGS.md) and [FALSIFICATION.md](FALSIFICATION.md). [METHOD.md](METHOD.md) has the 18 rules the repo runs on, each with what went wrong to produce it and whether a test enforces it. Most of it is portable to work that has nothing to do with demand response.

## Why you can trust the numbers

- Every quoted figure in these docs is recomputed by `tools/check_claims.py`, which fails the build on drift in either direction: change the analysis without the text, or the text without the analysis, and CI goes red. 221 claims are pinned, and the same script rejects dead links to files that no longer exist.
- Results that carry the argument are varied before they are trusted, and then read case by case. The rotation statistic runs under 288 specifications, the footprint comparison under 96 with every state dropped in turn, the common-shock test under 9 and the cost headline under 300. The v0.4.3 grids withdrew two readings that had stood in this README since v0.3.0 and v0.4.0, one because the statistic did not measure what the prose said and one because a single state carried it.
- Reports are checked against what the same utilities reported on other pages of the same form in the same year: potential against their own peak load, the unreported group against the list of short-form filers, the direct load control count against enrolment. That cross-check, not a new statistic, is what found utility-years reporting a potential the form's own definition rules out.
- The same script enforces caveat retention. Delete the sentence saying the comparator is unverified, or the one saying phantom and reserve are not separable, and the build fails. It also rejects overclaiming language outside retraction blockquotes.
- The source table is checked against itself: published sector values must sum to published totals within EIA's own rounding, and spot values are pinned to the published table cell by cell. `tools/check_source.py` re-fetches the live EIA tables and diffs them against the vendored copy, so a future EIA revision of a prior year surfaces as a failure rather than as silent staleness.
- Simulated records cannot masquerade as measured ones. They are built through `synthetic_program()`, which stamps provenance at construction and ignores any attempt to pass a different one.
- `verify.sh` rebuilds everything from a clean checkout in a fresh virtual environment and reports whether every committed file in `results/` reproduced byte for byte, the claim ledger aside, since it records the commit and environment. For v0.5.0, run from a `git archive` of the tag, every one did. Figures pin their font and reproduce visually; antialiasing differs slightly between matplotlib builds.
- The cost algebra is asserted as an identity to 1e-9, which catches unit slips between thousand-dollars and MW.
- Pseudo-replication is called out where it exists: track 6's pooled correlation reuses four recurring sectors, so the sector-mean version is reported next to it and neither is presented as inferential.

## Layout

```
phantomload/
  shared/        dr_program.py registry, eia861.py loaders, calibration.py parameters, plotting.py
  tracks/        t1..t11, one module per track, each with run()
  synthesis.py   the capstone: every pairing of accounting bases, in one table
data/            EIA-861 national panel and 2016 to 2018 utility files, PJM CONE and LMP, FERC regional and RTO tables, CarbonCast hourly generation
tools/           eight data builders, check_claims.py, check_source.py, claim_ledger.py, rename.sh
results/         every table each track produces, plus findings.json
figures/         14 figures, all drawn from track outputs
METHOD.md        the rules, what they cost to learn, and what enforces them
MODELED.md       simulated analyses, kept out of the citable findings by rule
CLAIMS.md        every quoted figure with its provenance record, generated
PRIOR_WORK.md    what was already published, and what is still unsearched
tests/           251 tests
```

## Install and run

```bash
pip install -e ".[dev]"
python run_all.py            # all tracks, tables, figures
pytest -q                    # 251 tests
python tools/check_claims.py # 215 claims recomputed against the docs
python tools/check_source.py # diff the vendored panel against live EIA (skips offline)
```

## Data

See [DATA.md](DATA.md) for provenance, licences and how to refresh. Short version: EIA-861 aggregates and utility files are US government works; CarbonCast hourly generation is Apache-2.0 and is redistributed here with its licence and NOTICE.

## Limitations

- The national EIA panel has no program-type split. For 2016 to 2018 the form's own count of direct load control customers brackets the residential mix (track 3), but price-based against capacity-market programs still cannot be separated, only modelled. The registry schema supports program-level records; the public data does not fill them.
- The actual figure is defined at one hour, and the reports do not visibly follow it: utilization does not move with the size or timing of each utility's peak. Without program season flags or event logs, a low ratio cannot be split into not called, not running in that hour, and not reported to the definition.
- Capacity-weighted statistics over a few dozen utilities are carried by a handful of them. The three largest hold 56% of the capacity ever reported at exactly zero, and one state holds 53% of the zero-or-unreported capacity outside RTO footprints. Read every utility-level result with that in mind; the tests pin the influential cases by name so they stay visible.
- Aggregates hide dispersion. The between-sector spread averages **11.0%** of utilization and the regional class-mix floor spans about 7.6 points, both floors on the real spread rather than measures of it. FERC's regional cut carries potential peak savings but not actual, so regional utilization itself is still not observable. A national 39.2% remains consistent with every utility near 0.39 and with half the fleet at zero. This is roadmap item 1.
- No event-level dispatch data exists in public form, which is what makes track 1's identification problem unfixable from this data rather than merely unsolved.
- Curtailment is a proxy. Real curtailed MWh live on ISO portals.
- The cost comparison cannot be closed on either basis, because **demand response costs are not netted of avoided energy purchases** and PJM's peaker is published both gross and net. Fixing it needs an avoided-energy estimate for demand response that EIA does not collect.
- Storage as a comparator is still an assumption, swept, not sourced.

## What is blocked

Stated once, here.

**Blocked:** eia.gov and api.eia.gov, PJM Data Miner, api.pjm.com and
caiso.com, all refusing connections from the environment this was built in,
re-tested on 2026-10-14. The mirrors that would supply more EIA-861 years are
blocked too: PUDL's Zenodo archive and its public S3 bucket, and the PUDL data
viewer, which serves CSV only after sign-in.

**What that costs:** EIA-861 detailed files outside 2016 to 2018, which would
lengthen the persistence test; hourly PJM prices, which would measure the
avoided-energy value the cost comparison turns on instead of bounding it; and
observed curtailment, which track 4 replaces with a stated proxy.

**What was tried:** direct fetches; search engines, which reached the PJM and
FERC PDFs, the market monitor reports and the ACEEE note; and a search for the
EIA file names, which found the 2016 to 2018 files vendored inside an unrelated
public repository. Asking what else that repository held found every other
EIA-861 file for the same three years, which is where track 10 comes from. That
route is the one most likely to find more years.

**What would unblock it:** network access to any of the four hosts, or the same
files vendored anywhere reachable.

**Reachable but deliberately unused:** none. Every source that could be reached
and bore on a question is used.

## Independence

This is independent personal research by Andrew Morrissey
([ORCID 0009-0004-8758-2687](https://orcid.org/0009-0004-8758-2687)). This is
independent personal work, done on my own time. It is not connected to my
employer and uses no employer data, information or resources. Results for every
zone, the PL zone included, come from PJM's published planning parameters. Every input is a public source, listed
with its retrieval date in [DATA.md](DATA.md): EIA-861 aggregates published in
the Electric Power Annual, FERC's annual demand response assessment, PJM's
published RPM planning parameters and market monitor reports, an ACEEE research
note and its appendix, and CarbonCast hourly generation. No non-public,
confidential or employer data is used anywhere in this repository or its history.

## License

Apache-2.0, see [LICENSE](LICENSE). Third-party data keeps its own licence, all
recorded in [NOTICE](NOTICE).
