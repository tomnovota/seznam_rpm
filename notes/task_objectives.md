# Task objectives

What each task must achieve, taken from [../assignment.md](../assignment.md). This file records *goals*, not a plan: the way to reach them is decided session by session, as findings come in.

## Both tasks
- Show **how I think**: the brief says there is no single correct answer. Every claim and choice must be something I can explain and defend in the interview.
- State **to what extent and with what exactly AI helped** (source: [../AI_sessions.md](../AI_sessions.md)).
- Final deliverables in Czech (translated at the end).

## Task 1 – Data analysis (Mapy.cz business search)
**Objective:** give a curious manager an honest picture of the **current state of business search on Mapy.cz**, aimed at **improving it**.

**Done when:**
- There is a presentation with **at least 3 charts** showing the **most important findings**.
- It contains **recommendations on what to focus on**, each following from a finding.
- Every number comes from reproducible code in this repo, and every assumption (e.g. what a column means) is stated.

## Task 2 – Product proposal (search relevance on Firmy.cz)
**Objective:** turn the management statement *"people should always find the right business, it should bring the businesses customers, search must be smarter"* into a **concrete, feasible plan**, as the PM who owns Firmy.cz search.

**Done when there is a short document (a few pages) that:**
1. **Defines "the right business"** for at least 3 query types that behave differently: what the user needs and what the ideal top 3 looks like.
2. **Proposes ranking signals** (business, query, user), how their **weights differ by query type**, and the **risks** (favouring big businesses, manipulation, missing data…).
3. **Defines how we know search got better:** offline and online metrics, and how to **test and evaluate safely**.
4. **Chooses one first step** with a justification and a **developer brief** (about half a page).
5. *(Optional)* Says where **LLMs** help, and where they don't.

It must serve both halves of the brief: users finding the right business, **and** businesses getting customers.

## Inputs already available
- [product_exploration.md](product_exploration.md): hands-on observations of both products, with screenshots (single-user, so a source of hypotheses only).
- [../to_verify.md](../to_verify.md): unconfirmed claims.
