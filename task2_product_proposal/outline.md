# Task 2 – Skeleton of the proposal (SUPERSEDED)

> **Superseded on 2026-12-18:** the structure was changed (see notes/open_questions.md, Decisions). Kept for the record; the current text is `proposal.md`.

Status: **skeleton, not text.** Each section lists what it will say and the evidence behind it. Once approved, it is drafted into `proposal.md`.

**Evidence tags** (resolved in the appendix of the final document):
- **M** = measured on the Mapy.cz data (notebook cell, e.g. `05 [Q3]`)
- **O** = observed once by hand (screenshot ID, e.g. `F5b`)
- **D** = Seznam documentation (notes/public_sources.md, e.g. `S1c`)
- **A** = assumption (to_verify.md item)
- No tag = proposal or a general ranking method

**Target length:** 5–6 pages plus the appendix. Readers: the summary and section 1 for management; sections 2–6 for the search team; the developer brief for engineers.

---

## 0. Summary (½ page)
- One paragraph that restates the problem: the management quote → three measurable goals (from section 1).
- Short answers to the brief's points, one block each: (1) the right business per query type, (2) the signals, and the risks of favouring big or paying firms, (3) contact actions per search as the online metric, labelled top-3 quality as the offline metric, staged testing, (4) the first step and why. Plus one line on LLMs.

## 1. From the brief to the problem (≈1 page)
**1.1 What the sentence asks for, made measurable**
| management words | what we will measure | why that reading |
|---|---|---|
| "always find the right business" | for each query type, a result that fits the intent is in the **top 3**; few empty or useless result lists | "always" can't be measured; a per-type target can |
| "bring customers to the businesses" | **contact actions** per search (call, website, route, booking), and how they are spread across businesses | a contact serves the user and the business at the same time (decision 2026-12-18) |
| "search has to be smarter" | the system **understands the query type** and ranks with signals chosen for that type, instead of text matching plus the auction | the current weaknesses we saw are of this kind (1.3) |

**1.2 Who is affected:** users; businesses, paying and not; Seznam's revenue from the category auction (D S1b, S1c). The plan has to improve the first two without breaking the third → the auction stays, but behind a relevance floor.

**1.3 Where we start (evidence, with limits)**
- How ranking is described today: it depends on the query type. Category queries are ordered by the auction, brand queries are protected from it, and full-text queries are ordered by relevance, with payment breaking ties (D S1c). The pages are undated (A #24).
- What we saw by hand (one user, one location):
  - modifiers matched as text: `nejlepší`, `levný`, `otevřeno` (O F5a, F7c, F7d; A #5)
  - closed businesses first for `pohotovost` (O F5b)
  - 4 reviews ranked above 31 (O F1b)
  - one owner taking the top 2 (O F7b)
  - vague needs returning 0–1 irrelevant results (O F6c, M6c)
- What we measured on Mapy.cz (proxy, A #23):
  - ~37% of what the classifier calls business search is not a business, and 22% of business intent is not classified as business (M 04 [F2], [F6]; AI-labelled, A #19)
  - there is no usable success signal in the logs (M 03 [O8])
- What we don't know: Firmy.cz query logs, behaviour data, the actual ranking code.

**1.4 The resulting technical assignment** (one boxed paragraph)
> Make Firmy.cz ranking query-type-aware: detect the query type, keep only results that pass a relevance floor, rank them with signals weighted per type, apply the auction only inside that set, and measure the result as top-3 quality offline and contact actions per search online, with revenue and fair exposure as guardrails.

**Assumption stated here:** the plan builds on the system as documented. If the real system differs, the order of steps changes, not the goals.

## 2. What "the right business" means (brief point 1, ≈1 page)
A table plus short notes. For each type: example queries, what the user needs, the ideal top 3, how common it is, what goes wrong today.

| type | examples | the user needs | ideal top 3 | how common (M, Mapy.cz) | today |
|---|---|---|---|---|---|
| 1. A specific business by name | `alza`, `billa hradec králové`, `expedition club` | *that* business, the right branch | the named business (the branch nearest the user or map), then its other nearby branches; never a lookalike above it | `firm` 5.6% of all searches (01 [P4]); long tail, 45–72% seen once (02 [B1]) | names "corrected" away (M 03 [O9]: `forcesearched` 6.9% of business search, 04 [F6]); chains empty when zoomed in (M 03 [O3]) |
| 2. A kind of business in a place | `instalatér brno`, `kadeřník`, `pizza` | a good, nearby business in the right category, to compare | 3 different firms (not the same owner twice), in the category, nearby, with a rating backed by enough reviews, contact info available | `cat` 7.8%, `catloc` 5.0%; category queries concentrated, top 10 = 39% of `cat` (02 [B1]) | off-category results on top (O F7b); few reviews beat many (O F1b); quality words matched as text (O F7c, F7d), **rare when typed: 0.24% of business search** (M 05 [Q3]) |
| 3. An urgent or time-bound need | `pohotovost`, `lékárna otevřeno`, `zámečník` | someone who can help **now** | 3 businesses that are open now (or offer non-stop service), closest first, with a phone number | typed urgency words are rare (M 05 [Q3]: 0.04–0.10% of business search), so urgency must be inferred from the category (an emergency, a pharmacy at night), not only from words | closed firms ranked first (O F5b) |
| 4. A vague need in plain language (short) | `kam s dětmi`, `dárek pro tátu`, `kde se najíst levně` | ideas: which *kinds* of business fit | a mix of fitting categories near the user, or a suggestion to refine; never one irrelevant hit | `text` 10.1% of searches, only ~16% of it business intent (M 01 [P4], 04 [F2]) | 0–1 irrelevant results (O F6c, M6c) |

Note under the table: when nothing passes the relevance floor, **say so and widen the area** instead of filling the list (links to Task 1's empty-result recommendation).

## 3. Ranking signals and weights (brief point 2, ≈1.5 pages)
**3.1 The pipeline** (small diagram, generated from code):
query understanding → candidates → relevance floor → ranking per type → auction inside the floor → diversity (one listing per owner) → results.

**3.2 Signals, grouped**
- **Query:** detected type; detected category; place in the query; modifiers (open, cheap, best, nearby); urgency.
- **Business:**
  - text match on name, on category, on description (low weight, because it can be gamed)
  - category match; distance
  - opening hours / open now
  - rating adjusted for the number of reviews (shrunk toward the category average) and their age; review count
  - profile completeness; contact options; past contact actions (popularity)
  - data freshness
  - auction bid (outside the score, see 3.1)
- **User / context:** location and map view (zoom); time of day; device; language. Personal history: not in phase 1 (privacy, and little benefit for a directory).

**3.3 Weight table:** signal × query type, rated decisive / high / medium / low / not used, with a one-line reason per row. Main contrasts to show:
- name match is decisive for type 1 and low for type 2
- open now is decisive (a filter) for type 3 and low for type 2
- rating with review count is high for type 2 and low for type 1
- distance is high everywhere except a unique name

**3.4 How to build it:** start with transparent hand rules per type (no labelled data exists yet). Move to learning-to-rank (gradient-boosted trees) once logs and labels exist (section 4).

**3.5 Risks and mitigations**
| risk | example / evidence | mitigation |
|---|---|---|
| favouring big businesses (popularity and review count feed on themselves) | – | cap the popularity signal; shrink ratings toward the category average; an exposure guardrail; a few slots that test new firms |
| manipulation | keywords in descriptions win modifier queries (O F7c, F7d); duplicate listings (O F7b); fake reviews | low weight on description text; merge duplicates by owner; build on the existing review moderation (D S3b) |
| missing data | no opening hours ≠ closed; a new firm has no reviews | a "missing" value with a neutral prior, not zero; profile completeness as a separate, small signal |
| paid vs relevant (trust) | category order is set by the auction (D S1c); the TOP FIRMA badge shows only with a paid tariff (D S4); paid-looking results without a label (O; A #3) | relevance floor; auction only inside it; label paid placements clearly (to discuss with the business side) |
| wrong query type or wrong location | business intent leaks out of the business types (M 04 [F2]); location chip behaviour unclear (A #9) | a classifier confidence threshold → mixed results when unsure |

## 4. How we know search got better (brief point 3, ≈1.5 pages)
**4.0 Prerequisite: logging.** Today success can't be measured (M 03 [O8], Task 1's first recommendation). Log the shown results with their positions, clicks, contact actions, reformulations, and a session ID.

**4.1 Offline (before release)**
- A **labelled query set**: queries sampled from the logs, stratified by type; graded labels (perfect / good / fair / bad) with labelling rules written from section 2. Human raters, possibly with LLM pre-labelling that humans check (section 6).
- Metrics, per type:
  - NDCG@3; "the right business in the top 3"; success@1 for type 1
  - share of open businesses in the top 3 for type 3
  - share of queries with no or few relevant results
- Side-by-side judgements, old vs new; replay on logged queries (noting its position bias).

**4.2 Online (after release)**
- **Primary:** share of searches that end in a contact action (call, website, route, booking).
- **Secondary:** clicks on the top 3; reformulation rate; zero-result rate; time to the first contact. All reported per type.
- **Guardrails:**
  - auction revenue
  - how contacts are spread across businesses (exposure for small and new ones)
  - paying clients' traffic
  - latency; complaints

**4.3 Testing safely:** offline gate → shadow run (compute the new ranking without showing it) → interleaving (sensitive, few users) → A/B on a small share with guardrails and success criteria set in advance → gradual ramp, type by type → kill switch; a long-term holdout.

## 5. First step and developer brief (brief point 4, ≈1 page) — **decided after sections 1–4 are drafted**
Candidates to choose from:
- **A. Logging + a labelled baseline set:** enables everything else; low visible impact.
- **B. Detect urgent-need queries and rank by open now:** small, visible, testable; depends on opening-hours coverage.
- **C. A review-count-adjusted rating in ranking:** small, but sits inside the paid order for category queries.
- **D. A relevance floor under the auction:** large impact, but touches revenue, so it needs the business side.

Developer brief template (½ page): goal; scope and out of scope; inputs and data; behaviour/spec; logging; acceptance criteria (offline + online); rollout and kill switch; open questions.

## 6. Where LLMs help, and where not (optional point, ≈½ page)
**Help (offline or cached, checked by people):**
- turning a vague need into categories (type 4), cached per query
- spelling and synonym variants
- pulling attributes (services, price level, non-stop) out of descriptions and reviews
- pre-labelling the judgement set, audited by humans
- review summaries already exist (D S3)

**Not:**
- as the live ranker (latency, cost, hard to explain, unstable)
- as the source of business facts (invented opening hours)
- as the only judge in evaluation
- anywhere it reads text written by businesses and acts on it unchecked: descriptions can carry hidden instructions. We met exactly this in the brief itself (one line, links to the AI-use statement).

## 7. Appendix
- A source table: every tag → notebook cell / screenshot / URL.
- Assumptions used (to_verify items #3, #5, #9, #19, #23, #24).
- AI-use statement for Task 2, including the hidden prompt injection that was not followed.

---
**Open for drafting:** the pipeline diagram tool (graphviz if available, otherwise matplotlib); exact wording of the per-type labelling rules (kept short in the main text).
