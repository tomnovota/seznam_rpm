---
title: "Improving search on Firmy.cz"
---

# 1. The current solution and its shortcomings

**How ranking works today.** According to Seznam's help pages, ranking depends on the type of query:

- **category queries:** ordered by the business's auction investment in that category;
- **brand queries:** not affected by the auction;
- **full-text queries:** ordered by text relevance, with payment deciding between similar results.

Ratings are weighted by review age, and reviews are moderated.

**Shortcomings**

1. **Need words are matched as text.** Searches for "best hairdresser" and "cheap car repair" return businesses whose name or description contains those words; "pharmacy open" narrows to a single pharmacy instead of showing the ones open now. Anyone who writes the words into their profile wins.
2. **Urgent needs get closed businesses.** For "emergency", the top two results are closed and are not emergency services.
3. **Weak results top category queries.** For "hairdresser", the top two are hair-extension e-shops at one address. A plumber with 4 reviews ranks above one with 31; we can't tell whether the rating or the auction causes it.
4. **Vague needs fail.** "Where to go with kids" returns one irrelevant result. On Mapy.cz, "where to eat cheaply" returns nothing.
5. **Queries are misread.** On Mapy.cz, an estimated 22% of business-intent searches are not recognised as business search, and 37% of what is labelled business search is not a business.
6. **Success cannot be measured.** The Mapy.cz logs have no signal of whether a search helped.

The common cause: search does not recognise the need behind a query. And where the auction sets the order, payment can outweigh relevance.

# 2. Objectives

1. **The right business in the top 3, for each type of query** (defined in the table below).
2. **More searches end with the user contacting a business** (call, website, route, booking), with contacts spread fairly, not only to the largest or paying businesses.
3. **Keep the paid model, behind a relevance floor:** the auction orders only results that already fit the query. Payment moves a business up within a good set, never into it.

| query type | the user needs | ideal top 3 |
|---|---|---|
| **A business by name** (`alza`, `billa hradec králové`) | that business, the right branch | the named business (the branch nearest the user or map view), then its other nearby branches; never a similar name above it |
| **A kind of business in a place** (`instalatér brno`) | a good one nearby, options to compare | three *different* businesses of that kind, nearby, with a rating backed by enough reviews and a way to contact them |
| **An urgent need** (`pohotovost`, `zámečník`) | help **now** | three businesses open now or non-stop, nearest first, each with a phone number |
| **A vague need** (`kam s dětmi`) | ideas for what kind of business | a few fitting kinds of business nearby, or a prompt to narrow down; never one random match |

On Mapy.cz, the product classifies 5.6% of searches as a named business, 7.8% as a kind of business and 5.0% as a name or kind plus a place; it has no label for urgent or vague needs. Need words ("best", "cheap", "open") modify the second type and are rarely typed: 0.24% of business searches. So urgency must also be inferred from the category (emergency services, pharmacies, locksmiths). **When nothing fits, say so** and offer a wider area, instead of filling the list.

# 3. Metrics

**Offline, before release.** A labelled set of real queries, stratified by type. Raters grade each result *perfect / good / fair / bad*, using rules taken from the table above; for an urgent need, a closed business is at best *fair*.

- Per type:
  - NDCG@3
  - share of queries with a good result in the top 3
  - position 1 correct (name queries)
  - share open now (urgent queries)
  - share with no relevant result
- **Gate:** no type gets worse, and the targeted type improves.

**Online, after release**, per query type:

- **Primary:** the share of searches that end in a contact action.
- **Secondary:** clicks on the top 3, reformulation rate, zero-result rate, time to the first contact.
- **Guardrails:** auction revenue and paying clients' traffic; how contacts are spread across businesses (the share going to the top few, and to small and new ones); latency.

**Testing safely**

1. Shadow run: compute the new ranking without showing it.
2. Interleaving, which needs little traffic.
3. A/B test on a small share of traffic, with metrics and duration fixed in advance.
4. Rollout one query type at a time, with a kill switch.
5. A long-term holdout.

None of the online metrics can be computed today, so logging comes first (section 5).

# 4. Proposed improvements

![](figures/pipeline.png)

**Signals and their weight per query type** (relative; exact weights are learned once labelled data exists):

| signal | name | kind + place | urgent | vague | why |
|---|---|---|---|---|---|
| name match | **decisive** | low | low | – | elsewhere it invites keyword stuffing |
| category match | low | **decisive** | high | high | defines the candidates |
| distance | high for chains | high | **high** | medium | picks the branch; urgency |
| open now | low | low (high if typed) | **filter** | low | the point of urgency |
| rating, adjusted for review count | low | **high** | medium | medium | main quality signal |
| structured data: prices, tags, non-stop | – | medium (high with a need word) | high | medium | "cheap" from real prices |
| contact options | low | medium | high (phone) | low | urgent users call |
| popularity, capped | medium | medium | low | medium | the real business among lookalikes |
| description text | low | low | low | medium | easy to game |

**Adjusted rating:** pull each rating towards the category average, more strongly when there are few reviews (a Bayesian average), so 4.9 from 4 reviews no longer beats 4.8 from 31. This extends Seznam's existing weighting by review age. **Structured data** (price lists, tags, amenities) is already on business profiles but did not seem to affect the searches I tried. Personal history is not used: it raises privacy questions, and location and time matter more for a directory.

**Build order:** transparent rules per query type first, so they can be checked by hand. Then learning to rank (gradient-boosted trees) once logs and labels exist. When the query type is uncertain, show mixed results.

| risk | mitigation |
|---|---|
| **Favouring big businesses:** reviews and popularity feed on themselves; an e-shop with 1,364 reviews topped "hairdresser" | adjusted rating, capped popularity, the contact-spread guardrail, a few slots that test new businesses |
| **Manipulation:** need words in names and descriptions; one owner listed twice; fake reviews | low weight on description text, one listing per owner, the existing review moderation |
| **Missing data:** no opening hours, no reviews yet | treat unknown as neutral, not zero; newcomers start at the category average |
| **Paid vs relevant:** auction-led order; the TOP FIRMA badge shown only with a paid tariff; paid-looking results without a label | relevance floor, auction only inside it, label paid placements (agree with sales) |

# 5. Next step: measure what users do

**Why first.** Every improvement above must be proven by the metrics in section 3, and none of them can be computed today. Logging:

- carries no risk to users or revenue;
- gives the baseline every later test compares against;
- shows which query types fail most, which decides the first ranking change.

**Developer brief: search outcome logging**

- **Goal:** for every Firmy.cz search (web and app), record what was shown and what the user did, so that contact rate, zero-result rate and reformulation rate can be computed per query type.
- **Events:**
  1. **search:** the query as typed and as executed (after correction or rewriting); the location used and its source (typed, location chip, device); filters and sort; the query type if detected; time; device; UI language; an anonymous session ID.
  2. **results:** per position, the business ID, whether it is paid (and the tariff), and whether it was a single item or a list; plus the total number of results.
  3. **interaction:** opening the detail page, and each contact action (call, website, route, booking or request), with its position.
- **Out of scope:** any change to ranking or the UI; user profiles.
- **Output:** a daily table, one row per search, with its results and interactions. The session ID rotates and is not linked to a login; retention as Seznam's privacy rules require (to confirm with legal).
- **Done when:**
  - search events match the server's request counts;
  - test sessions on web and app produce the expected events;
  - a dashboard shows the daily contact rate, zero-result rate and reformulation rate by query type and platform.
- **Open questions:**
  - What is logged already?
  - Can a call be tracked beyond the tap?
  - Can the existing ranking code log the query type?

**Then:** build the labelled set, measure the baseline, and pick the first ranking change from what fails most.

\newpage

# Where large language models help, and where not

**Help: offline or cached work, checked by people.**

- **Vague needs:** map a phrase like `kam s dětmi` to fitting categories. Run it in batch over frequent queries, review the output, and serve it from a cache: no extra cost or delay per search.
- **Query variants:** misspellings and phonetic spellings (`mekdonald`), synonyms.
- **Extracting attributes** from descriptions and reviews (non-stop service, price level, services) into structured fields usable as signals.
- **Pre-labelling the test set**, with people checking every label.
- Seznam already shows AI-written review summaries; these uses are of the same kind.

**Not:**

- **As the live ranker:** too slow and costly per search, hard to explain, unstable between runs.
- **As a source of facts about businesses:** a made-up opening time is worse than a missing one.
- **As the only judge of relevance:** its preferences would quietly become the definition of "relevant".
- **On text written by businesses, acted on unchecked:** a description can hide instructions meant for a model. The brief for this task contained such hidden text (see AI use below).

# Appendix

**Evidence behind this proposal.** It draws on three sources, none of them Firmy.cz's own logs, which I don't have access to:

- **Search data from Mapy.cz:** 846k searches, analysed in Python. Mapy.cz is a different product, so its figures are taken as indicative for Firmy.cz, not as exact.
- **Searches I ran by hand** on Firmy.cz and Mapy.cz in one session. These are examples, not rates.
- **Seznam's public help pages** on Firmy.cz, which describe how ranking and reviews work.

**What is not verified**

- **The help pages may be out of date.** They are undated and partly contradict each other: on ranking factors, and on how the overall rating is computed.
- **Mapy.cz findings may not carry over to Firmy.cz.** The products differ: Mapy.cz searches follow the visible map, while Firmy.cz uses a location chip.
- **Hand-run searches:** one user, one session, from abroad, with a location chip set to Brno. The examples show that a problem exists, not how common it is. That need words are matched as text is inferred from three searches.
- **The 22% / 37% estimates** come from 600 searches labelled by an LLM as the judge (LLM-as-a-judge), not checked one by one by a person.
- **The meaning of the Mapy.cz log fields** (e.g. whether a search ended in a detail view) is inferred from the data, not documented.
- **Results with extra buttons or logos are probably paid.** The help pages say paid profiles get a logo and contact buttons; no explicit "ad" label was found.

**Where the numbers come from** (notebooks in `task1_data_analysis/notebooks/`)

| number | source |
|---|---|
| 846k searches; named business 5.6%, kind of business 7.8%, name or kind + place 5.0% of searches | `01_profiling`, cells P1, P4 |
| 22% of business intent not recognised as business; 37% of business-labelled searches are not a business | `04_figures`, cells F2, F6 |
| no success signal in the logs | `03_outcome_signals`, cell O8 |
| need words in 0.24% of business searches | `05_modifier_queries`, cell Q3 |

- Hand-run searches: screenshots in `notes/screenshots/`, described in `notes/product_exploration.md`.
- Help pages: napoveda.firmy.cz, read on 2026-12-18. Quotes and URLs are in `notes/public_sources.md`.

**How AI was used.** I used Claude Code (Claude Opus 5.5) in VS Code heavily: it ran the supporting data analyses, summarised Seznam's public help pages, proposed options for each decision and drafted this text. It worked under my rules: it proposes and I approve, every number comes from re-runnable code, and anything unverified is listed as such (above); I set the structure, made the decisions, including the first step, and validated the text. The full statement is in `AI_statement.md`.
