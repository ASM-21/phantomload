"""Track 11. Do the same utilities report loosely on two schedules of the same form?

MEASURED, EIA-861 2016 to 2018. Section 10's third open question is whether
respondents mean the same thing by the demand response figures. Track 10 found
two habits in those figures that look like filling a field rather than
measuring it: a third of positive reports copy potential into actual, and a
sixth of enrolled capacity carries a potential figure and no actual one. The
reliability schedule of the same form, filed by the same respondents in the
same years, has its own version of the habit, documented in the author's
blinkrate repository (https://github.com/ASM-21/blinkrate): SAIDI reported with
and without major event days as an identical pair, which EIA's instructions make
the way to report removing nothing, and which smaller utilities and filers
under a self-defined standard do far more often than genuine quiet years would
produce.

If loose reporting is a property of the respondent, the two habits should go
together within the same utility-state-year, after holding size and ownership
fixed. If they are independent, each schedule's irregularities are a property
of that schedule, and the demand response figures can be audited on their own.

PRE-REGISTERED, before the two files were joined (thread notes, 2026-11-30):

  H1  primary   copy (actual equals potential, both positive) against an
                identical with/without-MED SAIDI pair. Mantel-Haenszel odds
                ratio, strata = customer-size quintile x ownership class.
  H2  secondary any demand response irregularity (copy, blank actual, actual
                above potential) against any reliability irregularity
                (identical pair, self-defined standard).
  Falsified, meaning the habits are schedule-specific rather than a trait of
  the respondent, if the 95% interval for the H1 odds ratio includes 1. The
  interval is a cluster bootstrap over utilities, because the same utility
  appears in up to three years and several states and is not independent of
  itself.
  Robustness: H1 again within interval-meter bands, because track 10 found
  copying follows metering, and per year.

The reliability rows come from blinkrate's own reader through
tools/build_eia861_reliability.py, so the two repositories cannot disagree
about which column is which.
"""

from __future__ import annotations

import functools

import numpy as np
import pandas as pd

from ..shared import eia861
from ..shared.dr_program import Provenance
from . import t1_utilization as t1
from .t10_reporting import AMI_BANDS, ROUNDING_MW

SEED = 20261130
BOOTSTRAP = 2_000
PERMUTATIONS = 2_000
SIZE_BINS = 5
RELIABILITY_FILE = "eia861_reliability_2016_2018.csv"


# --- the joined frame -----------------------------------------------------------------
@functools.lru_cache(maxsize=1)
def _reliability() -> pd.DataFrame:
    rel = pd.read_csv(eia861.DATA / RELIABILITY_FILE, dtype={"utility_number": str})
    rel["key"] = rel.utility_number + "_" + rel.state
    # a handful of utility-state-years file twice; keep the larger, as blinkrate does
    rel = (rel.sort_values("customers", ascending=False, kind="stable")
              .drop_duplicates(["year", "key"]))
    return rel


@functools.lru_cache(maxsize=1)
def _joined() -> pd.DataFrame:
    dr = t1.utility_panel()
    dr = dr[dr.potential_peak_mw > 0].copy()
    rel = _reliability()[["year", "key", "ownership_class", "standard", "saidi_with",
                          "saidi_without", "customers"]]
    df = dr.merge(rel, on=["year", "key"], how="left")
    df["files_reliability"] = df.standard.notna()

    pos = (df.actual_peak_mw > 0) & (df.potential_peak_mw > 0)
    df["dr_copy"] = pos & np.isclose(df.actual_peak_mw, df.potential_peak_mw)
    df["dr_blank"] = df.actual_peak_mw.isna()
    df["dr_above_potential"] = df.actual_peak_mw > df.potential_peak_mw + ROUNDING_MW
    df["dr_any"] = df.dr_copy | df.dr_blank | df.dr_above_potential

    usable = df.saidi_with > 0
    df["rel_identical"] = usable & np.isclose(df.saidi_with, df.saidi_without)
    df["rel_other_standard"] = df.standard == "Other"
    df["rel_any"] = df.rel_identical | df.rel_other_standard
    df["provenance"] = Provenance.MEASURED.value
    return df


def joined() -> pd.DataFrame:
    """Every utility-state-year with positive potential, beside its reliability filing."""
    return _joined().copy()


@functools.lru_cache(maxsize=1)
def _sample() -> pd.DataFrame:
    """Rows that filed a usable reliability report; strata assigned once."""
    df = _joined()
    df = df[df.files_reliability & (df.saidi_with > 0) & (df.customers > 0)].copy()
    df["size_bin"] = pd.qcut(np.log(df.customers), SIZE_BINS, labels=False)
    owner = df.ownership_class.where(df.ownership_class.isin(["IOU", "Coop", "Municipal"]),
                                     "Other")
    df["stratum"] = df.size_bin.astype(str) + "|" + owner
    m = eia861.meters()
    m["key"] = m.utility_number + "_" + m.state
    ami = m.groupby(["year", "key"]).agg(ami=("ami_total", "sum"),
                                         meters=("meters_total", "sum"))
    ami = ami[ami.meters > 0]
    ami["ami_share"] = (ami.ami / ami.meters).clip(upper=1.0)
    df = df.join(ami.ami_share, on=["year", "key"])
    return df.reset_index(drop=True)


def sample() -> pd.DataFrame:
    return _sample().copy()


# --- statistics ---------------------------------------------------------------------
def mantel_haenszel(x: np.ndarray, y: np.ndarray, strata: np.ndarray) -> float:
    """Mantel-Haenszel common odds ratio of binary y on binary x across strata.

    Strata where either flag does not vary contribute nothing, as the estimator
    intends. Returns nan when no stratum is informative.
    """
    num = den = 0.0
    for s in np.unique(strata):
        ix = strata == s
        n = ix.sum()
        if n < 2:
            continue
        xs, ys = x[ix], y[ix]
        a = np.sum(xs & ys)
        b = np.sum(xs & ~ys)
        c = np.sum(~xs & ys)
        d = np.sum(~xs & ~ys)
        num += a * d / n
        den += b * c / n
    return float(num / den) if den > 0 else float("nan")


def _cluster_bootstrap(df: pd.DataFrame, xcol: str, ycol: str, rng) -> tuple[float, float]:
    groups = df.groupby("utility_number").indices
    ids = np.array(list(groups.keys()))
    blocks = [groups[i] for i in ids]
    x = df[xcol].to_numpy(bool)
    y = df[ycol].to_numpy(bool)
    s = df.stratum.to_numpy()
    draws = []
    for _ in range(BOOTSTRAP):
        pick = rng.integers(0, len(ids), len(ids))
        ix = np.concatenate([blocks[i] for i in pick])
        draws.append(mantel_haenszel(x[ix], y[ix], s[ix]))
    draws = np.array(draws)
    draws = draws[np.isfinite(draws) & (draws > 0)]
    lo, hi = np.exp(np.percentile(np.log(draws), [2.5, 97.5]))
    return float(lo), float(hi)


def _stratified_permutation_p(df: pd.DataFrame, xcol: str, ycol: str, rng) -> float:
    """Two-sided p from shuffling the reliability flag among rows of one stratum.

    This ignores that a utility resembles itself across years and states, so it
    is anti-conservative and is reported only beside the cluster bootstrap
    interval, which is the pre-registered test.
    """
    x = df[xcol].to_numpy(bool)
    y = df[ycol].to_numpy(bool)
    s = df.stratum.to_numpy()
    obs = np.log(mantel_haenszel(x, y, s))
    null = []
    for _ in range(PERMUTATIONS):
        yp = y.copy()
        for st in np.unique(s):
            ix = np.where(s == st)[0]
            yp[ix] = y[ix][rng.permutation(len(ix))]
        v = mantel_haenszel(x, yp, s)
        if np.isfinite(v) and v > 0:
            null.append(np.log(v))
    null = np.array(null)
    return float(np.mean(np.abs(null) >= abs(obs)))


def _test(df: pd.DataFrame, xcol: str, ycol: str, seed_offset: int = 0) -> dict:
    rng = np.random.default_rng(SEED + seed_offset)
    x = df[xcol].to_numpy(bool)
    y = df[ycol].to_numpy(bool)
    orr = mantel_haenszel(x, y, df.stratum.to_numpy())
    lo, hi = _cluster_bootstrap(df, xcol, ycol, rng)
    return {
        "n": int(len(df)),
        "utilities": int(df.utility_number.nunique()),
        "x_rate": float(x.mean()),
        "y_rate": float(y.mean()),
        "y_rate_given_x": float(y[x].mean()) if x.any() else float("nan"),
        "y_rate_given_not_x": float(y[~x].mean()) if (~x).any() else float("nan"),
        "mh_odds_ratio": orr,
        "ci95_cluster_bootstrap": [lo, hi],
        "p_stratified_permutation": _stratified_permutation_p(df, xcol, ycol, rng),
    }


# --- the tests ------------------------------------------------------------------------
def coverage() -> dict:
    df = _joined()
    return {
        "dr_utility_state_years": int(len(df)),
        "with_reliability_filing": int(df.files_reliability.sum()),
        "share_with_reliability_filing": float(df.files_reliability.mean()),
        "potential_mw_share_with_reliability_filing": float(
            df.loc[df.files_reliability, "potential_peak_mw"].sum()
            / df.potential_peak_mw.sum()),
        "in_sample": int(len(_sample())),
    }


@functools.lru_cache(maxsize=1)
def _h1() -> dict:
    return _test(_sample(), "dr_copy", "rel_identical")


def h1() -> dict:
    return dict(_h1())


@functools.lru_cache(maxsize=1)
def _h2() -> dict:
    return _test(_sample(), "dr_any", "rel_any", seed_offset=1)


def h2() -> dict:
    return dict(_h2())


@functools.lru_cache(maxsize=1)
def _robustness() -> dict:
    df = _sample()
    out = {"by_year": {}, "by_ami_band": {}}
    for i, (year, g) in enumerate(df.groupby("year")):
        x, y = g.dr_copy.to_numpy(bool), g.rel_identical.to_numpy(bool)
        out["by_year"][str(year)] = {
            "n": int(len(g)),
            "mh_odds_ratio": mantel_haenszel(x, y, g.stratum.to_numpy()),
        }
    met = df.dropna(subset=["ami_share"])
    for lo, hi, label in AMI_BANDS:
        g = met[(met.ami_share >= lo) & (met.ami_share < hi)]
        x, y = g.dr_copy.to_numpy(bool), g.rel_identical.to_numpy(bool)
        out["by_ami_band"][label] = {
            "n": int(len(g)),
            "mh_odds_ratio": mantel_haenszel(x, y, g.stratum.to_numpy()),
        }
    # Each component of H2 on its own, so a pooled result cannot hide which
    # habit carries it.
    comp = {}
    for i, (xc, yc) in enumerate([(a, b) for a in ("dr_copy", "dr_blank")
                                  for b in ("rel_identical", "rel_other_standard")]):
        x, y = df[xc].to_numpy(bool), df[yc].to_numpy(bool)
        comp[f"{xc}__{yc}"] = mantel_haenszel(x, y, df.stratum.to_numpy())
    out["components"] = comp
    return out


def robustness() -> dict:
    return {k: dict(v) for k, v in _robustness().items()}


def verdict() -> dict:
    r = _h1()
    lo, hi = r["ci95_cluster_bootstrap"]
    trait = lo > 1.0
    return {
        "criterion": "falsified (schedule-specific) if the 95% interval for the H1 "
                     "odds ratio includes 1",
        "respondent_trait_supported": bool(trait),
        "falsified": bool(not trait and hi >= 1.0),
    }


def table() -> pd.DataFrame:
    """The two flags in the in-sample rows, for the H1 two-by-two."""
    df = _sample()
    t = pd.crosstab(df.dr_copy.rename("dr_copy"), df.rel_identical.rename("rel_identical"))
    return t.reset_index()


@functools.lru_cache(maxsize=1)
def _summary() -> dict:
    return {
        "coverage": coverage(),
        "h1_copy_vs_identical_pair": h1(),
        "h2_any_vs_any": h2(),
        "robustness": robustness(),
        "verdict": verdict(),
        "provenance": Provenance.MEASURED.value,
    }


def summary() -> dict:
    return dict(_summary())


def run() -> dict:
    return {"summary": summary(), "h1_table": table()}
