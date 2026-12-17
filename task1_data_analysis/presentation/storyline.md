# Task 1 – Storyline (approved 2026-12-18)

**Audience:** the manager who asked about the current state of business search on Mapy and how to improve it.
**Main message:** business search is about one in five Mapy searches. It fails in at least two places we can see in the data. We cannot measure how well it works overall, and fixing that measurement is the first thing to do.

Source cells: `01 [P..]` = `notebooks/01_profiling.ipynb`, `02 [B..]` = `02_business_scope.ipynb`, `03 [O..]` = `03_outcome_signals.ipynb`. `#n` = item in `to_verify.md`.

| # | Slide | Finding (source) | Chart | Recommendation |
|---|---|---|---|---|
| 1 | Summary | The findings and recommendations on one slide | – | – |
| 2 | Data and caveats | 846k searches, no time or user ID; business search = `firm` + `cat` + `catloc`; column meanings are assumptions (01, 02) | – | – |
| 3 | Business search is ~18% of searches, in two very different shapes | Category queries are concentrated (top 10 = 39% of `cat`); named and local queries are a long tail (45–72% seen once) `02 [B1]` | **1:** cumulative share of searches vs number of distinct queries, `cat` vs `firm`/`catloc` | Category queries: rank a small head well. Named queries: the job is to find the business at all |
| 4 | The "business" label is leaky | ~30% of B is not business; ~20% of business intent lands in `none`/`text` (AI-labelled estimate, #19) `02 [B5]`, `02 [B6]` | **2:** stacked bars, what each type contains | Improve query understanding so business intent reaches business ranking |
| 5 | Chain searches appear to come back empty when the user is zoomed in | Chains are `none` 13–16% of the time, almost never at zoom ≤10; at least 3.2k business searches end as `none` (#11) `03 [O2]`, `03 [O3]`, `03 [O4]` | **3:** share of `none` by zoom level for chain queries | When nothing is in the visible area, widen the search or show the nearest branch |
| 6 | The spelling corrector appears to override business names | 16% of `catloc` searches are `forcesearched` vs ~3% elsewhere; examples are local business names (#17) `03 [O7]`, `03 [O9]` | **4:** `forcesearched` share by type, with example queries | Protect known business names from correction |
| 7 | We can't measure success today | `detail` follows query specificity (23% for 1 word → 90% for 4+; chains 0.7%), so it is not a success signal (#10) `03 [O5]`, `03 [O8]` | **5:** `detail` share by number of words | Log result clicks, clicked position, actions (route, call, web) and session IDs; then define a success metric |
| 8 | What to focus on, in order | Measurement first, then the empty-result fallback, the corrector fix and query understanding; each sized from the data | – | – |
| 9 | Appendix | Method, the to_verify items used, the AI-usage statement | – | – |

**Agreed rules for the deck**
- All five charts are kept.
- Measurement is the last finding but the first recommendation.
- Slides that rest on unconfirmed interpretations (#11, #17, #19) carry a caveat line and softened titles.
