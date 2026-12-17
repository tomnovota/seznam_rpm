# Open questions and decisions

## Data (Task 1)
- [ ] What exactly do `qaction` values mean (empty vs `detail` vs literal `""`)? Is it a proxy for success?
- [ ] Is `ab_country` the country of the map centre, or something else?
- [ ] What values can `correction` take, and how often is correction applied?
- [ ] Is `query_type` a classifier's output? How reliable is `firm` vs `cat` vs `text`?
- [ ] What time period and sampling does the data cover? (There is no timestamp column.)

## Task 2 (to discuss at the start of the Task 2 session)
- [ ] **Which query types to use in Task 2** (parked in CLAUDE.md). Options drafted by the AI on 2026-12-18; not decided:
  1. The three Task 1 types as-is: named business (`firm`), kind of business (`cat`), name or kind + place (`catloc`). Most evidence, but misses need/quality queries.
  2. A fresh taxonomy (e.g. navigational / category / need). Cleaner, but loses the link to Task 1.
  3. **Hybrid (AI's recommendation):** the three Task 1 types named by user intent, plus "kind of business + a quality or need word" (levný autoservis, otevřená lékárna, nejlepší kadeřník). The fourth comes from the product exploration (to_verify #5) and is marked as not measured in the data.
  - Caveats: Task 1 data is Mapy.cz, Task 2 is Firmy.cz (state as an assumption); the classifier labels leak (37% of B is not a business, 04 [F2]).

## Decisions
| date | decision | why |
|---|---|---|
| 2026-12-18 | Task 1: analyse with numbered Jupyter notebooks; shared loading code in `task1_data_analysis/src/`; deck charts saved by code | reproducible, each number citable to a cell |
| 2026-12-18 | Task 1: drop the 2,166 lines (0.26%) that do not have 11 fields | fragments of queries with line breaks, split by the shuffle; can't be rejoined (01_profiling [P1b]) |
| 2026-12-18 | Task 1: "business search" = `query_type` in `firm`, `cat`, `catloc` (option B, 155.7k rows, 18.4%) | the only definition that filters every row; the AI labels (02 [B5]) qualify it: ~30% of B is not business, and ~20% of business intent sits in `none`/`text` |
| 2026-12-18 | Task 1: the 600 sample labels stay AI-made and are not reviewed by hand | time; any finding based on them is stated as an AI-labelled estimate (to_verify #19) |
| 2026-12-18 | Task 1: deck storyline approved (`task1_data_analysis/presentation/storyline.md`): 5 charts, measurement gap as last finding but first recommendation, caveats on slides that rest on #11, #17, #19 | built only on findings from notebooks 01–03, not on the earlier product-exploration hypotheses |
| 2026-12-18 | Task 1: deck finished (11 slides, 5 charts); recommendations ordered measurement → empty-area fallback → protect names from correction → query understanding, each sized from data (04_figures [F6]); lead with 37% (not business) and show 29% (not business or institution) | storyline figure of ~30% was only true when institutions counted as business |
