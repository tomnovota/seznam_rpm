# Public sources on how Firmy.cz works (for Task 2)

Read on **2026-12-18** (by the AI, through a web-fetch tool, at my request; decision D2c). Seznam's own help pages (napoveda.firmy.cz) are treated as **official but possibly out of date**: none shows a publication date, and they partly contradict each other (see "Conflicts" below). Quotes are short excerpts from the pages; translations are the AI's.

Evidence level in Task 2: **"Seznam documentation"**, cited by URL. It says how the system is *described*, not how it behaves; where it disagrees with what we observed, say so.

## S1. How results are ranked

**[S1a] FAQ "Jak funguje hledání na Firmy.cz?"**: https://napoveda.firmy.cz/faq/jak-funguje-hledani-na-firmy-cz/
- "Firmy jsou ve výsledcích hledání řazeny podle kombinace několika faktorů." (Results are ordered by a combination of several factors.)
- Factors named: **content** (name, description, category: more matches, higher position), **distance** (when a location is searched), **"bonita"** (ordering influenced by "výše investice a relevance", the amount invested and relevance), **website** (URL matching the query, "S-rank").
- Users can re-sort results by real distance only; filters exist (e.g. open now, offers, accepts cards).

**[S1b] "Začínáme"**: https://napoveda.firmy.cz/zaciname/
- By default the order is decided by "relevance k hledanému dotazu, cena v aukci a vzdálenost od lokality hledání" (relevance to the query, **auction price**, and distance from the search location; distance only when location is on).

**[S1c] "Technické podmínky"** (the most detailed): https://napoveda.firmy.cz/obecna-pravidla-pro-profily/technicke-podminky/
Ranking **differs by query type**:
| query type (Seznam's terms) | how results are ordered |
|---|---|
| browsing a category | by the firm's **total investment in that category**; unpaid firms after paid ones, in a random order that rotates over time ("hash") |
| **brand** query | "Výsledky nejdou ovlivnit aukcí" (results cannot be influenced by the auction); for a multi-branch firm, the branch with "nejlepší zpětnou vazbou" (**the best feedback**) is shown |
| **category** query (a category is detected in the text) | by **auction investment** in that category |
| **full-text** query | "dle relevance k hledaného dotazu, pokud jsou dvě pobočky podobně relevantní, vyšší pozici získá více placená firma" (by relevance; between two similarly relevant branches, **the more-paying firm ranks higher**) |
| user sorts by distance | "aukce na seřazení profilů již nemá vliv" (the auction no longer affects the order) |
- Filters remove non-matching profiles; filtered results are re-sorted by auction investment.
- Homepage "trends": the 3 highest-paying profiles in a weekly trending category.

## S2. How paid listings look

**[S1c]** "Vizuální rozdíl mezi placenými a neplacenými profily je zřejmý na první pohled" (the visual difference between paid and unpaid profiles is obvious at first glance): paid profiles get more space, a larger photo, **a logo**, a longer description, **phone, website**, request and route buttons. Paying clients fall into four tariffs by investment.
- Sklik banners: "Pokud lze na dotaz vydat profil platícího klienta, banner se nezobrazuje." (If a paying client's profile can be shown for the query, the banner is not shown.)
- **[S1a]** "logo u firem, které mají některý z placených tarifů" (a logo for firms with a paid tariff).
- **Not found:** any rule on an explicit "ad" / "sponzorováno" label in Firmy.cz results.

## S3. Reviews and ratings

**[S3a] "Hodnocení firmy"**: https://napoveda.firmy.cz/firemni-profil/recenze/ and **[S3b] "Pravidla pro recenze"**: https://napoveda.firmy.cz/obecna-pravidla-pro-profily/pravidla-pro-recenze/
- Only logged-in users, **one review per profile**; reviews come from Firmy.cz, Mapy.com and Seznam search, plus Zboží.cz e-shop reviews.
- "Celkové hodnocení firmy je počítáno interním algoritmem, který zohledňuje více faktorů, jako je například stáří jednotlivých recenzí" (the overall rating is computed by an internal algorithm that takes several factors into account, e.g. **the age of each review**). The weights and formula are not published.
- The average is shown only with "dostatečné množství relevantních a důvěryhodných recenzí" (enough relevant and credible reviews).
- Green badge: top 20% of firms in an industry (and rating above 4.0).
- Moderation: automatic check of every review, manual in some cases; removal grounds include proven ties between reviewer and firm and no personal experience; a firm can dispute an "unclear" review, which is removed if the reviewer doesn't reply within 30 days.
- Profituj tariff: the firm's "Vybrané hodnocení" (selected review) is shown first.
- AI summary of reviews for firms with ≥10 text reviews (≥40 characters), refreshed every 14 days.

**[S3c] "Evaluation of firms"** (English page): https://napoveda.firmy.cz/rules-for-reviews
- "if a firm has more than 5 reviews in the preceding 30 days, we calculate average value of these five reviews". **Conflicts with S3a** (internal algorithm); possibly an old page.
- "Recommended firm" marking: bought with a tariff, requires evaluation rate >70%, profile updated every 6 months, profile information >70%.

## S4. "Best businesses" rankings and the TOP FIRMA badge

**[S4] "Žebříčky nejlepších firem"**: https://napoveda.firmy.cz/firemni-profil/recenze/zebricky-nejlepsich-firem/
- Entry: rating ≥ 4.0 **and** ≥ 5 reviews; at least 3 firms (village or area), 5 (district or region), 10 (whole country).
- Order: "podle počtu recenzí, hodnocení recenzí a dalších aspektů", "není zde řazení podle průměrného hodnocení" (by **number of reviews**, review ratings and other aspects; **not** by average rating). Recalculated daily. Based on the firm's address.
- "Nejlepší" is a **sort option** in categories where a ranking exists: "stačí změnit řazení výsledků v kategorii podle „Nejlepší“" (just change the sort order of results in a category to "Nejlepší"). This explains the "🏆 Nejlepší firmy" chip seen in F1b, F2b, F5b and F7b.
- **TOP FIRMA badge:** firms that rank among the best-rated in their field and locality for ≥ 90 days in a year. "Na Firmy.cz se odznak zobrazuje u firem, které mají aktivní tarif **Profituj**" (on Firmy.cz the badge is shown only for firms with an active Profituj paid tariff).
- Effect on search ranking: not stated.

## Conflicts and gaps
- **Ranking factors:** S1a (content, distance, "bonita", S-rank) vs S1b (relevance, auction, distance) vs S1c (by query type, auction-led for category queries). S1c is the most specific; it matches the others if "bonita" = investment.
- **Rating formula:** S3a (internal algorithm with review age) vs S3c (average of the last 5 reviews in 30 days).
- **Not found:** what the blue "verified" tick means; current tariff names and prices (a 2021 Seznam PDF could not be read); whether Mapy.cz labels paid results; whether TOP FIRMA or the rankings affect search order.

## What this changes for Task 2 (AI's reading, to discuss)
1. **On category queries, the default order is largely paid (auction).** So "4.9 from 4 reviews above 4.8 from 31" (F1) and the off-category top results for `kadeřník` (F7b) may be explained by investment, not by a weak rating formula. The core product tension, user relevance vs paid position, is documented by Seznam itself.
2. **Seznam already has quality machinery:** a rating weighted by review age, a "best" ranking that counts review volume, and review moderation. Task 2 should build on it, not propose it as new.
3. **Brand queries are protected from the auction** and pick the branch with the best feedback, not the nearest one. That fits the open question "which branch comes first" (F4).
4. **The TOP FIRMA badge needs a paid tariff to show**, which mixes a quality signal with payment, a trust risk for point 2 of the proposal.
