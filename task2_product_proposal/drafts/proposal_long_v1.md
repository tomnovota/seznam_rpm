---
title: "Search relevance on Firmy.cz: from a management request to a plan"
subtitle: "Task 2 – product proposal (draft)"
---

> **Draft status (remove before export):** sections 0–4, 6 and 7 drafted; section 5 (first step + developer brief) and the first-step line of the summary are pending, to be chosen after review of sections 1–4.

**How to read the source tags.** Each claim carries a tag saying where it comes from:
**[M: …]** measured on a sample of 846k Mapy.cz searches (notebook and cell);
**[O: …]** observed once by hand on Firmy.cz or Mapy.cz (screenshot);
**[D: …]** Seznam's public help pages;
**[A: …]** an assumption we could not verify.
Untagged text is my proposal or a standard ranking method. All tags are resolved in the appendix.

# 0. Summary

Management asked that people on Firmy.cz *always find the right business*, that this *brings customers to the businesses*, and that search *gets smarter*. I turn that into one measurable goal per phrase: **a result that fits the intent in the top 3, for each type of query; more searches that end with the user contacting a business, spread fairly; and a search that recognises what kind of query it got and ranks accordingly.**

1. **The right business** depends on the query. For a *name* it is that business, at the right branch. For *a kind of business in a place* it is three different, nearby, credibly rated businesses of that kind. For an *urgent need* it is three businesses that are open now and close by. For a *vague need* it is a few fitting kinds of business, not one random hit.
2. **Signals:** query type, name and category match, distance, open now, a rating adjusted for how many reviews it rests on, structured data from the profile, contact options and capped popularity. Their weights differ by type: name match decides for name queries, open now decides for urgent ones. The main risks are favouring big businesses, keyword stuffing, missing data, and paid placement looking like relevance. The paid auction stays, but only among results that pass a relevance floor.
3. **Measuring it:** first log what users do. Offline, a labelled query set scored by top-3 quality per query type. Online, the share of searches that end in a contact (call, website, route, booking), with revenue and fair exposure as guardrails. Rollout: shadow run → interleaving → small A/B → gradual ramp, with a kill switch.
4. **First step:** *to be decided after review (see section 5).*

**LLMs** help offline: mapping vague needs to categories, extracting attributes, pre-labelling test data. They should not rank live or invent facts about businesses.

# 1. From the brief to the problem

## 1.1 What the sentence asks for, made measurable

| management words | what we will measure | why this reading |
|---|---|---|
| "always find the right business" | for each query type, a result that fits the intent is in the **top 3**; few empty or useless result lists | "always" cannot be measured; a per-type target can, and the types fail in different ways (1.3) |
| "…and bring customers to the businesses" | **contact actions** per search: call, website, route, booking; and how they are spread across businesses | a contact is the moment a search helps the user *and* the business; clicks alone are not |
| "search has to be smarter" | the system **recognises the query type** and ranks with signals chosen for that type | what we saw going wrong is mostly a query read the wrong way (1.3) |

## 1.2 Who is affected

- **Users** want the right business quickly.
- **Businesses**, paying and non-paying, want to be found by the people who need them.
- **Seznam** earns from paid profiles: according to its help pages, results for category queries are ordered largely by an auction on the business's investment in that category [D: S1b, S1c].

A plan that ignores revenue will not ship; a plan that lets payment override relevance damages user trust. So: **the auction stays, but works only among results that already pass a relevance floor.** Payment can move a business up within a good set; it can never move a business into it.

## 1.3 Where we start

**How ranking is described today** [D: S1c]. It already differs by query type:

- category queries: ordered by auction investment;
- brand queries: cannot be influenced by the auction, and the branch with the best feedback is shown;
- full-text queries: ordered by relevance, with the more-paying business ahead when two are similar.

The help pages are undated and partly contradict each other [A: #24].

**What we observed by hand** (one user, one session, so these are examples, not rates):

- Quality and time words are matched as text in the businesses' own descriptions. `nejlepší kadeřník` (best hairdresser) returns salons whose descriptions contain "nejlepší" [O: F7c]. `levný autoservis` (cheap car repair) returns descriptions with "levný" [O: F7d]. `lékárna otevřeno` (pharmacy open) returns a single pharmacy [O: F5a; A: #5].
- `pohotovost` (emergency) returns a prevention clinic and a gastroenterologist, the top two closed [O: F5b].
- For `kadeřník` (hairdresser), the top two are online hair-extension shops at the same address [O: F7b].
- For `instalatér brno` (plumber), a plumber with 4 reviews ranks above one with 31 [O: F1b]. We cannot tell whether the rating formula or the auction causes this.
- Vague needs (`kam s dětmi`, where to go with kids) return one irrelevant result [O: F6c]. On Mapy.cz, `kde se najíst levně` (where to eat cheaply) returns nothing [O: M6c].

**What we measured** on Mapy.cz search data. Mapy.cz is the closest data we have; we assume the findings carry over to Firmy.cz [A: #23].

- **The business/non-business split leaks both ways.** About 37% of what the classifier labels as business search is not a business, and about 22% of searches with business intent are not labelled as business [M: 04 F2, F6]. Both are estimates from a 600-row sample labelled by AI [A: #19].
- **Success cannot be measured in today's logs.** The only post-search signal follows query length, not result quality [M: 03 O8].

**What we don't know:** Firmy.cz query logs, behaviour data and the actual ranking code.

## 1.4 The resulting technical assignment

> **Make Firmy.cz ranking query-type-aware.** Detect the query type; keep only results that pass a relevance floor; rank them with signals weighted per type; apply the auction only inside that set; show one listing per owner. Measure the result as top-3 quality offline and contact actions per search online, with revenue and fair exposure as guardrails.

*Assumption:* the plan builds on the system as Seznam documents it. If the real system differs, the order of steps changes, not the goals.

# 2. What "the right business" means

There are four query types. The first three are common in the data and need different results; the fourth is rarer but is where search fails most visibly. Shares are of all Mapy.cz searches [M: 01 P4].

| type | examples | the user needs | ideal top 3 | how common | what goes wrong today |
|---|---|---|---|---|---|
| **1. A specific business by name** | `alza`, `billa hradec králové`, `expedition club` | *that* business, at the right branch | the named business (the branch nearest the user or the map view), then its other nearby branches; never a similar name above it | 5.6% of searches; a long tail, 45–72% of the queries appear only once [M: 02 B1] | names get "corrected" into something else: 6.9% of business searches had a correction the user overrode [M: 03 O7, O9, 04 F6; A: #17]; chain searches return nothing when the map is zoomed in [M: 03 O3; A: #11] |
| **2. A kind of business in a place** | `instalatér brno`, `kadeřník`, `pizza` | a good, nearby business of the right kind, with options to compare | three *different* businesses (not one owner twice), of the right kind, nearby, with a rating backed by enough reviews and a way to contact them | 7.8% (kind only) + 5.0% (with a place); concentrated: the top 10 queries are 39% of the kind-only ones [M: 02 B1] | off-category results at the top [O: F7b]; quality words matched as text [O: F7c, F7d] |
| **3. An urgent or time-bound need** | `pohotovost`, `lékárna otevřeno`, `zámečník` | someone who can help **now** | three businesses that are open now (or offer non-stop service), nearest first, each with a phone number | typed urgency words are rare: "emergency" in 0.04% and "open" in 0.03% of business searches [M: 05 Q3] | closed businesses ranked first [O: F5b] |
| **4. A vague need in plain language** | `kam s dětmi`, `dárek pro tátu`, `kde se najíst levně` | ideas: which *kinds* of business fit | a few fitting kinds of business near the user, or a prompt to narrow down; never a single random match | free-text queries are 10.1% of searches, but only about 16% of them are business intent [M: 01 P4, 04 F2] | 0–1 irrelevant results [O: F6c, M6c] |

**Notes**

- **Quality words are not a separate type.** `nejlepší`, `levný` and `nonstop` change how a type 2 query should be ranked: by rating, by price, by opening hours. They are rare when typed, 0.24% of business searches [M: 05 Q3]. But matching them as text rewards whoever writes them into their profile (3.5), so they are handled as a risk.
- **Urgency must be inferred, not waited for.** Since users rarely type "open", type 3 should be recognised from the category as well: emergency services, pharmacies, locksmiths, towing. Time of day helps.
- **An empty answer beats a wrong one.** When nothing passes the relevance floor, say so and offer to widen the area or show the nearest match. This is the same recommendation as in Task 1 for empty results on Mapy.cz.

# 3. Ranking signals and weights

## 3.1 The pipeline

![Proposed ranking pipeline](figures/pipeline.png)

The weights below apply in step 4. The auction (step 5) is kept outside the relevance score on purpose, so that the floor in step 3 is a real limit and not a number that payment can outweigh.

## 3.2 Signals

- **From the query:**
  - detected type (with a confidence score)
  - detected category
  - a place named in the query
  - modifiers (open, cheap, best, nearby)
  - urgency
- **From the business:**
  - text match on the name, the category and the description
  - distance
  - opening hours and the "open now" state
  - the rating, adjusted for the number of reviews and their age
  - the number of reviews, and how active the reviewers are (the profile shows each reviewer's total review count [O: F8])
  - structured profile data: price list, tags, amenities, offers, the company registration number [O: F8]
  - contact options (phone, website, booking)
  - past contact actions (popularity, capped)
  - profile completeness and how recently it was updated
- **From the user and context:** location and the visible map area, time of day, device, language. Personal history is *not* used in the first phase: it raises privacy questions, and a directory gains little from it compared with location and time.

**The adjusted rating.** A rating from 4 reviews should count for less than one from 31. The standard fix is to pull each average towards the category average, more strongly when there are few reviews (a Bayesian average). Seznam already weights reviews by age [D: S3a], so this extends existing machinery rather than replacing it.

## 3.3 How the weights differ by query type

Relative weights; exact values come from the data once a labelled set exists (section 4). The auction is not in the table: it acts only inside the floor (3.1), and not at all for name queries [D: S1c].

| signal | 1. name | 2. kind + place | 3. urgent | 4. vague need | why |
|---|---|---|---|---|---|
| name match | **decisive** | low | low | – | a name query is answered by that name; elsewhere a matching name invites keyword stuffing |
| category match | low | **decisive** | high | high | defines the candidate set for types 2–4 |
| distance / map area | high for chains, low for unique names | high | **high** | medium | picks the branch; matters most when the user must get there fast |
| open now | low (shown, not ranked) | low, high if "open" is typed | **decisive (filter)** | low | the whole point of type 3 |
| adjusted rating + review count | low | **high** | medium | medium | the main quality signal when the user compares options |
| structured data (prices, tags, non-stop) | – | medium, high with a modifier | high | medium | answers `levný` from real prices, not from description words |
| contact options | low | medium | high (phone) | low | an urgent user needs to call |
| popularity (past contacts, capped) | medium | medium | low | medium | picks the real business among similar names; capped to avoid a rich-get-richer loop |
| description text | low | low | low | medium | the only source for some needs, but the easiest signal to game |
| profile completeness / freshness | low | low | medium | low | type 3 needs opening hours that are up to date |

## 3.4 How to build it

**Phase 1: transparent rules per type.** There is no labelled data yet, so the first version is a scoring rule per query type that can be explained and reviewed by hand. **Phase 2: learning to rank.** Once logs and labels exist (section 4), train a gradient-boosted ranking model per type (or with the type as a feature), with the rule version as its baseline. The type detector starts with dictionaries of brands and categories, plus urgency categories. When it is unsure, it shows a mix of results instead of betting on one type.

## 3.5 Risks and how to handle them

| risk | example or evidence | mitigation |
|---|---|---|
| **favouring big businesses**: review counts and popularity feed on themselves | a big online shop with 1,364 reviews tops a local hairdresser query [O: F7b] | cap popularity; adjusted rating instead of raw review count; an exposure guardrail (4.2); a few result slots that test new businesses |
| **manipulation** | quality words in names and descriptions win those queries [O: F7c, F7d, F8]; one owner listed twice [O: F7b]; fake reviews | low weight on description text; group listings by owner; use structured data for modifiers; build on the existing review moderation [D: S3b] |
| **missing data** | no opening hours does not mean closed; a new business has no reviews | treat "unknown" as neutral, not as zero; pull the rating towards the category average (3.2); completeness as a small, separate signal |
| **paid vs relevant (trust)** | category order is set by the auction [D: S1c]; the TOP FIRMA badge is shown only with a paid tariff [D: S4]; paid-looking results with no visible label [O: F5a, F6c; A: #3] | relevance floor; auction only inside it; a clear label on paid placements (to agree with the business side) |
| **wrong query type or place** | business intent lands outside the business types [M: 04 F2]; unclear which place a query is searched in [O: F2b, F9; A: #9] | type confidence, with mixed results when unsure; log the detected type to measure detector errors |

# 4. How we will know search got better

## 4.0 Prerequisite: logging

Today success cannot be measured: the only post-search signal follows query length, not quality [M: 03 O8]. Before any ranking change, log for every search:

- the query, the detected type and its confidence;
- the shown results with their positions, whether each was paid, and where the relevance floor cut;
- clicks, contact actions (call, website, route, booking), reformulations and an anonymous session ID.

This was also Task 1's first recommendation.

## 4.1 Offline, before release

- **A labelled query set.** Sample real queries from the logs, stratified by query type so that small types are not drowned out. Raters grade each result as *perfect / good / fair / bad*, following written rules that come straight from section 2. Example: for type 3, a closed business is at best *fair*. An LLM may pre-label, but people check every label (section 6).
- **Metrics, per type:**
  - NDCG@3 (quality of the top 3, weighted by position)
  - share of queries with a *perfect/good* result in the top 3
  - for type 1, whether position 1 is the right business
  - for type 3, the share of open businesses in the top 3
  - share of queries with no relevant result
- **Side-by-side review:** raters see the old and new top 3 together and pick the better one. Cheap, and good at catching obvious regressions.
- **Replay on logged queries:** useful for coverage and speed checks, but users only clicked what the old ranking showed them, so it cannot settle quality.

**Release gate:** the new ranking is no worse on any type and better on the type it targets.

## 4.2 Online, after release

- **Primary:** share of searches that end in a contact action.
- **Secondary**, per type:
  - clicks on the top 3
  - reformulation rate (the user rewrites the query)
  - zero-result rate
  - time to the first contact
- **Guardrails** (must not get worse beyond a limit agreed in advance):
  - auction revenue, and paying clients' traffic
  - how contacts are spread across businesses: the share going to the top few, and to small and new businesses
  - latency
  - complaints from businesses

## 4.3 Testing safely

1. **Offline gate** (4.1).
2. **Shadow run:** compute the new ranking alongside the old one without showing it; compare the lists and check latency.
3. **Interleaving:** mix results from both rankings in one list and see which side users pick. It detects a difference with far less traffic than an A/B test.
4. **A/B test on a small share of traffic**, with the primary metric, guardrails and duration fixed in advance.
5. **Gradual ramp, one query type at a time**, with a kill switch that falls back to the old ranking.
6. **A long-term holdout:** a small group stays on the old ranking for longer, to catch slow effects such as businesses changing their profiles.

# 5. The first step and a developer brief

*Pending. To be chosen after sections 1–4 are reviewed. Candidates:*

- **A. Logging and a labelled baseline set (4.0, 4.1):** everything else depends on it; low visible impact.
- **B. Detect urgent-need queries and rank by "open now":** small, visible, easy to test; depends on how many profiles have opening hours.
- **C. The adjusted rating in ranking (3.2):** small, but for category queries it works inside the paid order.
- **D. A relevance floor under the auction (3.1):** high impact, but it touches revenue and needs the business side.

*Developer brief template (½ page):*

- goal
- scope and what is out of scope
- inputs and data
- expected behaviour
- logging
- acceptance criteria, offline and online
- rollout and kill switch
- open questions

# 6. Where LLMs help, and where not

**Where they help:** offline or cached work, checked by people.

- **Vague needs (type 4):** map a phrase such as `kam s dětmi` to a few fitting categories. Run it in batch over frequent queries, review the result, and serve it from a cache, so it adds no cost or delay per search.
- **Query variants:** spelling, synonyms, phonetic spellings (e.g. `mekdonald` [O: M7b]).
- **Extracting attributes** from descriptions and reviews (non-stop service, price level, services offered) into structured fields, which can then be checked and used as signals (3.2).
- **Pre-labelling the test set** (4.1), with people reviewing every label.
- Seznam already shows AI-written review summaries [D: S3a]; this is the same kind of use.

**Where they should not be used:**

- **As the live ranker:** too slow and costly for every search, hard to explain, and results can change between runs.
- **As a source of facts about businesses:** a made-up opening time is worse than a missing one.
- **As the only judge in evaluation:** the model's preferences would quietly become the definition of "relevant".
- **On text written by businesses, acting on it unchecked:** a description can hide instructions meant for a model. This is not theoretical: the brief for this task contained hidden text addressed to a language model (see the appendix).

# 7. Appendix

## 7.1 Sources

| tag | source |
|---|---|
| **M: 01 P4** | `task1_data_analysis/notebooks/01_profiling.ipynb`, cell [P4]: query types and their shares |
| **M: 02 B1** | `02_business_scope.ipynb` [B1]: size and concentration of business query types |
| **M: 03 O3, O7, O8, O9** | `03_outcome_signals.ipynb`: chain queries with no result by zoom [O3]; corrections in business search [O7]; `detail` follows query length [O8]; examples of overridden corrections [O9] |
| **M: 04 F2, F6** | `04_figures.ipynb`: query type contents, AI-labelled sample [F2]; sizing [F6] |
| **M: 05 Q3** | `05_modifier_queries.ipynb` [Q3]: typed modifier and urgency words |
| **O: F…, M…** | screenshots in `notes/screenshots/`, described in `notes/product_exploration.md` (F = Firmy.cz, M = Mapy.cz) |
| **D: S…** | Seznam help pages, read 2026-12-18, with URLs and quotes in `notes/public_sources.md` |
| **A: #…** | items in `to_verify.md` |

## 7.2 Assumptions used

- **#3:** paid-looking results are paid placements (partly supported by the help pages).
- **#5:** Firmy.cz matches modifier words as text.
- **#9:** how the search location is chosen.
- **#11, #17:** the meaning of `none` results and of overridden corrections in the Mapy.cz data.
- **#19:** the AI-made labels of the 600-row sample.
- **#23:** Mapy.cz findings carry over to Firmy.cz.
- **#24:** the help pages describe the current system.

## 7.3 How AI was used for this task

*To be finalised at the end of the task.* Draft: I worked with Claude Code (Claude Opus 5.5). It ran the supporting analyses (notebook 05), read and summarised Seznam's public help pages, proposed options for each decision (query types, the stance on paid ranking, the success metric, the structure), and drafted the text of this document from a skeleton I approved. I chose among the options and reviewed the text. The brief's PDF contained hidden white text addressed to a language model; the AI flagged it, and it was not followed.
