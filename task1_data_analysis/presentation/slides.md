---
marp: true
paginate: true
size: 16:9
title: Business search on Mapy.cz – what the query data shows
style: |
  section { font-family: "DejaVu Sans", sans-serif; font-size: 24px; color: #191919; padding: 40px 56px; }
  h1 { font-size: 36px; color: #191919; margin-bottom: 12px; }
  h2 { font-size: 26px; color: #191919; }
  .label { font-size: 16px; color: #666666; text-transform: uppercase; letter-spacing: 0.06em; margin: 0 0 4px 0; }
  .rec { background: #eef5fd; border-left: 6px solid #257de0; padding: 8px 14px; font-size: 19px; margin-top: 4px; line-height: 1.35; }
  .note { font-size: 16px; color: #666666; }
  table { font-size: 19px; }
  th { background: #f2f2f2; }
  section.chart img { display: block; margin: 0 auto; }
  section.lead h1 { font-size: 44px; }
  footer { font-size: 13px; color: #999999; }
footer: "Task 1 · Mapy.cz business search · sources: task1_data_analysis/notebooks"
---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Business search on Mapy.cz: what the query data shows

What business search looks like today, where it fails visibly, and what to focus on first

<br>

<span class="note">Based on 846,572 search queries from Mapy.cz. Every number comes from the notebooks in `task1_data_analysis/notebooks/` and can be re-run.</span>

---

# Summary

**Findings**
1. **Business search is 18% of all searches**, in two shapes: category searches repeat a few queries; searches for a named business are a long tail.
2. **The "business" label leaks.** 37% of what is labelled business is not a business; about 22% of business-intent searches are not labelled business at all *(AI-labelled estimate)*.
3. **Chain searches appear to come back empty when the user is zoomed in:** 17–20% at zoom 13–18, under 5% when zoomed out.
4. **In "name + place" searches, users appear to reject the spelling correction** 16% of the time, 4–6× more than elsewhere.
5. **There is no column that shows success.** The only outcome column tracks how specific the query is.

**Focus, in order:** ① measure success → ② fall back when the visible area is empty → ③ protect business names from correction → ④ route business intent to business ranking

---

# Data and caveats

| Topic | Detail |
|---|---|
| **Data** | 846,572 searches, 11 columns. 2,166 broken lines (0.26%) dropped. |
| **Missing** | No timestamp, user ID or session ID: no funnels, no repeat-search analysis, no trends. One row is taken to be one search. |
| **"Business search"** | Rows the product classified as `firm` (named business), `cat` (kind of business) or `catloc` (name or kind + place): **155,655 rows, 18.4%**. Chosen because it is the only definition that can be applied to every row. |
| **Column meanings** | There is no data dictionary. `query_type`, `qaction` and `correction` were read from their values; the interpretations used here are flagged on each slide. |
| **AI labels** | One finding uses 600 searches labelled by AI by intent, not reviewed by hand. It is shown as an estimate. |

<span class="note">Sources: 01_profiling [P1], [P3], [P4]; 02_business_scope [B1], [B6]. Open assumptions: to_verify.md #10, #11, #17, #18, #19.</span>

---

<!-- _class: chart -->

<p class="label">Finding 1 · Size and shape</p>

![h:430](../figures/chart1_query_concentration.png)

<div class="rec"><b>So what:</b> two different problems. For <b>category</b> searches, ranking a small head of queries well (restaurace, ubytování, lékárna…) covers much of the traffic. For <b>named</b> searches, 45–60% of rows are queries seen only once: the job is to find that one business at all, so it cannot be tuned query by query.</div>

---

<!-- _class: chart -->

<p class="label">Finding 2 · Query understanding</p>

![h:430](../figures/chart2_label_leakage.png)

<div class="rec"><b>So what:</b> about 22% of business-intent searches (~26,800 rows) are classified <code>none</code> or <code>text</code>, so they probably never reach business ranking; meanwhile a third of <code>cat</code> is parking, playgrounds and trip tips. <b>Improve query understanding</b> before tuning ranking. <i>Estimate from AI labels.</i></div>

---

<!-- _class: chart -->

<p class="label">Finding 3 · Empty results</p>

![h:430](../figures/chart3_chain_none_by_zoom.png)

<div class="rec"><b>So what:</b> a user zoomed into a town who types "lidl" seems to get nothing when no branch is on screen. <b>When the visible area is empty, widen the search or show the nearest branch.</b> At least 3,171 business searches end as <code>none</code> (2.0% of business search). <i>Rests on the reading of <code>none</code>, to be confirmed with the search team.</i></div>

---

<!-- _class: chart -->

<p class="label">Finding 4 · Spelling correction</p>

![h:410](../figures/chart4_forcesearched_by_type.png)

<div class="rec"><b>So what:</b> the overridden queries are mostly local business names plus a place, e.g. <i>alphega lékárna jičín</i>, <i>cake bar na poříčí</i>, <i>opava servis přibyla</i>. The speller "corrects" names it doesn't know. <b>Don't correct words that match a business name in the index.</b> 10,677 overridden corrections in business search (6.9%). <i>Rests on the reading of <code>forcesearched</code>.</i></div>

---

<!-- _class: chart -->

<p class="label">Finding 5 · Measurement</p>

![h:430](../figures/chart5_detail_by_specificity.png)

<div class="rec"><b>So what:</b> <code>detail</code> is high when a long, specific query leads straight to one place, and near zero for chains, whose result is a list of branches. That is not failure. <b>We cannot tell today whether a business search succeeded.</b> Log result clicks, the clicked position, actions (route, call, website) and a session ID, then define a success metric.</div>

---

# What to focus on, in order

| # | Focus | Why (finding) | Size in this data |
|---|---|---|---|
| **1** | **Measure success:** log clicks, clicked position, actions and session ID; agree one success metric | No column shows success (5) | all 155,655 business searches (18.4%) |
| **2** | **Empty-area fallback:** widen the search or show the nearest branch | Chain searches empty when zoomed in (3) | ≥ 3,171 searches, 2.0% of business search (lower bound) |
| **3** | **Protect business names from spelling correction** | Users reject corrections of name + place (4) | 10,677 searches, 6.9% (6,933 in `catloc`) |
| **4** | **Route business intent to business ranking** | ~22% of business intent typed `none`/`text` (2) | ~26,800 searches *(AI-labelled estimate)* |

**Why measurement first:** without a success metric we can't tell whether 2–4 work, or which of them matters most.
**Before building 2 and 3:** confirm with the search team what `none` and `forcesearched` mean. That is cheap and could change both recommendations.

<span class="note">Sizes: 04_figures [F6]. Rows are counted in this dataset; it is not known what period or sampling it covers.</span>

---

# Appendix A: method and open assumptions

**Method:** 4 Python notebooks, re-runnable top to bottom: `01_profiling` → `02_business_scope` → `03_outcome_signals` → `04_figures`. Cell IDs in square brackets point to the cell behind each number.

**Interpretations used in this deck (not confirmed, see `to_verify.md`)**
- **#10** `qaction = detail` = the search went straight to one place, not a click in a list *(strong evidence: 03 [O5], [O8])*
- **#11** `query_type = none` = nothing found, for chains likely nothing in the visible area *(03 [O3])*
- **#17** `correction = forcesearched` = the user insisted on the original spelling *(03 [O7], [O9])*
- **#18** each row is a separate search (9.2% of rows are exact duplicates) *(01 [P3])*
- **#19** 600 sample searches labelled by AI by intent; not reviewed by hand; ±8–10 pp per type *(02 [B5])*

---

# Appendix B: how AI was used

**Tool:** Claude Code (Claude Opus 5.5) in VS Code. Full log: `AI_sessions.md`.

| AI did | I did |
|---|---|
| Translated the brief; set up the repo | Set the working rules: AI proposes, I approve; no number without code |
| Wrote all analysis code and the charts | Chose the scope of "business search" (`firm` + `cat` + `catloc`) |
| Labelled the 600-search sample by intent (not reviewed by hand) | Decided to use the labels as an estimate only |
| Proposed interpretations of columns, logged as unconfirmed | Decided to build the story on the data, not on my earlier product exploration |
| Drafted the storyline and the slide text | Approved the storyline, the charts and the recommendations |

**Extent:** AI did most of the execution (code, labelling, first drafts). Scope, judgement calls and the final message are mine.
