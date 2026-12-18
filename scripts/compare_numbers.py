"""Check that the Czech deliverables contain exactly the numbers of their English sources.

Run: uv run python scripts/compare_numbers.py
Exit code 1 if any pair differs.

Every number in each file is extracted and normalised, then the two files are
compared as multisets (order-independent, but counts must match):
- English: 846,572 -> 846572; 18.4 -> 18.4
- Czech:   846 572 (space or no-break space) -> 846572; 18,4 -> 18.4; 5.5 stays 5.5
Leading zeros are kept (01_profiling stays "01"), so file and cell names count too.
Numbers written as words ("two", "třetina") are not checked: compare them by eye.
"""

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAIRS = [
    ("task1_data_analysis/presentation/slides.md", "task1_data_analysis/presentation/slides_cs.md"),
    ("task2_product_proposal/proposal.md", "task2_product_proposal/proposal_cs.md"),
    ("AI_statement.md", "AI_statement_cs.md"),
]

EN_NUM = re.compile(r"\d+(?:,\d{3})+(?!\d)(?:\.\d+)?|\d+(?:\.\d+)?")
CS_NUM = re.compile(r"\d+(?:[ \u00a0]\d{3})+(?!\d)(?:,\d+)?|\d+\.\d+|\d+(?:,\d+)?")
# A dotted decimal in Czech text is fine for versions and CSS (Opus 5.5, 0.06em); anything else is
# listed as a warning: the number is the same, but its format is not Czech.
CS_DOT_OK = re.compile(r"Opus 5\.5|\d\.\d+(?:em|px)?;|line-height|letter-spacing")


def numbers(text: str, lang: str) -> list[str]:
    if lang == "en":
        return [m.replace(",", "") for m in EN_NUM.findall(text)]
    return [re.sub(r"[ \u00a0]", "", m).replace(",", ".") for m in CS_NUM.findall(text)]


def main() -> int:
    failed = False
    for en_path, cs_path in PAIRS:
        en = (ROOT / en_path).read_text(encoding="utf-8")
        cs = (ROOT / cs_path).read_text(encoding="utf-8")
        en_n = Counter(numbers(en, "en"))
        cs_n = Counter(numbers(cs, "cs"))
        only_en, only_cs = en_n - cs_n, cs_n - en_n
        for i, line in enumerate(cs.splitlines(), 1):
            if re.search(r"\d\.\d", line) and not CS_DOT_OK.search(line):
                print(f"    warning, dotted decimal in Czech: {cs_path}:{i}: {line.strip()[:110]}")
        status = "OK" if not (only_en or only_cs) else "DIFFERENT"
        print(f"{status:9} {cs_path}  ({sum(en_n.values())} numbers in EN, {sum(cs_n.values())} in CS)")
        for label, diff, path, lang in (("only in EN", only_en, en_path, "en"), ("only in CS", only_cs, cs_path, "cs")):
            for num, k in sorted(diff.items()):
                failed = True
                print(f"    {label}: {num} (x{k})")
                text = (ROOT / path).read_text(encoding="utf-8")
                for i, line in enumerate(text.splitlines(), 1):
                    if num in numbers(line, lang):
                        print(f"        {path}:{i}: {line.strip()[:110]}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
