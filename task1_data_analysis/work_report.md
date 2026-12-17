# Task 1 – Work report

A chronological record of how the analysis was done: what was tried, what was found, what was decided and why.
Numbers cite the notebook cell that produced them, e.g. `01 [P3]` = `notebooks/01_profiling.ipynb`, cell P3.
Interpretations that are not confirmed point to items in [../to_verify.md](../to_verify.md) (e.g. `#10`).
How AI was used in each step is logged separately in [../AI_sessions.md](../AI_sessions.md).

---

## 2026-12-18 – Step 1: Setting up the analysis

- Chose **numbered Jupyter notebooks** for the analysis. Shared loading code lives in `src/load.py`, so every notebook reads the data the same way. Every notebook must run top to bottom (Restart & Run All) before it is cited, and charts for the deck are saved by code into `figures/`.
- Libraries: pandas and duckdb. The data (~850k rows) is small enough that nothing heavier is needed.

## 2026-12-18 – Step 2: Data profiling (`01_profiling.ipynb`)

**Why:** to learn what each column actually contains before interpreting anything. Until now, the column meanings were guesses from 8 sample rows.

**Data cleaning**
- The file has 848,738 lines. 846,572 have the expected 11 fields; **2,166 (0.26%) do not** `01 [P1]`.
- These are 505 blank lines and 1,661 single-field lines. The single-field lines are mostly addresses and coordinates, and 1,085 start with `"`. They look like pieces of queries that contained a line break. Their continuations are not next to them in the file because it was shuffled, so they cannot be rejoined `01 [P1b]` (#15).
- **Decision:** drop them.

**What the data contains**
- **No timestamp, user or session ID.** One row is probably one search. 9.2% of rows are exact duplicates, which can't be told apart from repeated searches (#18). There are 506k distinct queries, and 49% of rows are queries seen only once `01 [P3]`.
- **`query_type` has 22 values, not the 5 we assumed.** Address and place types (`addr`, `muni`, `stre`, `ward`, …) make up about half of all rows. `firm` is **5.6%**, `cat` 7.8%, `catloc` 5.0%, `none` 5.4%, `text` 10.1%, `coor` 7.8% `01 [P4]`.
- **`firm` is broader than "businesses".** Its top queries are chains (lidl, mcdonald's), but it also holds schools and castles `01 [P6]`.
- **`none` contains queries that look like businesses**, e.g. a named fast-food branch or a hardware-store branch `01 [P5]` (#11).
- **`qaction = detail` is probably not a click on a result.** It appears in 99.6% of `coor` rows and about 88% of `addr`/`muni` rows, but in 0% of `cat` and `none` rows. That fits "the search went straight to one entity" better (#10, which contradicts #6) `01 [P7]`.
- **The top `cat` query `tipy na výlet` (8,050 rows)** appears in several languages, so it is probably a UI button rather than typed text (#14) `01 [P6]`.
- **`correction`:** 5.3% of rows carry a value; `forcesearched` is the most common at 3.6% (#17) `01 [P8]`.
- **`ab_country` agrees with the IP country in 97.5% of rows**, so it is probably the user's country, not the map's (#13) `01 [P9]`.
- 89% of rows use the Czech UI, and 25% of map centres are outside Czechia `01 [P9]`, `01 [P10]`.
- **Zoom peaks** at 8 on desktop and 15 in the app are probably default views (#16) `01 [P11]`.
- **Platform:** 53% app, 47% desktop. Offline maps occur only in the app (10.5% of rows), and 93% of rows with an empty `query_type` are offline (#12) `01 [P12]`.

**What this means:** business search is a small and scattered part of the data. Volume and query mix can be described reliably, but there is no clean "user found it" signal, so any measure of success needs a proxy and careful wording.

**Next:** size business search and decide its scope (Step 3).

## 2026-12-18 – Step 3: Scope and size of business search (`02_business_scope.ipynb`)

**Why:** "business search" has to be defined before anything about it can be measured. The classifier's `firm` type alone is only 5.6% of rows, and profiling showed business-like queries in `none` and `text` too.

**How:**
- Measured the candidate types `02 [B1]`.
- Drew a random sample of **rows** (so frequent queries weigh as much as users typed them): 150 each from `none` and `text`, 100 each from `firm`, `cat` and `catloc` `02 [B3]`.
- Each query was labelled by what the user was looking for: named business, named institution, landmark, kind of business, kind of non-business place, address, or other `02 [B4]`.
- **The labels were made by the AI and are not yet reviewed (#19).** 67 of the 600 are marked unsure.

**Findings**
- **The candidate types differ in shape.** `cat` is concentrated: its top 10 queries make up 39% of its rows. `firm`, `catloc`, `none` and `text` are long-tail: 45–72% of their rows are queries seen only once `02 [B1]`.
- **`firm` is mostly businesses but not only:** 73% named businesses or kinds of business, plus 14% named institutions (hospitals, schools, offices) `02 [B5]`.
- **About a third of `cat` is not business:** 34% are kinds of non-business places (parking, playgrounds, the "tipy na výlet" button), 61% are kinds of business `02 [B5]`.
- **`catloc` is a mix:** 50% business (named or kind), 14% institutions, the rest landmarks, places and addresses `02 [B5]`.
- **Business intent outside the business types:** about 29% of `none` rows (95% CI 22–36%) and 16% of `text` rows (11–23%) look like business searches `02 [B5]`.
- **About a fifth of all business-intent searches are not classified as business.** Of an estimated ~124k business-intent rows in the five sampled types, about 11% sit in `none` and 11% in `text` `02 [B6]`. If `none` means "no result" (#11), these would be about 13k business searches with no result.

**Scope options** (estimated rows; types not sampled, such as `addr`, are not counted) `02 [B6]`:

| option | definition | rows | % of all |
|---|---|---|---|
| A | `query_type = firm` | 47.7k | 5.6% |
| B | `firm` + `cat` + `catloc` | 155.7k | 18.4% |
| C | labelled named business or kind of business | ~124k | ~14.7% |
| D | C + named institutions | ~144k | ~17.0% |

**Decision:** option **B** (`firm` + `cat` + `catloc`) is the working definition of business search. It is the only one that can filter every row. The labels are used to qualify it, not to define it. The labels stay AI-made and are not reviewed by hand, so findings based on them are reported as AI-labelled estimates.

## 2026-12-18 – Step 4: Which columns can show success or failure? (`03_outcome_signals.ipynb`)

**Why:** the brief asks for the *state* of business search, which needs some signal of searches going well or badly. The candidates were `qaction`, `query_type = none` and `correction`.

**Findings**
- **The literal `""` in `qaction` is an offline logging artefact.** It occurs only offline (49% of offline rows) and never online, so it means the same as the empty value (#21) `03 [O1]`.
- **`qaction = detail` measures how specific the query was, not success.**
  - It is structurally 0% for `cat` and about 1% for `catloc` `03 [O5]`.
  - Within `firm` (online) it is 82% for queries seen once and 90% for queries of 4+ words, but **0.7% for `lidl` and `kaufland`** and 6% for `mcdonald's` `03 [O8]`.
  - So `detail` means "the search went straight to one business" (#10). A chain query shows a list of branches instead, which is not a failure.
  - **Consequence: the data has no direct success metric.** The deck must not present `detail` as a success rate.
- **`query_type` is not a pure text classifier.** The same text can get different types. Category words are stable (`restaurace` 98% `cat`), but chain names vary (`lidl` 79% `firm`, 13% `none`) (#20) `03 [O2]`.
- **`none` for chain names looks like "nothing in the visible area".** These rows almost never happen when zoomed out (1.4% at zoom ≤10, vs 16.2% for `firm`). They come more often from the app and more often have a map centre outside Czechia `03 [O3]` (#11).
- **Business searches that end as `none`, without the AI labels:** 3,171 `none` rows (7.0% of `none`, = 2.0% on top of B) have a text that is usually classified as a business type, e.g. mcdonald's, lidl, tank ono, pošta, hornbach `03 [O4]`. This is a lower bound: most `none` texts are seen only once. The AI-labelled estimate is ~29% of `none` `02 [B5]`.
- **Spelling correction gets overridden far more often in `catloc`:** 16.4% of `catloc` rows are `forcesearched`, vs 2.8% for `cat`, 4.1% for `firm` and 2.9% outside B `03 [O7]`. The examples are mostly local business names plus a place (`alphega lékárna jičín`, `cake bar na poříčí`, `opava servis přibyla`) `03 [O9]`. If `forcesearched` means "user rejected the correction" (#17), the spell-checker is wrongly "correcting" business names.
- **`detail` within `firm` barely differs by user language or map location** (59–67%). It is lower in the app than on desktop (61% vs 69%), but the specificity effect above probably explains more `03 [O6]`.

**What this means:** the data shows *what* people search for and some failure signals (`none`, overridden corrections). It cannot show overall success. The deck should be framed around demand and visible failure points, not success rates.

## 2026-12-18 – Step 5: Storyline

- I decided to build the deck **only on what the analysis found**, not on the hypotheses from the earlier hands-on product exploration.
- The approved storyline is in [presentation/storyline.md](presentation/storyline.md). It has 9 slides and 5 charts:
  - business search size and shape
  - the leaky "business" label
  - chain searches with no result when zoomed in
  - spelling corrections overridden on business names
  - the missing success metric
- **Order:** the measurement gap is presented as the last finding but the first recommendation, so it lands after the manager has seen what the data *can* show.

**Next:** figures notebook (`04_figures`), then the Marp slides.

## 2026-12-18 – Step 6: Charts and deck (`04_figures.ipynb`, `presentation/slides.md`)

- `04_figures` recomputes every number in the deck from the raw data, using the same logic as the cited cells in 02 and 03. Each chart carries its source cell and, where relevant, its to_verify item.
- **Correction to the storyline:** "~30% of business search is not business" is true only if named institutions count as business (29.4%). Counting businesses alone it is **37.5%** `04 [F2]`. The deck shows both.
- **Zoom detail for chain searches** `04 [F3]`: `none` share is 0–4% up to zoom 12, then 17–20% at zoom 13–18 (10% at zoom ≥19, n=152).
- **Size of each recommendation** `04 [F6]` (rows in this dataset):
  - empty-area fallback: ≥3,171 (2.0% of B; lower bound)
  - protect business names from correction: 10,677 `forcesearched` rows in B (6.9%), 6,933 of them in `catloc`
  - query understanding: ~26,800 business-intent rows in `none`/`text` (~22% of business intent; AI-labelled estimate)
- **Deck:** 11 Marp slides: summary, data and caveats, 5 findings with a "so what" each, the ordered focus list, and appendices on method and AI use. The deck was rendered to images and its layout checked. Exported to `slides.pdf` and `slides.html`.
- **Status:** Task 1 is finished in English. The Czech translation comes in the final session.
