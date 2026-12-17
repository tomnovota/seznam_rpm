"""Load the Mapy.cz query dataset (Task 1).

The raw TSV has no header row; column names come from data/raw/header.tsv.
All values are kept as strings exactly as in the file: no quote handling
(the data contains literal `""`) and no conversion of empty strings to NaN.

Malformed lines: the file has ~2.2k lines that do not have 11 fields
(blank lines and single-field lines). They look like fragments of queries
that contained line breaks, split apart when the file was shuffled.
`load_raw()` keeps only 11-field lines and reports what it dropped.
"""

from collections import Counter
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = REPO_ROOT / "data" / "raw"
DATA_PATH = RAW_DIR / "data_shuf.tsv"
HEADER_PATH = RAW_DIR / "header.tsv"
FIGURES_DIR = REPO_ROOT / "task1_data_analysis" / "figures"


def columns() -> list[str]:
    return HEADER_PATH.read_text(encoding="utf-8").strip().split("\t")


def load_raw(verbose: bool = True) -> pd.DataFrame:
    """All 11-field rows, all columns as strings, exactly as in the file."""
    cols = columns()
    n = len(cols)
    rows, dropped = [], Counter()
    with DATA_PATH.open(encoding="utf-8", newline="") as f:
        for line in f:
            fields = line.rstrip("\r\n").split("\t")
            if len(fields) == n:
                rows.append(fields)
            else:
                dropped["blank" if not line.strip() else f"{len(fields)} field(s)"] += 1
    df = pd.DataFrame(rows, columns=cols)
    if verbose:
        total = len(df) + sum(dropped.values())
        print(f"lines read: {total:,} | kept (11 fields): {len(df):,} | dropped: {dict(dropped)}")
    return df
