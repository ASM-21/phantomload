# Academic positioning

Where this repository sits in the literature, what it adds, and where it could
be submitted. Every work named here is already cited in
[PRIOR_WORK.md](../PRIOR_WORK.md), which carries the details; nothing below adds
a citation that file does not hold.

## Closest literature

- **The same measurement, published first.** Nadel's 2017 ACEEE analysis of the
  2015 EIA-861 utility file reported the same ratio from the same series, named
  the uncalled-versus-absent problem, proposed the mechanism that utilities long
  on capacity call less, and flagged reports of savings above peak demand. The
  headline ratio here is a reproduction of that work, not a discovery
  ([FINDINGS section 1](../FINDINGS.md#1-what-share-of-enrolled-capacity-actually-shows-up-and-can-we-tell-why)).
- **Demand response impact evaluations.** Newsham and Bowker's review of air
  conditioner control, the SDG&E Summer Saver 2011 evaluation, CenterPoint's
  2025 evaluation and Newsham and colleagues on Ontario Peaksaver supply
  per-device impacts. They count devices where EIA counts customers, which is
  why section 3 leans on the form's own direct load control count.
- **Resource adequacy accreditation.** A 2026 arXiv survey of distributed
  resources in resource adequacy describes supply accredited by ELCC and demand
  accredited against a counterfactual baseline; Commissioner Clements' 2023
  concurrence on SPP's ELCC proposal makes the accreditation-basis argument for
  demand response; E3's October 2025 white paper gives SPP demand response ELCC
  values; Brattle's 2021 net CONE for energy efficiency is the closest netting
  precedent. Section 9 sits inside this conversation rather than ahead of it.
- **Rare-event statistics.** Hanley and Lippman-Hand's 1983 rule of three, with
  Eypasch and colleagues (1995) and Tuyl (2009); Kish's design effect for the
  persistence correction; Wilson and Zachary, and Dent and Zachary, on
  autocorrelated loss-of-load estimation.
- **Robustness practice.** Specification curves (Simonsohn, Simmons and Nelson,
  2020), multiverse analysis (Steegen and colleagues, 2016) and
  leave-one-cluster-out diagnostics (MacKinnon, Nielsen and Webb,
  arXiv:2205.03285).
- **The primary record.** The Form EIA-861 instructions, archived by the Public
  Utility Data Liberation project, which define the delivered figure at the
  annual system peak hour.

## What this repository adds

Each item is stated in PRIOR_WORK's own form, "no prior published treatment
located", which reports a search rather than a fact about the world.

1. **A utility-level decomposition of the EIA gap** into partial delivery,
   blanks and exact zeros, with the zero mass classified case by case, including
   how little of it the data can identify
   ([sections 1](../FINDINGS.md#the-full-population-three-years-and-what-persistence-can-and-cannot-decide)
   and [11](../FINDINGS.md#11-what-produces-each-part-of-the-gap)).
2. **The accounting-basis enumeration.** Demand response priced against PJM's
   published cost of new entry across netting, accreditation and dispatch basis,
   with the correction that dispatch utilization is not an accreditation factor
   ([section 9](../FINDINGS.md#9-capstone-under-which-accounting-conventions-is-demand-response-cheap-capacity)).
3. **Reports checked against the form's own definition**, using other schedules
   of the same filing: potential above the peak-hour load, actual copied from
   potential, and timing tests against each utility's own peak
   ([section 12](../FINDINGS.md#12-what-does-the-delivered-figure-measure-and-do-the-reports-follow-it)).
   These are administrative data quality results as much as energy results.
4. **An application, not a new statistic:** the rule of three, with a
   persistence correction, as the identification bound for demand response
   reserves.
5. **A timing asymmetry** from hourly generation: the standard call window finds
   scarcity and misses oversupply
   ([section 4](../FINDINGS.md#4-could-existing-demand-response-absorb-curtailed-renewables)).
6. **A reproducibility apparatus.** Every quoted figure is recomputed and
   matched against the prose, modeled results are barred from the citable files,
   and withdrawn claims stay on the record
   ([FALSIFICATION.md](../FALSIFICATION.md#retractions)).

Beyond the repository, the family map in [CONNECTIONS.md](../CONNECTIONS.md)
places this work beside a companion study of the same federal form's
reliability schedule, which is a natural pairing for a paper on self-reported
utility data.

## Honest limits

- **The literature search reached grey literature and open papers, not
  journals.** Peer-reviewed work on demand-side accreditation is the likeliest
  place for item 2 to turn out not to be new, and survey methodology is the
  likeliest home for vocabulary that item 3 lacks.
- **Short panels.** Utility-level results cover three years, 2016 to 2018;
  identifying a rarely called reserve needs decades.
- **No event data.** Nothing here separates uncalled capacity from capacity that
  would not have delivered, and the largest component, partial delivery, is
  open.
- **Narrow comparators.** Cost results are against PJM alone, the ELCC values
  are borrowed from SPP, and the curtailment measure is a proxy.
- **Retail only.** The retail-to-wholesale overlap is not estimated.
- **Single author, no peer review yet.** The claims guard checks consistency
  between code and prose, not whether the method is right.

## Candidate venues

Chosen by fit; scope is stated only as far as it is well known.

- **The Electricity Journal.** Policy and practice in the electricity sector,
  written for practitioners; fits the reporting and filing implications in
  sections 7, 11 and 12.
- **Utilities Policy.** Economics and regulation of utility sectors; fits the
  accounting-basis comparison in section 9 and the cost questions in section 2.
- **Energy Policy.** Broad energy policy analysis; fits a framing around the
  quality of federal self-reported data and what resource planning should take
  from it.
- **ACEEE Summer Study on Energy Efficiency in Buildings.** ACEEE published the
  closest prior analysis, and its conference is a natural place to extend it to
  the utility-level panel.
- **IEEE Power and Energy Society General Meeting.** A broad power engineering
  conference; fits a short methods paper on the single-hour definition, the
  peak-hour check and the identification bound.
