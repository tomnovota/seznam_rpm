# Open questions and decisions

## Data (Task 1)
- [ ] What exactly do `qaction` values mean (empty vs `detail` vs literal `""`)? Is it a proxy for success?
- [ ] Is `ab_country` the country of the map centre, or something else?
- [ ] What values can `correction` take, and how often is correction applied?
- [ ] Is `query_type` a classifier's output? How reliable is `firm` vs `cat` vs `text`?
- [ ] What time period and sampling does the data cover? (There is no timestamp column.)

## Decisions
| date | decision | why |
|---|---|---|
