# Seznam.cz – Ranking Product Manager take-home

| | |
|---|---|
| Brief | [assignment.md](assignment.md) (original: `Ranking_product_manager_Brno__1_.pdf`) |
| Task 1 – Mapy.cz business-search analysis | [task1_data_analysis/](task1_data_analysis/) |
| Task 2 – Firmy.cz search relevance proposal | [task2_product_proposal/](task2_product_proposal/) |
| AI usage statement | [AI_statement.md](AI_statement.md) · Czech: [AI_statement_cs.md](AI_statement_cs.md) |
| AI usage log | [AI_sessions.md](AI_sessions.md) |
| **Final PDFs** (English and Czech) | [submission/](submission/) |

## Setup
```bash
uv sync                                   # install dependencies
uv run jupyter lab                        # exploration notebooks
```
The data goes in `data/raw/`. If needed, extract it with `tar -xzf data/raw/data_task1.gz -C data/raw/`.

## Rebuilding the deliverables
```bash
cd task1_data_analysis/notebooks && uv run jupyter nbconvert --to notebook --execute --inplace 04_figures.ipynb && cd -   # charts, EN + CS
uv run python task2_product_proposal/figures/make_pipeline.py   # pipeline diagram, EN + CS
uv run python scripts/compare_numbers.py                        # every number in the Czech files matches the English source
CHROME_PATH=/path/to/chrome-headless-shell bash export/build_pdfs.sh   # six PDFs into submission/
```
