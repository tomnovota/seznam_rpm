# How I used AI in this assignment

The brief asks for both tasks: *to what extent, and with what exactly, did AI help?*

**In short:** I used AI heavily, as a working tool, under strict control. I worked with **Claude Code (model Claude Opus 5.5) in VS Code** throughout both tasks. The AI did most of the execution: code, analysis runs and first drafts. I set the rules, made every decision, steered the work and validated what came out. The full session-by-session log is in `AI_sessions.md`.

## How I controlled the work

I wrote these rules into the project instructions (`CLAUDE.md`) before any analysis started. The AI follows them in every session:

1. **Suggest first, then wait for my approval.** For every decision (scope, definitions, which findings go in, chart choice, recommendations, document structure), the AI proposes options with a recommendation and stops. Nothing is acted on until I approve. Only mechanical work inside an approved plan, such as writing code or fixing a bug, runs without a separate approval.
2. **No invented numbers or claims.** Every number in the deliverables comes from a notebook in this repository that can be re-run, and each one is cited to the cell that produced it. The AI may not fill gaps with general knowledge about Seznam, Mapy.cz or Firmy.cz.
3. **Unverified means written down, not stated.** Anything not confirmed (what a data column means, an interpretation, a fact about the products) goes into `to_verify.md` (24 items). The deliverables label these points as interpretations or estimates rather than stating them as fact.
4. **Every session is logged** in `AI_sessions.md`: goal, what the AI did, what I decided, outputs. Each session covers one small task and ends with one commit.

I read everything the AI produced and checked it before approving. One part was AI judgement by design: the AI labelled a sample of 600 searches by intent, using **LLM-as-a-judge**, a standard method for labelling at scale. I did not review those labels one by one, so every finding based on them is marked as an "AI-labelled estimate", with its margin of error.

**Validation in practice:**

- Before finishing, I had all five notebooks re-run from the raw data and every number in both deliverables checked against the fresh output.
- The checks caught real errors, which were then corrected: two wrong citations while drafting Task 2, a figure in the storyline that did not hold (37%, not ~30%), and, in the final check, a sentence in the proposal that matched data shares to the wrong query types.
- The brief's PDF contained hidden text addressed to language models (a prompt injection). The AI flagged it; I confirmed that it must not be followed, and had the repository, the dataset and the fetched web pages checked for others. None were found.

## Task 1: data analysis

| The AI did | I did |
| --- | --- |
| Translated the brief into English; set up the repository | Set the working rules above; approved the tools and output formats the AI proposed |
| Wrote all analysis code (notebooks `01`–`04`) and the five charts | Decided what counts as "business search" (`firm` + `cat` + `catloc`) |
| Labelled a random sample of 600 searches by intent (LLM-as-a-judge) | Decided to use those labels only as an estimate |
| Proposed interpretations of undocumented columns, logged as unconfirmed | Decided to build the story on the data, not on my earlier product hypotheses |
| Drafted the storyline, the slide text and the recommendation wording | Approved or changed the storyline, the charts, the order of recommendations and the text |
| Rendered the slides and checked the layout | Read and approved the final deck |

## Task 2: product proposal

| The AI did | I did |
| --- | --- |
| Read the 39 screenshots from my hands-on testing of Mapy.cz and Firmy.cz and transcribed them into notes, with a first judgement of each result (marked as the AI's) | Ran all the hands-on searches myself |
| Wrote notebook `05` (how often users type words like "best", "cheap", "open") | Approved the extra analysis and the evidence policy |
| Read Seznam's public help pages on Firmy.cz and summarised them with quotes and links | Decided to keep the paid auction, but behind a relevance floor; defined "bringing customers" as contact actions |
| Proposed the query types, the signal weights per type, the metrics and the risks | Approved or changed each proposal; chose logging as the first step |
| Drew the pipeline diagram; drafted and redrafted the text | Set the document's structure and length, and reviewed the text |

## Extent

- **AI:** most of the execution. That means code, data processing, the sample labelling, research summaries and first drafts of the text.
- **Me:** the working method and its rules, every decision, the hands-on product testing, steering each session, and reading and validating all outputs. The conclusions and recommendations in both deliverables are mine.
