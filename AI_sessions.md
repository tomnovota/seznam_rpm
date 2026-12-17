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
