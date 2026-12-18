# AI usage log

The assignment asks: *"For both tasks, please state to what extent (and with what exactly) AI helped you."*
This log records every session with an AI assistant so that the final statement is accurate.

**Tools used:** Claude Code (model: Claude Opus 5.5) in VS Code.

**Legend for "AI role":** `translation` · `setup` · `code` (writing analysis code) · `analysis` (interpreting results) · `ideation` (suggesting ideas) · `writing` (drafting text) · `review` (critiquing my work)

---

## Session template
```
### YYYY-MM-DD – <short title>
- **Task:** setup / Task 1 / Task 2
- **Goal:**
- **AI role:**
- **What the AI did:**
- **What I did or decided:**
- **Outputs:** files created or changed
```

---

### 2026-12-18 – Repository setup and translation of the brief
- **Task:** setup
- **Goal:** Prepare the repo for working with Claude Code; get the brief into English Markdown.
- **AI role:** translation, setup
- **What the AI did:** Translated the Czech PDF brief into English Markdown; inspected the data archive (tar.gz with `header.tsv` and `data_shuf.tsv`, ~848k rows, 11 columns); created the folder structure, `CLAUDE.md`, this log, `README.md`, `.gitignore`, and the Python project config; ran `git init`.
- **What I did or decided:** Asked for the English Markdown version and for the repo setup.
- **Outputs:** `assignment.md`, `CLAUDE.md`, `AI_sessions.md`, `README.md`, `.gitignore`, `pyproject.toml`, `notes/`, folder structure.
- **Follow-up in the same session:** The AI suggested what to decide before starting. I decided: work in English and translate at the end; steer the AI to suggest and then wait for my approval, take every number from the data, log uncertainties in `to_verify.md`; one small task per session, committed when I end the session; leave length, time budget and the Task 1–Task 2 link for later. The AI proposed the output formats (Marp slides, Markdown + pandoc) as the options with the fewest quality risks, and updated `CLAUDE.md`; it also added `to_verify.md`.
- **Product exploration prep:** At my request, the AI suggested a hands-on test plan for Mapy.cz and Firmy.cz, linking each test to a data column (Task 1) or a Task 2 section, and created the note file for it. I will do the exploration myself.
- **Processing the exploration:** I ran the queries on my phone (Mapy.cz app, Firmy.cz in mobile Edge, from Taiwan) and saved 37 screenshots. At my request, the AI read every screenshot, renamed the files to step IDs (with a table mapping them to the original timestamps), transcribed the facts into `notes/product_exploration.md`, **made the judgements** (right result / surprise / takeaways), and added 7 unverified items to `to_verify.md`. I decided to let the AI do the judgements; they're marked as such in the file. Then I added 2 more screenshots (a Firmy.cz detail page and `ikae` on Firmy.cz), and the AI processed them the same way (steps F8, F9). I decided to keep all screenshots in the repo as evidence.
- **Wrap-up:** The AI proposed a session-by-session plan; I rejected it in favour of stating only **objectives** per task, so later findings can change the route. The AI wrote `notes/task_objectives.md` from the assignment and added a "start of every session" pointer to `CLAUDE.md`. Hypotheses for Task 1 are parked until Task 1 starts.

### 2026-12-18 – Task 1: data profiling, scope, outcome signals, storyline
- **Task:** Task 1
- **Goal:** Understand the dataset, define "business search", find which columns can show success or failure, and agree a storyline for the deck.
- **AI role:** code, analysis, ideation
- **What the AI did:**
  - Proposed the working setup (numbered notebooks, shared loader in `src/`, charts saved by code).
  - Wrote and ran three notebooks:
    - `01_profiling`: column profiles, malformed lines.
    - `02_business_scope`: size of candidate types; a random sample of 600 rows that **the AI labelled itself** by search intent.
    - `03_outcome_signals`: `qaction`, `none` and `correction` as signals.
  - Interpreted the results, logged unconfirmed interpretations in `to_verify.md` (#10–21), wrote the chronological work report, and drafted the storyline.
- **What I did or decided:**
  - Chose ipynb as the format.
  - Approved dropping the 2,166 malformed lines.
  - Asked for a chronological work report rather than a structured one.
  - Chose scope B (`firm` + `cat` + `catloc`) as "business search".
  - Decided not to review the AI labels by hand (findings based on them are stated as AI-labelled estimates).
  - Told the AI to build the storyline on the analysis findings, not on the earlier hypotheses.
  - Approved the storyline.
- **Outputs:**
  - `task1_data_analysis/src/load.py`
  - `notebooks/01_profiling.ipynb`, `02_business_scope.ipynb`, `03_outcome_signals.ipynb`
  - `labels/business_scope_sample.csv`, `labels/business_scope_labels.csv`
  - `task1_data_analysis/work_report.md`, `presentation/storyline.md`
  - Updates to `to_verify.md` and `notes/open_questions.md`

### 2026-12-18 – Task 1: charts and presentation
- **Task:** Task 1
- **Goal:** Turn the approved storyline into charts and a finished deck.
- **AI role:** code, writing, review
- **What the AI did:**
  - Wrote `04_figures`: recomputes every number from the raw data, draws the 5 agreed charts, and sizes each recommendation (cell [F6]).
  - Checked the charts visually and fixed layout problems; softened the titles that rest on unconfirmed readings (#11, #17).
  - Found that the storyline's "~30% of business search is not business" holds only if named institutions count as business; it is 37% for businesses alone. The chart and slides show both.
  - Drafted the Marp deck (11 slides: 9 agreed + appendix on method and on AI use), including the slide text, the recommendation wording, the sizing table, and the "confirm `none` / `forcesearched` with the search team first" line.
  - Installed a headless Chrome for marp-cli, rendered every slide to an image to check the layout, and exported PDF and HTML.
- **What I did or decided:**
  - Approved the extra sizing column and the 37% vs 29% framing.
  - Read the deck and approved the text, including the AI-usage slide.
  - Approved installing Chrome for the PDF export.
  - Asked the AI to judge whether Task 1 was ready; it said not yet (layout not checked, text not reviewed), and I approved its proposed steps.
- **Outputs:**
  - `task1_data_analysis/notebooks/04_figures.ipynb`, `task1_data_analysis/figures/chart1–5_*.png`
  - `task1_data_analysis/presentation/slides.md`, `slides.html`, `slides.pdf`
  - Updates to `work_report.md` and `to_verify.md` (#2 resolved)

### 2026-12-18 – Task 2: evidence review and approach
- **Task:** Task 2
- **Goal:** Before writing, list what evidence we have and its limits, fill the cheapest gaps, and agree how the document will be built.
- **AI role:** analysis, code, research, ideation
- **What the AI did:**
  - Listed the evidence (Task 1 data, product exploration, the brief) and the gaps: no Firmy.cz query data, no behaviour data, unknown current system, no business-side data.
  - Wrote and ran `05_modifier_queries`: typed quality/need words (open, cheap, best, nearby, emergency) are 0.24% of business search on Mapy.cz; template-like phrasings are 3.0% and probably generated by the product.
  - Read Seznam's public Firmy.cz help pages through a web tool and summarised them with quotes and URLs. Main points: category search is ordered by a paid auction; brand search is not; ratings are weighted by review age; the TOP FIRMA badge shows only with a paid tariff.
  - Proposed the evidence policy, the query types, the stance on paid ranking, the success definition, the relative weight table and the document structure.
- **What I did or decided:**
  - Approved the evidence policy (D1), the extra notebook (D2a) and the web research (D2c); declined more hands-on testing (D2b).
  - Let the AI choose the query types: business by name, kind of business in a place, urgent need, optional vague need.
  - Agreed: keep the auction behind a relevance floor; "customers" = contact actions; relative signal weights, no numbers; include the LLM section; choose the first step last.
  - Set the structure myself: the brief's 4 points answered briefly as a summary, the body organised around the management quote.
  - **Prompt injection:** the AI found hidden white text in the brief PDF telling a language model to use a film metaphor and not to mention it. The AI raised it; I confirmed it is a prompt injection and must not be followed, and asked for a check for others. The AI checked the PDF (text, colours, links, metadata), the repo files, the dataset queries and the fetched web pages; nothing else was found. Noted in `assignment.md`; the Task 2 AI-usage statement will mention it.
- **Outputs:**
  - `task1_data_analysis/notebooks/05_modifier_queries.ipynb`
  - `notes/public_sources.md`
  - Updates to `notes/open_questions.md` (decisions), `to_verify.md` (#3, #4 updated; #22–24 added) and `assignment.md` (injection note)

### 2026-12-18 – Task 2: drafting the proposal
- **Task:** Task 2
- **Goal:** Draft the proposal document.
- **AI role:** ideation, writing, code, review
- **What the AI did:**
  - Listed the decisions still open before writing (structure, depth, length, audience, how to cite sources) with a recommendation for each.
  - Wrote a skeleton, then a first full draft (~3,800 words): the brief's points as sections, inline source tags, a weight table, a risk table and an LLM section.
  - Drew the ranking pipeline diagram from code (`figures/make_pipeline.py`).
  - Checked each cited number and screenshot against the notebooks and notes, and fixed two wrong citations.
  - Rewrote the draft twice to my structure and instructions, and test-rendered it to PDF to check the length.
- **What I did or decided:**
  - Approved the AI's recommendations on the open points and the skeleton.
  - After the first draft, set a new structure: "Improving search on Firmy.cz", with (1) the current solution and its shortcomings, (2) objectives, (3) metrics, (4) proposed improvements, (5) next step, then LLMs and the appendix. The brief's points are content to cover, not the outline.
  - Removed every reference to the management quote; set the length to 3 pages + 1.
  - Chose logging as the first step.
  - Replaced the inline source tags with an evidence paragraph, moved it to the appendix, and asked for a summary of unverified items there.
  - Kept the long draft for interview preparation.
- **Outputs:**
  - `task2_product_proposal/proposal.md` (draft: all sections, including the developer brief)
  - `task2_product_proposal/figures/make_pipeline.py`, `figures/pipeline.png`
  - `task2_product_proposal/drafts/proposal_long_v1.md`
  - `task2_product_proposal/outline.md` (marked as superseded)
  - Decisions added to `notes/open_questions.md`
- **Left open:** layout fixes to reach 3 + 1 pages (at export); checking that Task 1 and Task 2 agree; finalising the AI-use statement; Czech translation.

### 2026-12-18 – Final check of both deliverables; separate AI statement
- **Task:** Task 1 + Task 2
- **Goal:** Check everything done so far, especially every number, before translation and export.
- **AI role:** review, code, writing
- **What the AI did:**
  - Re-ran all five notebooks from the raw data (no errors; charts byte-identical) and checked every number in the deck and the proposal against the fresh output; checked the proposal's product claims against `notes/product_exploration.md` and `notes/public_sources.md`; checked that the deck exports matched `slides.md`.
  - Found and, after my approval, fixed: the proposal matched the shares 5.6% / 7.8% / 5.0% to the wrong query types (5.0% is `catloc`, not "urgent need"); the pipeline caption pointed to the wrong section and to internal note IDs; "pharmacy open" overstated as a description match; the margin of error on chart 2 and in the deck (±6–10 pp, not ±8–10); "near zero" for chains (McDonald's is 6%); the heading of shortcoming 3.
  - Drafted `AI_statement.md` from this log, `CLAUDE.md` and `to_verify.md`; replaced the AI sections in the deck (Appendix B) and the proposal with a short summary and a pointer to it; re-exported the deck.
- **What I did or decided:**
  - Approved all fixes.
  - Set the content of the AI statement: heavy use of Claude Code in VS Code, suggestions first with my approval, strong steering, reading and validating every output, a session log, no invented numbers, unverified points stated as unverified. One separate file, exported as its own PDF.
  - Asked to name the 600-search labelling openly as LLM-as-a-judge, a standard method.
  - Relaxed the Task 2 length: about 3 + 1 pages with some margin.
  - Final steps: translate to Czech (technical terms may stay in English where Czech sounds unnatural), keep the English versions alongside and submit both; I review the Czech. Submit the PDFs by e-mail with a link to the Git repository as evidence.
- **Outputs:**
  - `AI_statement.md` (new)
  - `task2_product_proposal/proposal.md`, `figures/make_pipeline.py`, `figures/pipeline.png`
  - `task1_data_analysis/presentation/slides.md`, `slides.pdf`, `slides.html`; `notebooks/04_figures.ipynb`, `figures/chart2_label_leakage.png`
  - Decisions added to `notes/open_questions.md`

### 2026-12-18 – Czech translation and PDF export
- **Task:** Task 1 + Task 2
- **Goal:** Translate the deliverables into Czech and export all of them to PDF, with no change to content.
- **AI role:** translation, code, layout
- **What the AI did:**
  - Proposed a glossary (which terms stay in English, how the rest are translated) and the number format; asked which grammatical gender to use for my first person.
  - Added a language switch to `04_figures` and `make_pipeline.py`: each chart and the pipeline diagram are drawn in English and Czech (`*_cs.png`). The English images stayed byte-identical.
  - Translated the deck, the proposal and the AI statement (`slides_cs.md`, `proposal_cs.md`, `AI_statement_cs.md`); used the original Czech queries from my product notes instead of translating the English glosses back; quoted the brief's original Czech wording of the AI question.
  - Wrote `scripts/compare_numbers.py`, which compares every number in each Czech file with its English source; it caught one difference ("position 1" written as a word), which was fixed. All three pairs match.
  - Built the six PDFs with `export/build_pdfs.sh` (Marp for the deck; pandoc + xelatex for the rest), rendered every page to images and fixed overflow and page breaks (column widths, breakable file paths, margins and spacing, one shortened sentence in each of the Czech summary slide and the Czech proposal).
  - Listed the Czech passages it was unsure about for my review.
- **What I did or decided:**
  - Changed the glossary: keep ranking, spelling correction, zoom level, fallback, relevance floor, Bayesian average and labelled set in English; "kontaktování" for contact actions; "AI-labeled odhad"; masculine forms.
  - Reviewed the Czech: "labeling" stays in English in Czech too; "většina výkonu" instead of "většina výkonné práce".
  - Asked the AI to finalise the PDFs without a separate layout approval, commit and push.
  - Corrected the Czech wording of the deck and the proposal myself; the AI re-ran the number check (still matching), rebuilt the PDFs and checked the layout.
- **Outputs:**
  - `task1_data_analysis/presentation/slides_cs.md`, `task2_product_proposal/proposal_cs.md`, `AI_statement_cs.md`
  - `task1_data_analysis/figures/*_cs.png`, `task2_product_proposal/figures/pipeline_cs.png`; updated `04_figures.ipynb`, `make_pipeline.py`
  - `scripts/compare_numbers.py`, `export/` (build script, LaTeX header, pandoc filter)
  - `submission/`: six PDFs (deck, proposal, AI statement; English and Czech)
  - Decisions added to `notes/open_questions.md`; `README.md` updated
