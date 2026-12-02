"""Build data/eia861_reliability_2016_2018.csv from EIA-861 reliability files.

PROVENANCE. Form EIA-861 "Annual Electric Power Industry Report", detailed data
files Reliability_2016.xlsx, Reliability_2017.xlsx and Reliability_2018.xlsx,
sheet "Reliability_States". US Government work, not subject to domestic
copyright. The same schedule of the same form as the demand response file this
repository already reads, filed by the same respondents in the same years.

HOW THEY WERE REACHED. The files are vendored, unmodified, in the author's
blinkrate repository (https://github.com/ASM-21/blinkrate, data/raw/), which
studies the reliability schedule itself. This builder does not re-implement
their layout: it calls blinkrate's own harmonised reader,
blinkrate.shared.ingest.load_panel, so the two repositories cannot disagree
about which column is which. The blinkrate commit and each source file's
sha256 are written beside the CSV in eia861_reliability_2016_2018.json.

WHAT IS KEPT. One row per utility, state and year, the columns track 11 needs
and nothing else: the standard the utility filed under (IEEE 1366 or its own),
SAIDI and SAIFI with and without major event days, customers, and blinkrate's
ownership class (IOU, cooperative, municipal and so on). Blank stays
blank; nothing is imputed.

    python tools/build_eia861_reliability.py /path/to/blinkrate
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT_CSV = ROOT / "data" / "eia861_reliability_2016_2018.csv"
OUT_META = ROOT / "data" / "eia861_reliability_2016_2018.json"
YEARS = (2016, 2017, 2018)
COLUMNS = ["year", "utility_number", "state", "ownership_class", "standard", "saidi_with",
           "saidi_without",
           "saifi_with", "saifi_without", "customers"]


def main(blinkrate_dir: str) -> None:
    src = pathlib.Path(blinkrate_dir).resolve()
    sys.path.insert(0, str(src))
    from blinkrate.shared.ingest import load_panel  # noqa: PLC0415

    df = load_panel(YEARS).rename(columns={"utility_id": "utility_number"})
    df = df[COLUMNS].copy()
    df["year"] = df["year"].astype(int)
    df["utility_number"] = df["utility_number"].astype(int).astype(str)
    df = df.sort_values(["year", "utility_number", "state", "customers"],
                        kind="stable").reset_index(drop=True)
    df.to_csv(OUT_CSV, index=False, float_format="%.6g")

    commit = subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    files = {}
    for y in YEARS:
        p = src / "data" / "raw" / f"Reliability_{y}.xlsx"
        files[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
    meta = {
        "source": "EIA-861 Reliability_States, read with blinkrate.shared.ingest.load_panel",
        "blinkrate_repository": "https://github.com/ASM-21/blinkrate",
        "blinkrate_commit": commit,
        "source_sha256": files,
        "rows": int(len(df)),
        "output_sha256": hashlib.sha256(OUT_CSV.read_bytes()).hexdigest(),
    }
    OUT_META.write_text(json.dumps(meta, indent=2) + "\n")
    print(f"wrote {len(df)} rows to {OUT_CSV.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
