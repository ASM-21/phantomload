"""Every number quoted in the prose is recomputed here and matched against the
docs. Exits non-zero on drift.

Why this exists. A retracted or stale claim that lives only in README prose does
not break anything when it stops being true, because no test covers prose. This
script pairs each quoted figure with the code that produces it, so editing the
analysis without editing the text fails the build, and editing the text without
the analysis fails it too.

It also enforces two things prose can quietly lose:

  REQUIRED   caveat sentences that must stay. Deleting the sentence that says
             the comparator cost is unverified, or the one that says phantom
             and reserve are not separable, breaks the build.
  FORBIDDEN  phrasings this repo's evidence does not support: claims of proof,
             claims to have measured dispatch events, universal quantifiers on
             the falsification results.

    python tools/check_claims.py
"""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = ["README.md", "FINDINGS.md", "FALSIFICATION.md", "PRIOR_WORK.md", "MODELED.md",
        "CHECKLIST.md"]
CITABLE = ["README.md", "FINDINGS.md", "FALSIFICATION.md", "PRIOR_WORK.md", "CHECKLIST.md"]
# Files that carry claims in prose without being where figures are pinned. A
# withdrawn reading survived in exactly these places in v0.4.2: the citation
# abstract, the research agenda and the contributor guide. They are scanned for
# retired values, overclaiming and dead links, not matched for pinned figures.
SCANNED = DOCS + ["ROADMAP.md", "METHOD.md", "CONTRIBUTING.md", "DATA.md",
                  "CITATION.cff", "pyproject.toml"]

# Claims whose value depends on a simulation, a swept grid or an assumed central
# parameter. The publication standard refuses to assemble generated results into
# the citable findings, so these may appear in MODELED.md and nowhere else.
MODELED = {
    "t3 implied share band",
    "t3 absolute band",
    "t3 parameterisation cost",
    "t3 infeasible",
    "t3 over central",
    "t3 dlc floor",
    "t3 devices",
    "t5 overcredit",
    "t5 interaction",
    "t5 ratio",
    "t5 exposed mw",
}


def _load_summaries() -> dict:
    sys.path.insert(0, str(ROOT))
    from phantomload import synthesis  # noqa: E402
    from phantomload.tracks import (  # noqa: E402
        t1_utilization,
        t2_cost,
        t3_behavioral,
        t4_curtailment,
        t5_double_count,
        t6_overhead,
        t7_crossval,
        t8_falsification,
        t9_mechanisms,
        t10_reporting,
        t11_cross_schedule,
    )

    return {
        "t1": t1_utilization,
        "t2": t2_cost,
        "t3": t3_behavioral,
        "t4": t4_curtailment,
        "t5": t5_double_count,
        "t6": t6_overhead,
        "t7": t7_crossval,
        "t8": t8_falsification,
        "s1": t1_utilization.national_summary(),
        "sc": t1_utilization.composition_summary(),
        "sr": t1_utilization.regional_summary(),
        "su": t1_utilization.utility_dispersion(),
        "sz": t1_utilization.zero_mass_test(),
        "sup": t1_utilization.utility_panel_summary(),
        "srot": t1_utilization.rotation_summary(),
        "s2": t2_cost.summary(),
        "s3": t3_behavioral.inversion_summary(),
        "s4": t4_curtailment.summary(),
        "s5": t5_double_count.summary(),
        "s6": t6_overhead.summary(),
        "s7": t7_crossval.summary(),
        "s8a": t8_falsification.attack_a(),
        "s8b": t8_falsification.attack_b(),
        "s8c": t8_falsification.attack_c(),
        "s8d": t8_falsification.attack_d(),
        "s9": t9_mechanisms.summary(),
        "s10": t10_reporting.summary(),
        "s11": t11_cross_schedule.summary(),
        "sy": synthesis.summary(),
        "sp": t1_utilization.persistence_summary(),
        "s4r": t4_curtailment.robustness_summary(),
    }


NUMBER_WORDS = {
    1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
    8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen",
    14: "fourteen", 15: "fifteen", 16: "sixteen", 17: "seventeen",
    18: "eighteen", 19: "nineteen", 20: "twenty",
}
STATE_NAMES = {"FL": "Florida", "SC": "South Carolina", "NC": "North Carolina",
               "AZ": "Arizona", "TX": "Texas", "MD": "Maryland", "CA": "California",
               "AR": "Arkansas", "MO": "Missouri", "NE": "Nebraska", "IA": "Iowa"}


def _word(n: int) -> str:
    """Counts the prose spells out. A count outside the table fails loudly
    rather than quietly matching a numeral somewhere else in the docs."""
    return NUMBER_WORDS[int(n)]


def build_claims(m: dict) -> list[tuple[str, str]]:
    """(label, exact string that must appear somewhere in the docs)."""
    s1, s2, s3, s4 = m["s1"], m["s2"], m["s3"], m["s4"]
    sc, sr, sy, sp, s4r = m["sc"], m["sr"], m["sy"], m["sp"], m["s4r"]
    su, sz, sup = m["su"], m["sz"], m["sup"]
    s5, s6, s7 = m["s5"], m["s6"], m["s7"]
    s8a, s8b, s8c, s8d = m["s8a"], m["s8b"], m["s8c"], m["s8d"]
    s9 = m["s9"]
    s10 = m["s10"]
    s11 = m["s11"]
    c11, h11, g11 = s11["coverage"], s11["h1_copy_vs_identical_pair"], s11["h2_any_vs_any"]
    r11 = s11["robustness"]
    sr2 = m["srot"]
    t1 = m["t1"]
    return [
        ("t1 mean utilization", f"{s1['mean_utilization']:.1%}"),
        ("t1 shortfall share", f"{s1['shortfall_share_mean']:.1%}"),
        ("checklist shortfall",
         f"about {s1['shortfall_share_mean']:.0%} of enrolled capacity"),
        ("checklist realised", f"roughly {s1['mean_utilization']:.0%} realised"),
        ("checklist basis gap", f"factor of about {s2['basis_gap_ratio']:.1f}"),
        ("t1 headline rounded",
         f"the {s1['shortfall_share_mean']:.0%} of US demand response capacity"),
        ("t1 panel", f"{s1['first_year']} to {s1['last_year']}"),
        ("t1 utilization range",
         f"{s1['min_utilization']:.1%} in {s1['min_year']} to "
         f"{s1['max_utilization']:.1%} in {s1['max_year']}"),
        ("t1 trend r2", f"r2 {s1['trend_r2']:.2f}"),
        ("t1 max identifiable T",
         f"{t1.max_identifiable_return_period(t1.PANEL_YEARS):.1f} years"),
        ("t1 min window T=10", f"{t1.min_window(10)} years of quiet"),
        ("t1 composition change",
         f"{sc['national_change'] * 100:.1f} points"),
        ("t1 within share", f"{sc['within_share_of_change']:.0%} of it"),
        ("t1 frozen mix",
         f"{sc['frozen_mix_end']:.1%} instead of {sc['actual_end']:.1%}"),
        ("t1 commercial slide",
         f"commercial, which fell from {sc['start_year']}'s 49.7% to 33.4%"),
        ("t1 dispersion floor", f"{sc['sector_spread_mean']:.1%}"),
        ("t1 utility zeros",
         f"{sz['zero_mass_utilities']} of {su['utilities_with_actual']}"),
        ("t1 utility zero share",
         f"{su['zero_or_missing_share_of_national']:.1%} of national enrolled capacity"),
        ("t1 utility median",
         f"median {su['median_utilization']:.0%}"),
        ("t1 largest zero",
         f"{su['largest_zero_utility']} reported {su['largest_zero_mw']:,.0f} MW"),
        ("t1 panel exact zero",
         f"{sup['exact_zero_share_min']:.1%} to {sup['exact_zero_share_max']:.1%} of enrolled"),
        ("t1 panel not reported",
         f"{sup['not_reported_share_min']:.1%} to {sup['not_reported_share_max']:.1%}"),
        ("t1 panel rotation",
         f"{sup['persist_rotating_share_of_ever_zero_mw']:.0%} of the capacity"),
        ("t1 panel every year",
         f"{sup['persist_zero_every_year']} of {sup['persist_utilities_reporting_every_year']}"),
        ("synthesis sweep majority",
         f"{sy['sweep_share_of_configurations_where_dr_wins_majority']:.1%} of "
         f"{sy['sweep_configurations']} configurations"),
        ("t9 outside vs inside",
         f"{s9['ws_zero_or_unreported_outside_rto']:.0%} outside RTO footprints "
         f"against {s9['ws_zero_or_unreported_inside_rto']:.0%} inside"),
        ("t9 common shock",
         f"{s9['cs_share_explained_by_common_shocks']:.1%} of year-to-year variation"),
        ("t9 p value", f"p = {s9['cs_p_value']:.2f}"),
        ("t9 detectable", f"shock of SD {s9['cs_smallest_reliably_detected_sd']:.2f}"),
        ("t9 size bands raw",
         f"from {s9['size_smallest_quarter_median']:.0%} of potential in the smallest "
         f"quarter of programs to {s9['size_largest_quarter_median']:.0%} in the largest"),
        ("t9 size share",
         f"{s9['size_largest_quarter_share_of_capacity']:.0%} of enrolled capacity"),
        ("t9 exact share",
         f"{s9['exact_share_of_positive_reports']:.0%} of reports set actual exactly "
         "equal to potential"),
        ("t9 exact small", f"{s9['exact_smallest_quarter_share']:.0%} of the smallest"),
        ("t9 exact every year",
         f"{s9['exact_exact_every_year']} utilities do it in every year"),
        ("t9 measured rho", f"rho {s9['sizem_rho']:.2f}"),
        ("t9 measured median",
         f"{s9['sizem_median_utility_measured']:.0%} excluding those reports"),
        ("t9 class measured",
         f"no within-class correlation larger than "
         f"{s9['cls_measured_rho_max_abs']:.2f} in magnitude"),
        ("t9 spec significant",
         f"{s9['spec_significant']} of {s9['spec_specifications']}"),
        ("t9 spec range",
         f"p ranging from {s9['spec_p_min']:.4f} to {s9['spec_p_max']:.2f}"),
        ("t9 partial share",
         f"{s9['partial_share_of_gap_min']:.0%} to {s9['partial_share_of_gap_max']:.0%} of the gap"),
        ("t1 regional floor",
         f"{sr['mix_floor_min']:.1%} in the {sr['mix_floor_min_division']} to "
         f"{sr['mix_floor_max']:.1%} in {sr['mix_floor_max_division']}"),
        ("t1 persistence",
         f"{sp['min_window_at_max_persistence']} years at persistence "
         f"{sp['persistence_max_tested']:.1f}"),
        ("t1 persistence multiplier",
         f"{sp['window_multiplier_at_max_persistence']:.1f}x longer"),
        ("t2 netting gap",
         f"${s2['netting_gap_to_net_cone_per_kw_yr']:.2f} per kW-year"),
        ("t2 netting price needed",
         f"${s2['netting_energy_price_needed_at_high_hours']:.2f} per kWh"),
        ("t2 price multiple",
         f"{s2['netting_price_multiple_needed_vs_annual_avg']:.1f}x the annual "
         "load-weighted average"),
        ("t2 credit at average",
         f"{s2['netting_credit_at_annual_avg_covers_share_of_gap']:.1%} of the gap"),
        ("synthesis elcc central",
         f"about {sy['elcc_dr_elcc_central']:.0%} in summer"),
        ("synthesis elcc cost",
         f"${sy['elcc_dr_cost_per_accredited_kw_central']:.2f} per accredited kW"),
        ("synthesis elcc factor",
         f"a factor of {sy['elcc_accreditation_choice_moves_cost_by']:.2f}"),
        ("synthesis elcc cells",
         f"{sy['elcc_dr_wins_cells']} of {sy['elcc_cells']} cells"),
        ("synthesis multiple",
         f"{sy['breakeven_multiple_of_annual_avg_needed']:.1f}x"),
        ("t2 xcheck multiple",
         f"{s2['xcheck_implied_event_hour_price_multiple']:.1f} times an average hour"),
        ("t2 xcheck shortfall",
         f"a factor of {s2['xcheck_shortfall_factor']:.1f}"),
        ("t3 devices",
         f"about {s3['denom_devices_per_customer_at_central']:.1f} controlled devices"),
        ("t3 benchmark",
         f"reports {s3['denom_observed_kw_per_customer']:.2f}"),
        ("t1 design effect",
         f"design effect of {sp['design_effect_at_max_persistence']:.1f}"),
        ("t2 netting share clears",
         f"{s2['netting_share_of_grid_that_clears']:.0%} of that grid"),
        ("t4 robustness",
         f"{s4r['combinations_tested']} combinations"),
        ("t4 max lift", f"max lift {s4r['max_lift_across_all']:.2f}"),
        ("t4 scarcity lift",
         f"{s4['target_scarcity_lift_min']:.0f}x to "
         f"{s4['target_scarcity_lift_max']:.0f}x"),
        ("t4 targeting asymmetry",
         f"{s4['target_targeting_asymmetry']:.0f}-fold"),
        ("t4 share inside",
         f"{s4['target_share_inside_window_at_94_min']:.0%} to "
         f"{s4['target_share_inside_window_at_94_max']:.0%}"),
        ("t4 rule scoping",
         f"since the {s4['target_rules_year_round_required_from']}"),
        ("t4 products retired",
         f"{s4['target_rules_summer_products_retired']} summer-only products"),
        ("t4 winter shoulder",
         f"{s4['target_winter_peak_share_max']:.0%} of its annual maximum in "
         f"{s4['target_winter_peak_share_max_region']}"),
        ("t4 winter",
         f"{s4['target_winter_hours_erco_top200']} of ERCOT's top 200"),
        ("synthesis cells",
         f"{sy['dr_wins_cells']} of {sy['cells']}"),
        ("synthesis consistent",
         f"{sy['dr_wins_among_consistent']} of "
         f"{sy['internally_consistent_cells']} internally consistent"),
        ("synthesis accreditation",
         f"{sy['accreditation_factor']:.1%}"),
        ("synthesis breakeven",
         f"${sy['breakeven_breakeven_price_at_high_hours']:.2f} per kWh"),
        ("t1 regional concentration",
         f"{sr['top3_share']:.1%} of enrolled capacity"),
        ("t5 dynamic pricing customers",
         f"{s5['exposure_dynamic_pricing_customers']:,.0f}"),
        ("t5 overlap bounds",
         f"{s5['exposure_overlap_lower_share_of_dr']:.1%} and 100%"),
        ("t5 exposed mw",
         f"{s5['mw_double_counted_mw_low']:.0f} and {s5['mw_double_counted_mw_high']:.0f} MW"),
        ("t5 top exposure",
         f"{s5['highest_exposure_division']} at "
         f"{s5['highest_exposure_ratio']:.2f}"),
        ("t7 wholesale mw", f"{s7['wholesale_registered_mw_2024']:,.0f} MW"),
        ("t7 wholesale over retail", f"{s7['wholesale_over_retail_2023']:.2f}x"),
        ("t7 pjm utilization", f"{s7['pjm_utilization_at_least']:.1%}"),
        ("t7 enforcement",
         f"${s7['enforcement_total_penalties_usd'] / 1e6:.1f}M in civil penalties"),
        ("t2 enrolled cost", f"${s2['cost_per_kw_enrolled']:.2f}"),
        ("t2 delivered cost", f"${s2['cost_per_kw_delivered']:.2f}"),
        ("t2 basis gap", f"{s2['basis_gap_ratio']:.2f}x"),
        ("t2 disagree share",
         f"{s2['share_of_swept_comparators_where_framings_disagree']:.0%}"),
        ("t2 pjm gross", f"${s2['rto_gross_cone_per_kw_yr']:.2f}"),
        ("t2 pjm net", f"${s2['rto_net_cone_per_kw_yr']:.2f}"),
        ("t2 eas share", f"{s2['rto_eas_share_of_gross']:.1%}"),
        ("t2 breakeven vs gross",
         f"{s2['breakeven_utilization_vs_rto_gross']:.1%} to clear gross CONE"),
        ("t2 breakeven vs net",
         f"{s2['breakeven_utilization_vs_rto_net']:.1%} to clear net CONE"),
        ("t2 lda sweep",
         f"{s2['ldas_where_dr_beats_net_cone']} of {s2['ldas_modelled']}"),
        ("t2 pl net", f"${s2['pl_net_cone_per_kw_yr']:.2f}"),
        ("t2 dearer than gross",
         f"{s2['sectors_dearer_than_gross_cone_on_delivered'][0]} demand response "
         "costs more per delivered kW than building the peaker"),
        ("t2 basis spreads",
         f"{s2['dr_basis_spread_ratio']:.2f}x against {s2['cone_basis_spread_ratio']:.2f}x"),
        ("t2 years clearing gross",
         f"{s2['years_clearing_gross_cone']} of {s2['years_total']}"),
        ("t8d spread", f"{s8d['mix_adjusted_intensity_spread']:.1f}-fold"),
        ("t8d divisions",
         f"{s8d['least_intense_division']} to the {s8d['most_intense_division']}"),
        ("t8d persistence",
         f"{s8d['divisions_stable_year_over_year']} of "
         f"{s8d['divisions_tested_for_stability']} divisions"),
        ("t8d discontinuity",
         f"{s8d['largest_discontinuity_division']} lost "
         f"{abs(s8d['largest_discontinuity_customer_change']):.1%} of its enrolled "
         f"customers in one year while its reported capacity rose "
         f"{s8d['largest_discontinuity_mw_change']:.1%}"),
        ("t8d mw weighted",
         f"{s8d['share_of_mw_within_25pct_of_norm']:.0%} of enrolled MW"),
        ("t8d restated",
         f"{s8d['reported_utilization']:.1%} to {s8d['utilization_at_least_intense_standard']:.1%}"),
        ("t8c gross", f"{s8c['reserve_share_needed_at_gross_cone']:.1%}"),
        ("t8c net", f"{s8c['reserve_share_needed_at_net_cone']:.1%}"),
        ("t2 cheapest flip",
         f"{s2['cheapest_sector_enrolled']} on the enrolled basis and "
         f"{s2['cheapest_sector_delivered']} on the delivered basis"),
        ("t3 observed kw/customer", f"{s3['observed_kw_per_customer_latest']:.2f} kW"),
        ("t3 parameterisation cost",
         f"{s3['param_width_reduction']:.0%} narrower"),
        ("t3 absolute band",
         f"{s3['param_absolute_p05']:.2f} to {s3['param_absolute_p95']:.2f}"),
        ("t3 infeasible",
         f"{s3['infeas_share_of_draws_infeasible']:.0%} of parameter draws"),
        ("t3 over central",
         f"{s3['infeas_observed_over_central_pure_dlc']:.2f}x what a fully "
         "controlled fleet delivers"),
        ("t3 dlc floor",
         f"at least {s3['infeas_min_implied_share']:.0%}"),
        ("t3 tou bound",
         f"{s3['bound_observed_over_tou_min']:.1f}x to "
         f"{s3['bound_observed_over_tou_max']:.1f}x"),
        ("t3 implied share band",
         f"{s3['implied_dlc_share_p05']:.2f} to {s3['implied_dlc_share_p95']:.2f}"),
        ("t4 lifts",
         f"CISO {s4['lift_ciso']:.2f}, PJM {s4['lift_pjm']:.2f}, ERCO "
         f"{s4['lift_erco']:.2f}"),
        ("t4 best window lift", f"{s4['best_window_lift']:.2f}x"),
        ("t4 ciso risk hour", f"hour {s4['ciso_peak_risk_hour_local']}"),
        ("t5 overcredit",
         f"{s5['central_overcredit_share']:.0%} more than its marginal contribution"),
        ("t5 interaction", f"{s5['central_interaction_share']:.1%} of the claim"),
        ("t5 ratio", f"factor of {s5['overcredit_over_interaction_median']:.1f}x"),
        ("t6 residential overhead", f"{s6['highest_overhead_share']:.1%}"),
        ("t6 industrial overhead", f"{s6['lowest_overhead_share']:.1%}"),
        ("t6 overhead spread", f"{s6['overhead_per_kw_delivered_spread']:.1f}x"),
        ("t6 pooled r", f"r = +{s6['pooled_r']:.2f}"),
        ("t7 energy break", f"{s7['energy_change_at_break']:.1%}"),
        ("t7 peak break", f"{s7['actual_peak_change_at_break']:.1%}"),
        ("t7 implied hours split",
         f"{s7['residential_implied_hours_2022']:.0f} hours for residential and "
         f"{s7['industrial_implied_hours_2022']:.0f} for industrial"),
        ("t8a best year", f"{s8a['best_year_over_full_panel']:.1%}"),
        ("t8b delivered", f"${s8b['dr_cost_per_kw_delivered']:.2f}"),
        # --- v0.4.3: the rotation statistic, varied and then read case by case
        ("t1 rotation grid",
         f"majority in {sr2['grid_capacity_above_half']} of "
         f"{sr2['grid_capacity_specifications']} capacity-weighted specifications"),
        ("t1 rotation specs", f"gives {sr2['grid_specifications']} specifications"),
        ("t1 rotation range",
         f"runs from {sr2['grid_capacity_min']:.0%} to {sr2['grid_capacity_max']:.0%}"),
        ("t1 rotation count",
         f"majority in {sr2['grid_count_above_half']} of {sr2['grid_count_specifications']}"),
        ("t1 rotation failures",
         f"The {_word(sr2['grid_capacity_specifications'] - sr2['grid_capacity_above_half'])} "
         "capacity-weighted failures"),
        ("t1 rotation coverage",
         f"sees {sr2['grid_published_zero_mw_coverage']:.0%} of the capacity reported at zero"),
        ("t1 rotation utilities", f"with {sr2['comp_utilities']} utilities behind it"),
        ("t1 rotation measured",
         f"{sr2['comp_measured']:.0%} of the capacity ever reported at exactly zero"),
        ("t1 rotation persistent", f"stayed at zero ({sr2['comp_zero_every_year']:.0%})"),
        ("t1 rotation unmeasured",
         f"availability ({sr2['comp_rotating_not_measured']:.0%})"),
        ("t1 rotation top three", f"hold {sr2['comp_top3_share']:.0%} of the capacity"),
        ("t1 rotation row measured",
         f"in another year | {sr2['comp_measured']:.0%} |"),
        ("t1 rotation row persistent",
         f"Zero in every year | {sr2['comp_zero_every_year']:.0%} |"),
        ("t1 rotation row resized",
         f"moved more than threefold | {sr2['comp_resized']:.0%} |"),
        ("t1 rotation row near copy",
         f"within 1% of enrolled capacity | {sr2['comp_near_copy']:.0%} |"),
        ("t1 rotation row near zero",
         f"below 5% of potential | {sr2['comp_near_zero']:.0%} |"),
        ("t1 rotation if near copy real",
         f"raises the measured share to {sr2['comp_measured_if_near_copies_are_real']:.0%}"),
        ("t1 rotation resized case",
         f"reported {sr2['comp_largest_resized_potentials'][0]:,.0f} MW of potential and "
         f"nothing delivered in {sr2['comp_largest_resized_first_year']}"),
        ("t1 rotation resized later",
         f"then {sr2['comp_largest_resized_potentials'][1]:,.0f} MW and "
         f"{sr2['comp_largest_resized_potentials'][2]:,.0f} MW of potential"),
        ("t1 rotation near copy case",
         f"reported {sr2['comp_near_copy_actual']:.1f} MW delivered against "
         f"{sr2['comp_near_copy_potential']:.1f} MW enrolled in {sr2['comp_near_copy_year']}"),
        ("t1 rotation near zero range",
         f"run from {sr2['comp_near_zero_min']:.1%} to {sr2['comp_near_zero_max']:.1%} of"),
        ("t1 rotation near-zero rule",
         f"{sr2['comp5_measured']:.0%} of that broader zero mass"),
        ("t1 rotation near-zero leader",
         f"{sr2['comp5_largest_measured'].removesuffix(' Co')} alone is "
         f"{sr2['comp5_largest_measured_share']:.0%} of it"),
        ("t1 rotation follow pooled",
         f"{sr2['follow_zero_delivery_pooled']:.0%} of its potential"),
        ("t1 rotation follow baseline",
         f"against {sr2['follow_measured_delivery_pooled']:.0%} for capacity that"),
        ("t1 rotation follow first",
         f"delivered {sr2['follow_zero_delivery_first']:.1%} of its potential in "
         f"{sr2['follow_first_year']}"),
        ("t1 rotation follow last",
         f"delivered {sr2['follow_zero_delivery_last']:.0%} in {sr2['follow_last_year']}, "
         f"but {sr2['follow_zero_last_largest_state_share']:.0%} of that came from "
         f"{_word(sr2['follow_zero_last_largest_state_utilities'])} "
         f"{STATE_NAMES[sr2['follow_zero_last_largest_state']]} utilities"),
        ("t1 rotation follow reported again",
         f"Between {1 - sr2['follow_zero_next_unreported_max']:.0%} and "
         f"{1 - sr2['follow_zero_next_unreported_min']:.0%} of it did report again"),
        ("t1 rotation follow without",
         f"without that one report it is "
         f"{sr2['follow_zero_delivery_last_without_largest']:.0%}"),
        # --- v0.4.3: the footprint comparison, varied and jackknifed by state
        ("t9 footprint grid",
         f"higher in {s9['fp_outside_higher']} of {s9['fp_specifications']}"),
        ("t9 footprint jackknife",
         f"whichever single state is dropped in "
         f"{s9['fp_outside_higher_with_any_one_state_dropped']} of {s9['fp_specifications']}"),
        ("t9 footprint state share",
         f"{s9['fp_state_share_of_outside_flagged']:.0%} of the zero-or-unreported capacity"),
        ("t9 footprint state capacity",
         f"{s9['fp_state_share_of_outside_capacity']:.0%} of the capacity outside RTO footprints"),
        ("t9 footprint without",
         f"{s9['fp_without_state_combined_outside']:.0%} outside and "
         f"{s9['fp_without_state_combined_inside']:.0%} inside"),
        ("t9 footprint without table",
         f"{s9['fp_without_state_combined_outside']:.0%} against "
         f"{s9['fp_without_state_combined_inside']:.0%} without "
         f"{STATE_NAMES[s9['fp_most_influential_state']]}"),
        ("t9 footprint exact without",
         f"({s9['fp_without_state_exact_outside']:.0%} against "
         f"{s9['fp_without_state_exact_inside']:.0%})"),
        ("t9 footprint unreported without",
         f"({s9['fp_without_state_unreported_inside']:.0%} against "
         f"{s9['fp_without_state_unreported_outside']:.0%})"),
        ("t9 footprint single years",
         f"in {s9['fp_exact_zero_years_inside_at_least_as_high']} of 3 years"),
        ("t9 footprint utilities",
         f"{_word(s9['fp_state_flagged_every_year'])} utilities that reported zero or "
         "nothing in every year"),
        ("t9 footprint switchers",
         f"All {_word(s9['fp_state_zero_blank_switchers'])} of those"),
        # --- v0.4.3: the winter accreditation cell, at the published value
        ("synthesis winter margin", f"by {sy['elcc_worst_margin']:.1%}"),
        ("synthesis winter elcc", f"an ELCC of {sy['elcc_worst_elcc_to_win']:.0%}"),
        ("synthesis winter superseded",
         f"by {sy['elcc_worst_margin']:.1%} instead of "
         f"{sy['elcc_worst_margin_at_superseded_value']:.0%}"),
        # --- track 11: the same respondents on the reliability schedule
        ("t11 coverage",
         f"Of {c11['dr_utility_state_years']} utility-state-years with positive potential, "
         f"{c11['with_reliability_filing']} also filed a\nreliability report, holding "
         f"{c11['potential_mw_share_with_reliability_filing']:.1%} of enrolled potential"),
        ("t11 sample",
         f"In the {c11['in_sample']} usable rows\nfrom {h11['utilities']} utilities"),
        ("t11 rates",
         f"an identical pair appears in {h11['y_rate_given_x']:.1%} of copied reports and\n"
         f"{h11['y_rate_given_not_x']:.1%} of the rest"),
        ("t11 h1 odds ratio", f"is **{h11['mh_odds_ratio']:.2f}**, with a 95% interval of "
         f"{h11['ci95_cluster_bootstrap'][0]:.2f} to {h11['ci95_cluster_bootstrap'][1]:.2f}"),
        ("t11 by year",
         "(" + ", ".join(f"{r11['by_year'][y]['mh_odds_ratio']:.2f}" for y in ("2016", "2017"))
         + f" and {r11['by_year']['2018']['mh_odds_ratio']:.2f})"),
        ("t11 h2", f"odds\nratio {g11['mh_odds_ratio']:.2f}, interval "
         f"{g11['ci95_cluster_bootstrap'][0]:.2f} to {g11['ci95_cluster_bootstrap'][1]:.2f}"),
        # --- v0.5.0: what the delivered figure measures, and the rest of the form
        ("t10 definition",
         s10["def_actual"].split(" and is ")[1].rstrip(".")),
        ("t10 peak impossible",
         f"{s10['pk_exceeds_gross_peak_utility_years']} utility-years** from "
         f"{s10['pk_exceeds_gross_peak_utilities']} utilities"),
        ("t10 peak impossible share",
         f"{s10['pk_exceeds_gross_peak_share_of_checkable_potential']:.1%} of the capacity"),
        ("t10 peak largest",
         f"{s10['pk_largest_impossible_potential_mw']:.1f} MW of potential against a peak "
         f"hour load of {s10['pk_largest_impossible_gross_peak_mw']:.1f} MW"),
        ("t10 peak utilization",
         f"Their utilization is {s10['pk_exceeds_gross_peak_utilization']:.0%} against "
         f"{s10['pk_exceeds_gross_peak_rest_utilization']:.0%}"),
        ("t10 peak national",
         f"potential is {s10['pk_potential_over_peak_capacity_weighted']:.1%} of the peak"),
        ("t10 peak over half",
         f"{s10['pk_over_half_gross_peak_utility_years']} utility-years report potential above "
         f"half the load in the peak hour, "
         f"{s10['pk_over_half_gross_peak_share_of_checkable_potential']:.1%}"),
        ("t10 peak effect",
         f"by {s10['pk_exceeds_gross_peak_national_effect_points_min']:.1f} to "
         f"{s10['pk_exceeds_gross_peak_national_effect_points_max']:.1f} points"),
        ("t10 peak checkable",
         f"Of {s10['pk_utility_years_checkable']} utility-years where it can be run"),
        ("t10 timing size detectable",
         f"{s10['tm_size_smallest_reliably_detected_slope'] * 100:.0f} points of utilization "
         "per percent of peak"),
        ("t10 timing size utilities",
         f"the {s10['tm_size_utilities']} utilities whose demand response"),
        ("t10 timing size coverage",
         f"hold {s10['tm_size_share_of_timing_panel_capacity']:.0%} of the capacity in the panel"),
        ("t10 timing size result",
         f"slope zero, p = {s10['tm_size_p_value']:.2f}"),
        ("t10 timing size power",
         f"1 point, {s10['tm_size_power_at_1pt_per_pct']:.0%} of the time"),
        ("t10 timing size constant",
         f"{s10['tm_size_share_reporting_identical_utilization']:.0%} of them report the same "
         "utilization every year"),
        ("t10 timing panel",
         f"on the {s10['tm_panel_utilities']} utilities with a complete figure"),
        ("t10 timing event treated",
         f"{s10['tm_event_published_treated']} utilities pushed to new winter peaks"),
        ("t10 timing event result",
         f"{s10['tm_event_published_difference'] * 100:.0f} points, "
         f"p = {s10['tm_event_published_p']:.2f}; none of "
         f"{_word(s10['tm_event_specifications'])} specifications significant"
         if s10["tm_event_significant_any"] == 0 else "event test now significant"),
        ("t10 timing event power",
         f"a 20-point rise, {s10['tm_event_power_at_20_points']:.0%} of the time"),
        ("t10 timing season result",
         f"no difference, p = {s10['tm_season_p_value']:.2f}"),
        ("t10 timing season power",
         f"in winter, {s10['tm_season_power_if_50pct_lost']:.0%} of the time"),
        ("t10 santee rise",
         f"{s10['tm_santee_peak_2018_over_prior_max']:.1%} above its earlier maximum"),
        ("t10 santee peaks",
         f"{s10['tm_santee_winter_peak_2018']:,.0f} MW against "
         f"{s10['tm_santee_summer_peak_2018']:,.0f} MW in summer"),
        ("t10 santee report",
         f"{s10['tm_santee_actual_2018']:.1f} MW of {s10['tm_santee_potential_2018']:.1f} MW"),
        ("t10 blank zero elsewhere",
         f"{s10['un_blank_with_zero_elsewhere_share']:.0%} of the capacity ever left blank"),
        ("t10 blank short form",
         f"at least {s10['un_short_form_filers_min']:,} utilities a year"),
        ("t10 blank never positive",
         f"never anything positive | {s10['un_blank_and_zero_never_positive_share']:.0%}"),
        ("t10 blank positive",
         f"positive figure in another year | {s10['un_blank_and_positive_share']:.0%}"),
        ("t10 blank every year",
         f"blank in every year it reported | {s10['un_blank_every_year_share']:.0%}"),
        ("t10 blank switchers",
         f"{s10['un_zero_blank_switcher_keys']} utility-state units switch"),
        ("t10 copy rates",
         f"{s10['cp_copy_rate_ami_under 10%']:.0%} against "
         f"{s10['cp_copy_rate_ami_90% or more']:.0%}"),
        ("t10 copy within size",
         f"{s10['cp_no_ami_minus_full_ami_within_size'] * 100:.0f} points within programs of "
         f"the same size quarter (p = {s10['cp_p_value']:.3f})"),
        ("t5 utility level residential",
         f"{s5['ul_residential_utility_state_lower']:.0%} to "
         f"{s5['ul_residential_utility_state_upper']:.0%}"),
        ("t5 utility level state",
         f"{s5['ul_residential_state_upper']:.0%} allowing overlap across utilities"),
        ("t5 utility level table nation",
         f"From national totals | {s5['ul_residential_nation_lower']:.0%} | "
         f"{s5['ul_residential_nation_upper']:.0%}"),
        ("t5 utility level table state",
         f"within a state | {s5['ul_residential_state_lower']:.0%} | "
         f"{s5['ul_residential_state_upper']:.0%}"),
        ("t5 utility level table utility",
         f"same utility | {s5['ul_residential_utility_state_lower']:.0%} | "
         f"{s5['ul_residential_utility_state_upper']:.0%}"),
        ("t5 utility level independence",
         f"national independence figure was {s5['ul_residential_independent_nationally']:.0%}"),
        ("t3 measured mix floor",
         f"{s3['mix_floor_min']:.0%} to {s3['mix_floor_max']:.0%}"),
        ("t3 measured mix ceiling",
         f"{s3['mix_ceiling_min']:.0%} to {s3['mix_ceiling_max']:.0%}"),
        ("t3 measured mix bracket",
         f"at {s3['mix_floor_min']:.0%} to {s3['mix_ceiling_max']:.0%} of residential"),
        ("t3 measured mix kw",
         f"{s3['mix_kw_mostly_dlc']:.2f} kW"),
        ("t3 measured mix kw low",
         f"{s3['mix_kw_little_dlc']:.2f} kW"),
        ("t3 measured mix rank",
         f"Across {s3['mix_utilities_in_rank_test']} utilities the rank correlation between "
         f"direct load control share and delivery per customer is "
         f"{s3['mix_rho_dlc_share_vs_kw']:.2f} (p = {s3['mix_p_dlc_share_vs_kw']:.3f})"),
        ("t3 measured mix filled",
         f"filled for {s3['mix_line_filled_min']:.0%} to {s3['mix_line_filled_max']:.0%} of enrolment"),
        ("t3 measured mix over",
         f"As many as {s3['mix_more_dlc_than_enrolled_max']} utilities a year report more"),
    ]


REQUIRED = [
    # the remaining inconsistency in the cost comparison, now that both sides
    # are measured: only one side is netted of energy revenue
    "demand response costs are not netted of avoided energy purchases",
    # the central epistemic caveat
    "cannot separate capacity that was never called from capacity that would "
    "not have delivered",
    # track 4's proxy
    "proxy for oversupply conditions, not a measurement of curtailed MWh",
    # the wholesale and retail populations are not additive
    "must not be added",
    # scope: this repo measures utility-administered retail programs
    "utility-administered retail demand response",
    # attack D's limit: the test bounds the room, it does not attribute cause
    "genuine program-design differences produce the same signature",
    # the seasonal finding is scoped to retail, and its sourcing is weaker
    "tariff not read",
    # the headline number is a reproduction, not a discovery
    "not a discovery",
    # the identification bound is a standard statistic
    "rule of three",
    # the borrowed term was wrong and the correction must stay stated
    "dispatch utilization",
    # the price figure is conditional on targeting, not a base case
    "strong-targeting scenario",
    # track 3 is simulation
    "the inversion is not informative",
    # the falsification result must stay in the headline area
    "only a small share of the shortfall has to be genuine reserve",
    # the literature search reached grey literature, not journals
    "reached grey literature and open papers, not journals",
    # v0.4.3: what the zero mass does and does not show
    "not dispatched is not the same as available",
    # v0.5.0: the delivered figure is a single-hour quantity
    "not the share used during the year",
    # v0.5.0: the timing tests cannot tell program design from reporting
    "cannot separate the two",
]

FORBIDDEN = [
    r"\bprove[sd]?\b",
    r"\bproof\b",
    r"\bconclusively\b",
    r"\bmeasured dispatch events?\b",
    r"\bevery (?:utility|program) (?:is|has)\b",
    r"\balways (?:phantom|wasted)\b",
    r"\bdefinitiv(?:e|ely)\b",
]

# Retraction blockquotes may use stronger language when describing a claim that
# was withdrawn, so lines inside them are exempt from FORBIDDEN.
EXEMPT_PREFIX = "> "

# Values that were once claims and have been superseded. The drift check above
# only fails when a pinned value DISAPPEARS, so a stale number left alongside
# its replacement passes silently. Four such survivors were found by hand in one
# audit, which is how this list came to exist. A retired value may appear only
# on a line that says it is historical (retracted, earlier, previously, was,
# withdrawn) or inside a retraction blockquote.
RETIRED = [
    "factor of 5.0x",
    "0.24 to 0.88",
    "0.03 to 0.92",
    "28% narrower",
    "Only 7.7% of",
    "is exactly the ratio this repo measures",
    # moved when the Wabash Valley duplicate key was fixed, 2026-10-04
    "94% of potential in the smallest quarter",
    "rho = -0.31",
    "p = 0.35",
    # withdrawn in v0.4.2: most of the size gradient was a reporting convention
    "statement about large programs",
    "median utility realises 67%",
    "reads as a stable property of each program",
    "unmoved by regional conditions",
    # withdrawn in v0.4.3: rotation does not show availability for most of the
    # zero mass, and one state carries the footprint split
    "signature of capacity that was available and not called",
    "zero mass is therefore capacity that was available",
    "which is what reserve looks like",
    "zero mass is explained, as far as public data allows",
    "rules out wholesale bookkeeping as its general cause",
    "which rules out the obvious alternative",
    "is not wholesale bookkeeping",
    "largely explained: rotates",
    "settles more of it than any other evidence here",
    "favouring uncalled over absent",
    "available-but-uncalled capacity looks like",
    "most robust result in",
    "rotates between years and concentrates where utilities dispatch",
    "not regionally driven",
    "most unrealised capacity was available and not called",
    "Utility-level data settles part of it anyway",
    # corrected in v0.5.0: the form defines the delivered figure at one hour,
    # and the rest of the form answered two things these said were open
    "reduction actually realised that year",
    "the reduction realised that year",
    "leaning slightly toward dispatch rather than structure",
    "unreported share is not accounted for",
    "and nothing here explains them",
    "The program mix itself is not identified",
    "The exact mix is not identified",
]
HISTORICAL_MARKERS = ("retract", "earlier", "previous", "withdrawn", " was ",
                      "originally", "first version", "had been")


def main() -> int:
    text = {}
    for name in DOCS:
        path = ROOT / name
        if not path.exists():
            print(f"FAIL missing doc: {name}")
            return 1
        text[name] = path.read_text()
    scanned = dict(text)
    for name in SCANNED:
        if name not in scanned and (ROOT / name).exists():
            scanned[name] = (ROOT / name).read_text()
    # Prose gets rewrapped constantly, and a required phrase or a quoted figure
    # that straddles a line break is still present in the document. Matching on
    # whitespace-normalised text stops the guard from failing for a reason that
    # has nothing to do with the analysis, which is the failure mode that
    # teaches people to ignore it.
    blob = re.sub(r"\s+", " ", "\n".join(text.values()))

    m = _load_summaries()
    claims = build_claims(m)
    failures = []

    # the README states how many claims are pinned; keep that honest too
    if f"{len(claims)} claims are pinned" not in blob:
        failures.append(
            f"README claim count is stale: should say '{len(claims)} claims are pinned'"
        )

    for label, needle in claims:
        if re.sub(r"\s+", " ", needle) not in blob:
            failures.append(f"drifted claim [{label}]: docs do not contain {needle!r}")

    for label, needle in claims:
        if label not in MODELED:
            continue
        flat = re.sub(r"\s+", " ", needle)
        for name in CITABLE:
            if flat in re.sub(r"\s+", " ", text[name]):
                failures.append(
                    f"modeled claim in citable doc {name}: [{label}] {needle!r}"
                )

    for phrase in REQUIRED:
        if re.sub(r"\s+", " ", phrase) not in blob:
            failures.append(f"missing required caveat: {phrase!r}")

    for name, body in scanned.items():
        for i, line in enumerate(body.splitlines(), 1):
            if line.startswith(EXEMPT_PREFIX):
                continue
            low = line.lower()
            for value in RETIRED:
                if value.lower() in low and not any(m in low for m in HISTORICAL_MARKERS):
                    failures.append(
                        f"retired value in {name}:{i}: {value!r} stated as current"
                    )

    link = re.compile(r"\]\((?!https?://|#)([^)]+)\)")
    for name, body in scanned.items():
        if not name.endswith(".md"):
            continue
        for target in link.findall(body):
            if not (ROOT / target.split("#")[0]).exists():
                failures.append(f"dead link in {name}: {target}")

    for name, body in scanned.items():
        for i, line in enumerate(body.splitlines(), 1):
            if line.startswith(EXEMPT_PREFIX):
                continue
            for pattern in FORBIDDEN:
                if re.search(pattern, line, flags=re.I):
                    failures.append(f"overclaim in {name}:{i}: /{pattern}/ -> {line.strip()[:90]}")

    n = len(claims)
    if failures:
        for f in failures:
            print("FAIL", f)
        print(f"\n{len(failures)} problem(s); {n} claims checked")
        return 1
    print(f"OK {n} claims recomputed and matched, {len(REQUIRED)} caveats present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
