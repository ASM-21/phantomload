# Practitioner brief

The EIA-861 ratio of actual to potential demand response peak savings measures
how much enrolled capacity was running in one hour a year, the utility's annual
system peak hour, and it cannot by itself tell an uncalled reserve from capacity
that would not have delivered. Whether demand response looks cheap or expensive
against a peaker depends mostly on accounting choices the public record leaves
unaligned, and the two choices that mix nothing both favour demand response.
What decides the economics is when programs are dispatched, which neither the
retail nor the wholesale accounting reports, so the most useful step for most
readers is to ask for event and timing data before acting on the ratio.

Scope: utility-administered retail demand response as reported to EIA. Section
numbers follow [FINDINGS.md](../FINDINGS.md); modeled results are excluded.

## [1. What share of enrolled capacity shows up](../FINDINGS.md#1-what-share-of-enrolled-capacity-actually-shows-up-and-can-we-tell-why)

- **Informs:** commission staff reviewing filings and IRPs; utility program managers.
- **Do differently:** read a low ratio as "not running in the peak hour", not as non-performance. Ask whether the program was called in that hour, before discounting enrolled MW.
- **Limit:** the national 39.2% reproduces ACEEE's 2017 result. Ruling out a one-in-ten-year reserve takes 29 years of quiet, longer than any panel.

## [2. Cost per kW delivered](../FINDINGS.md#2-is-demand-response-expensive-once-you-price-it-per-kw-delivered)

- **Informs:** commission staff; ISO/RTO capacity market designers.
- **Do differently:** show demand response cost on both enrolled and delivered bases beside the peaker's gross and net cost of new entry, and name the pairing a conclusion rests on.
- **Limit:** demand response costs are not netted of avoided energy purchases, and EIA does not collect the figure needed to net them.

## [3. Price-based or control-based residential programs](../FINDINGS.md#3-is-residential-demand-response-mostly-price-based-or-mostly-control-based)

- **Informs:** utility program managers; commission staff on rate design.
- **Do differently:** do not model the residential fleet as mostly price-based. The form's own direct load control count puts at least 45% to 50% of residential enrolment on direct load control.
- **Limit:** the two counts are not always filled on the same basis.

## [4. Absorbing curtailed renewables](../FINDINGS.md#4-could-existing-demand-response-absorb-curtailed-renewables)

- **Informs:** aggregators and program managers designing new products; ISO/RTO designers.
- **Do differently:** do not count summer peak-shaving programs toward absorbing oversupply, which needs added load. Check whether retail programs can be called in winter.
- **Limit:** the curtailment measure is a proxy for oversupply conditions, not a measurement of curtailed MWh. EIA publishes no seasonal availability for retail programs.

## [5. Tariff and program double counting](../FINDINGS.md#5-how-many-customers-are-exposed-to-tariff-and-program-double-counting)

- **Informs:** commission staff reviewing claimed savings; utility program managers.
- **Do differently:** bound the overlap utility by utility, not from national totals: 13% to 33% of residential enrollees in 2018. Where a peak-time rebate reaches nearly every residential customer, assume full overlap.
- **Limit:** these are 2018 bounds, and dynamic pricing enrolment roughly doubled by 2023.

## [6. Overhead](../FINDINGS.md#6-does-poor-utilization-come-bundled-with-heavy-overhead)

- **Informs:** program managers and commission staff reviewing budgets.
- **Do differently:** do not read high non-incentive overhead as a sign of a weak program. Overhead tracks scale: residential carries a far larger overhead share than industrial and also has the highest utilization.
- **Limit:** sector-level data only, pooled across four recurring sectors.

## [7. A second, independent estimate](../FINDINGS.md#7-does-the-dispatch-utilization-survive-a-second-independent-estimate)

- **Informs:** commission staff summing resources in IRPs; ISO/RTO designers; EIA form designers.
- **Do differently:** never add EIA retail totals to RTO registrations; the two must not be added, because the overlap is unpublished. Publish de-duplicated counts.
- **Limit:** an event-based check agreeing on magnitude does not say whether the remainder was uncalled or absent.

## [8. Where the headline is fragile](../FINDINGS.md#8-the-headline-is-fragile-and-the-fragile-part-is-the-interesting-part)

- **Informs:** anyone citing the gap in testimony or a filing.
- **Do differently:** state what share of the shortfall your conclusion assumes is reserve. Against gross cost of new entry none is needed; against net it is a majority.
- **Limit:** the data cannot rule either reading out.

## [9. Under which accounting conventions demand response is cheap](../FINDINGS.md#9-capstone-under-which-accounting-conventions-is-demand-response-cheap-capacity)

- **Informs:** ISO/RTO capacity market designers; commission staff.
- **Do differently:** align netting, accreditation and the dispatch basis on both sides before comparing. Do not use dispatch utilization as an accreditation factor; accredit by ELCC or measured performance, as the field does.
- **Limit:** the ELCC values are SPP and 2025 specific, and the winter four-hour cell still loses narrowly.

## [10. What must be settled first](../FINDINGS.md#10-what-would-have-to-be-settled-before-the-ratio-means-anything)

- **Informs:** EIA form designers; commission staff.
- **Do differently:** ask for respondent-level event counts. It is the one data item that moves all three open questions at once.
- **Limit:** reporting intensity varies 5.5-fold across census divisions after class mix, and genuine program-design differences produce the same signature.

## [11. What produces each part of the gap](../FINDINGS.md#11-what-produces-each-part-of-the-gap)

- **Informs:** EIA form designers; utility filers; commission staff.
- **Do differently:** before comparing a program's number, check whether actual equals potential: among utilities reporting a positive figure, 30% of reports set actual exactly equal to potential. Form designers could ask whether the figure was measured or restated from a contract.
- **Limit:** metering explains only part of the copying, and whether partial delivery responds to system conditions is open.

## [12. What the delivered figure measures](../FINDINGS.md#12-what-does-the-delivered-figure-measure-and-do-the-reports-follow-it)

- **Informs:** EIA form designers; utility filers; commission staff.
- **Do differently:** add an edit check that potential cannot exceed the load in the peak hour (18 utility-years fail it), plus program season flags and a field for how the actual figure was determined.
- **Limit:** the timing tests cannot separate program design from reporting practice.
