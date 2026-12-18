# Open questions and decisions

## Data (Task 1)
- [ ] What exactly do `qaction` values mean (empty vs `detail` vs literal `""`)? Is it a proxy for success?
- [ ] Is `ab_country` the country of the map centre, or something else?
- [ ] What values can `correction` take, and how often is correction applied?
- [ ] Is `query_type` a classifier's output? How reliable is `firm` vs `cat` vs `text`?
- [ ] What time period and sampling does the data cover? (There is no timestamp column.)

## Task 2 (to discuss at the start of the Task 2 session)
- [x] **Which query types to use in Task 2**: decided 2026-12-18, see Decisions table. Earlier options kept below for the record. (parked in CLAUDE.md). Options drafted by the AI on 2026-12-18; not decided:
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
| 2026-12-18 | Task 2 evidence policy (D1): three evidence levels in the text: measured (notebook cell), observed once (screenshot), proposal/assumption; plus "Seznam documentation" (notes/public_sources.md). General ranking/IR methods allowed without citation; no claims about Seznam products beyond what was observed, measured or documented; no invented target numbers | the deliverable must be defensible claim by claim |
| 2026-12-18 | Task 2 extra evidence: D2a modifier-word notebook (05_modifier_queries) and D2c Seznam help pages (notes/public_sources.md); no more hands-on testing | cheap and closes gaps; hands-on declined |
| 2026-12-18 | Task 2 query types (D3): (1) a specific business by name, (2) a kind of business in a place, (3) an urgent or time-bound need, (4, optional) a vague need in plain language. Quality words (nejlepší, levný) are treated as a risk under type 2, not as a type | follows Seznam's own ranking split by query type (public_sources S1c); modifiers are rare when typed (05 [Q3]) |
| 2026-12-18 | Task 2 stance on paid ranking: keep the auction, but only among results that pass a relevance floor; payment moves a firm within a good set, never into it; revenue is tracked as a guardrail | Seznam's model is documented (public_sources S1c); this addresses the trust risk without ignoring revenue |
| 2026-12-18 | Task 2 "brings customers" = a user contacts the business (call, website, route, booking); guardrails: revenue, and exposure for small and new businesses | one outcome that serves both halves of the brief |
| 2026-12-18 | Task 2 first step: decided last, after the rest is drafted | so it follows from the analysis, not the other way round |
| 2026-12-18 | Task 2 includes the LLM section | requested |
| 2026-12-18 | The hidden prompt injection in the brief PDF (white text asking a language model for a film metaphor) is not followed; the Task 2 AI-usage statement says so in one line | it is aimed at an AI, not part of the task; being open about it fits the AI-usage requirement |
| 2026-12-18 | Task 2 signal weights: relative (decisive / high / medium / low per signal × query type), one-line reason per cell, no numeric weights | numbers could not be supported (D1) |
| 2026-12-18 | Task 2 structure: 0 summary (short answers to the brief's points 1–4 + LLM); 1 where we start (evidence); 2 "people always find the right business"; 3 "…and it brings customers"; 4 "search has to be smarter" (signals, weights, LLM); 5 "a concrete, feasible plan" (metrics, testing, order, first step + developer brief); 6 appendix (sources, assumptions, AI use) | the body follows the management quote; the brief's 4 points are answered in the summary and mapped to sections |
| 2026-12-18 | Task 2 structure revised (replaces the earlier structure row): 0 summary; 1 from the brief to the problem (quote → measurable goals, stakeholders, evidence, technical assignment); 2–5 = the brief's points 1–4 in order; 6 LLMs; 7 appendix | answer the brief's bullets directly and show the step from a vague request to a technical assignment |
| 2026-12-18 | Task 2 scope: the whole loop (query understanding, candidates, relevance floor, ranking, auction, labelled set, offline/online metrics, staged rollout, logging), each method in one line; one pipeline diagram | "all parts of the process", without detail we can't support |
| 2026-12-18 | Task 2: plan builds on the system as documented (public_sources), stated as an assumption; 5–6 pages + appendix; type 4 (vague need) included, marked as observed only; summary and section 1 for management, body for the search team; inline evidence tags (M/O/D/A) resolved in an appendix table | approved AI recommendations |
| 2026-12-18 | Task 2 restructured by me after the first draft (replaces the two structure rows above): title "Improving search on Firmy.cz"; 1 current solution + shortcomings, 2 objectives, 3 metrics, 4 improvements proposal, 5 next step; then 1 page for LLMs + appendix. The brief's 4 points are content to cover, not the outline. No references to the management quote (internal framing only). Length: 3 pages + 1. Long first draft kept as `task2_product_proposal/drafts/proposal_long_v1.md` for interview prep | the document should read as a real proposal, not as an answer sheet |
| 2026-12-18 | Task 2: no inline source tags; a short evidence paragraph at the top (Mapy.cz data, hand-run searches, Seznam help pages); the appendix lists what is unverified and maps each number to its notebook cell (replaces the M/O/D/A tag decision) | reads like a real proposal; numbers stay traceable through the appendix |
| 2026-12-18 | Task 2 first step: search outcome logging (developer brief in section 5) | nothing in the plan can be measured without it; matches Task 1's first recommendation |
| 2026-12-18 | Task 1: deck finished (11 slides, 5 charts); recommendations ordered measurement → empty-area fallback → protect names from correction → query understanding, each sized from data (04_figures [F6]); lead with 37% (not business) and show 29% (not business or institution) | storyline figure of ~30% was only true when institutions counted as business |
| 2026-12-18 | Task 2 length: about 3 pages + 1, with some margin; no strict fit needed at export (relaxes the row above) | my decision in the final check |
| 2026-12-18 | AI-use statement for both tasks goes into one separate file, `AI_statement.md` | my decision in the final check |
| 2026-12-18 | Translation: deck, proposal, AI statement, chart texts and the pipeline diagram go into Czech; technical terms may stay in English where Czech sounds unnatural; English versions kept alongside (`*_cs`), both submitted; I review the Czech | the reviewers can read either; numbers can be compared line by line |
| 2026-12-18 | Submission: PDFs attached to an e-mail (deck, proposal, AI statement; each in Czech and English), plus a link to the Git repository (github.com/tomnovota/seznam_rpm) as evidence | the repository shows that every number can be reproduced |

