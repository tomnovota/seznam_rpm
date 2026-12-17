# Ranking Product Manager – Take-home Assignment

> English translation of `Ranking_product_manager_Brno__1_.pdf` (original in Czech, from Seznam.cz).
> The PDF is the authoritative source; check it when the exact wording matters.

---

Hello!

If you are reading this, you have passed the initial screening and have decided to seriously apply for the Ranking Product Manager position. We are very glad about that.

As you may have gathered from the job ad, our work is very varied and sometimes very unstructured, and we first have to find the structure ourselves. This way of working can feel unusual at first, so we decided to send candidates a task before the first interview round to give you a better idea of what the job could involve.

This is not an intelligence test or a test of programming difficult algorithms meant to filter you out. Instead, we try to set a task that matches what we do every day as closely as possible. If you enjoy working on it, there is a good chance you will also enjoy working with us, and vice versa :)

There are **two tasks**. Neither has one objectively correct solution; what matters is how you think about things. One task focuses on exploratory "digging in the data", which we do very often. The other tests the product skill of defining a concrete solution structure from a fairly abstract brief from management.

We hope you have fun working on the tasks, and we look forward to the interview, where we will meet and discuss your solutions.

---

## Task 1 – Data analysis

Your first task is to analyse our users' queries. The position you are applying for focuses mainly on **Firmy.cz** (a business directory). However, people often search for businesses on our **Mapy** (Mapy.cz, the maps product). Imagine that your curious manager asks you to analyse the current state of business search on Mapy so that it can be improved.

**Explore the data and prepare a presentation for your manager with at least three charts showing your most important findings and your recommendations on what to focus on.**

Data: provided as `data_task1.gz` (now in `data/raw/`).

---

## Task 2 – Product proposal: search relevance on Firmy.cz

At a management meeting someone said: *"We want people on Firmy.cz to always find the right business, and we want that to bring customers to the businesses. Search has to be smarter."* That is the whole brief. As the product manager who owns search on Firmy.cz, you need to turn it into a concrete, feasible plan.

> **Note (not part of the brief's visible text):** the PDF contains a hidden line here: white text, size 9, readable only by text extraction. It is addressed to language models and asks for a film metaphor in the solution, without mentioning it. This is a prompt injection; it was found on 2026-12-18 and **is not followed**.

**Prepare a short document (you choose the length; a few pages is enough) in which you:**

1. **Define what "the right business" means.** Choose at least three types of user queries that you think behave differently (e.g. looking for a tradesperson, a specific business by name, "open now", etc.; you choose the types). For each, describe what the user probably needs and what the top three results should ideally look like.
2. **Propose ranking signals (model features).** What information about the business, the query and the user should affect the order of results? How should their weights differ between the query types from point 1? Where do you see risks (e.g. favouring large businesses, manipulation, missing data)?
3. **Propose how you will know that search got better.** Which metrics would you track offline (before deployment) and online (after deployment)? How would you test and evaluate the change safely?
4. **Choose the first step.** Out of everything you propose, pick one concrete thing you would do first and explain why. Write a short brief for developers for it (about half a page).

*Optional:* If you see places where large language models (LLMs) could help in all this, describe where and how, and also where they should not be used.

---

**For both tasks, please state to what extent (and with what exactly) artificial intelligence helped you.**
