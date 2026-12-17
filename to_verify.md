# To verify

Claims, assumptions and interpretations that are **not confirmed yet**. Nothing here may appear in a deliverable as fact until it is verified, or it is clearly stated there as an assumption.

**Status:** `open` · `verified` (add how) · `rejected` (add why) · `assumption` (can't be verified; stated as such in the deliverable)

| # | item | source / why uncertain | how to verify | status |
|---|---|---|---|---|
| 1 | Column meanings in the CLAUDE.md dataset table are guesses based on 8 sample rows | inferred from column names and examples | profile the data (see notes/open_questions.md) | open |
| 2 | Marp PDF/PPTX export works on this machine (needs Chrome/Chromium/Edge; none found on PATH) | tooling | try `npx @marp-team/marp-cli slides.md --pdf` | open |
| 3 | Results with extra buttons, brand-logo pins or an ⓘ icon on Mapy.cz (Caruso in M3a/M3b, Auto BALVIN in M6b) are paid placements | inferred from the styling in screenshots; no "ad" label seen | tap the ⓘ icon; check Seznam's advertising pages | open |
| 4 | The "Nejlepší firmy" chip on Firmy.cz is active by default on category queries | highlighted (white) styling in F1b, F2b, F5b, F7b | tap it on/off and compare results | open |
| 5 | Firmy.cz matches modifier words (otevřeno, nejlepší, levný) as plain text against names and descriptions, not as intent | inferred from 3 queries (F5a, F7c, F7d) | try more modifier queries; compare with and without the word | open |
| 6 | `qaction = detail` means the user opened a result's detail panel | app shows a detail panel on click (M1d, M2c) | check value distribution vs `query_type` in data | open |
| 7 | `correction = forcesearched` means the user clicked "search only for <original>" after a blended correction | correction message seen in M1a | read sample rows with `forcesearched` | open |
| 8 | Mapy.cz suggestions use the user's real location as a ranking factor (Slovak McDonald's above Czech ones, M7b) | a single observation; user in Taiwan | repeat from a Czech location | open |
| 9 | On Firmy.cz the "Hledáme v Brno" location carries over from the previous query | elektrikář (F2b) showed Brno with no city typed; user in Taiwan. **But** `ikae` (F9) showed "České republice" (the whole country) instead | new browser session, query without a city; check whether the chip depends on the query type | open |
