# Product exploration: Mapy.cz and Firmy.cz

Hands-on test of both products, to understand the Task 1 data and to get ideas for Task 2.

> **Note:** these are single-user observations (one person, one place, one time). Use them for hypotheses and examples. Before a claim goes into a deliverable, add it to [../to_verify.md](../to_verify.md).
>
> **Who did what:** I (the human) ran the queries and took the screenshots. Claude read the screenshots, transcribed the facts, and wrote the judgements ("Right result?", "Surprise", takeaways) at my request. Every fact cites its screenshot in `screenshots/`. Judgements are Claude's interpretation.

- **Date and time:** 2026-12-18, 00:44–01:21 Taiwan time (UTC+8) = **2026-12-17, 17:44–18:21 Czech time** (CET, UTC+1). The Firmy.cz detail page shows today as "17. 12." (F8). So the "evening" tests ran at about 18:00 in Czechia.
- **Devices:** phone only. Mapy.cz = Android **app**, UI language English. Firmy.cz = **mobile web** in Edge, Czech UI, logged in. *No desktop tests.*
- **My location:** Taiwan. Every Mapy.cz distance shows about 8,950 km. Map view centred on Brno, or Brno chosen as the location on Firmy.cz.

## Screenshot index

| step | file | original timestamp |
|---|---|---|
| M1 | `M1a_bills-brno-typo_map`, `M1b_bills-brno-typo_list`, `M1c_billa-brno_map`, `M1d_billa-brno_detail` | 00:44:19 – 00:45:23 |
| M2 | `M2a_expedition-club_suggest`, `M2b_expedition-club_map`, `M2c_expedition-club_detail` | 00:45:49 – 00:46:04 |
| M3 | `M3a_pizza-brno_list`, `M3b_pizza-brno_map`, `M3c_pizza-country` | 00:46:53 – 00:48:16 |
| M4 | `M4_hradec-kralove` | 00:49:33 |
| M5 | `M5a_coords_suggest`, `M5b_coords_result` | 00:49:47 – 00:49:54 |
| M6 | `M6a_oprava-kola_suggest`, `M6b_oprava-kola_results`, `M6c_kde-se-najist-levne` | 00:50:17 – 00:50:58 |
| M7 | `M7a_lekarna_suggest`, `M7b_mekdonald_suggest`, `M7c_ikae_suggest` | 00:51:36 – 00:51:50 |
| M8 | `M8_pharmacy_suggest` | 00:52:12 |
| F1 | `F1a_instalater-brno_suggest`, `F1b_instalater-brno_results` | 00:58:25 – 00:59:04 |
| F2 | `F2a_elektrikar_suggest`, `F2b_elektrikar_results` | 00:59:48 – 00:59:55 |
| F3 | `F3a_alza`, `F3b_expedition-club_suggest`, `F3c_pizzeria-roma` | 01:00:37 – 01:01:05 |
| F4 | `F4_albert` | 01:01:46 |
| F5 | `F5a_lekarna-otevreno`, `F5b_pohotovost` | 01:02:14 – 01:02:41 |
| F6 | `F6a_darek-pro-tatu`, `F6b_kam-s-detmi_suggest`, `F6c_kam-s-detmi_results` | 01:03:29 – 01:03:59 |
| F7 | `F7a_kadernik_suggest`, `F7b_kadernik_results`, `F7c_nejlepsi-kadernik`, `F7d_levny-autoservis` | 01:04:51 – 01:06:04 |
| F8 | `F8_detail_levny-pneuservis-havirov` (full-page screenshot, very tall) | 01:20:43 |
| F9 | `F9_ikae_results` | 01:21:41 |

All files are `.jpg`, originally named `Screenshot_2026-12-18-<timestamp>_<app>.jpg`.

---

## Part 1: Mapy.cz (Android app, English UI)

**Seen on every results page:** two filters, `OPEN NOW` and `RATINGS ▾`; a list/map toggle (`SHOW LIST` / `SHOW MAP`); the distance from the user's real location (about 8,950 km), not from the map centre.
**Detail-page actions (every business):** Directions, Save, Share, Nearby trips, Tips f… (cut off), plus Panorama and 3D view, and on the full detail: opening hours, rating plus "Add review", description, card payment, phone, e-mail, web, "Suggest an edit". (M1d, M2c)

### M1 – A chain business with a city: `billa brno`
*Typed by accident as `bills brno` first; this happened to test spelling correction too.*
- **Typo `bills brno`** (M1a, M1b): message *"We've also searched for **billa brno**. Do you want to search only for bills brno?"* So the correction is blended in and the original query is still searched.
- Top 3 for the typo: 1. **U Starýho Billa** (restaurant, 4.7, 88 reviews) 2. BILLA, Kounicova (3.2, 21) 3. BILLA, Stránského (3.4, 27). Then BILLA, nám. Svobody (9 reviews, no score).
- **`billa brno` corrected** (M1c): map of about 15 Billa pins across Brno, including "BILLA stop & shop". The U Starýho Billa restaurant pin (4.7) is **still on the map**. Clicked result: BILLA (3.2, 21), "Open – today to 22".
- **Right result?** partly. Billa supermarkets fill the list, but a restaurant with "Billa" in its name ranks #1 on the typo query.
- **Surprise:** the order of branches doesn't follow distance from the map centre or rating (3.2 comes before 3.4). Rating or popularity of the *name match* seems to beat category fit: a highly rated restaurant outranks the supermarket chain the user clearly meant.

### M2 – A small business by name: `expedition club`
- Suggestions (M2a): 1. **Expedition Club** – travel agency, Jezuitská 6/1, Brno 2. Expediční klubovna Brno – tea house, same address.
- **#1? yes.** Detail (M2b, M2c): "Closed – opens tomorrow from 8", **1 review (no score shown)**, description, phone, e-mail, web.
- **Surprise:** the Czech name of the same place ("Expediční klubovna") is listed as a separate POI with a different category. Possibly a duplicate or a second business at the same address.

### M3 – A category: `pizza`
- **Map over Brno** (M3a list, M3b map): 1. **Restaurace ZAZA** (4.7, 37) 2. **Caruso Pizza & Pasta** (2.9 "Mediocre", 15) 3. Amici Pizza & Burgers (4.3, 361) 4. Ortica pizza (4.8, 27) 5. Amici Pizza & Burgers (second branch).
- **Caruso (#2) looks different:** bold name, its own **phone and WEBSITE buttons** in the list, and a **brand-logo map pin** ("C"), as does a second "C" pin (3.8). Other results have plain pins and no buttons. **No "ad" label visible.**
- Pins in the current view? Yes. All results are Brno businesses inside the visible map.
- Sort/filter controls: `OPEN NOW`, `RATINGS ▾`.
- **Zoomed out to the whole country** (M3c): only 2 pins: Pizza Nuova (Prague, 4.3, 82) and Restaurace ZAZA (Brno). List: 1. Restaurace ZAZA (Brno) 2. Pizza Nuova (Prague) 3. Pizza Hradlo (Olomouc, 4.6, 113). **Caruso disappears.**
- **Did results change with the map view? yes.** Zoom and centre clearly define the search area.
- **Right result?** partly. Top 3 for Brno includes a 2.9-rated place at #2, above 4.3 (361 reviews) and 4.8 places.
- **Surprise:** the 2.9-rated result at #2 has premium-looking styling. If that's a paid placement, it is **not labelled** in the list. Also, the ranking doesn't follow rating: 4.8 sits at #4 under 2.9.

### M4 – A place: `Hradec Králové`
- What happened (M4): map jumped to the city with its boundary in red. Card: "Hradec Králové – Hradec Králové District", **rating 4.5 "Great" (137)**, Directions/Save/Share.
- Businesses shown? no.
- **Surprise:** a city has a star rating with 137 reviews. Places and businesses share one rating system.

### M5 – Coordinates: `49.19, 16.61`
- Suggestion (M5a): `49°11'24"N 16°36'36"E` – "Location".
- Result (M5b): pin at the coordinates near Brno main station. The card shows the **district** "Brno-město, Brno, Czechia, 4.0 Very good (4)", not the nearest business.

### M6 – Free text
- **`oprava kola`** (bike repair):
  - **Suggestions (M6a): good.** Bike shops: Kola Nakládal, SUVEREN Group, MTBIKER.cz, a "Bike repair" category, Kolanaelektriku.net, Bike Kitchen Brno… plus one false match: **Václav Koláček** (vehicle inspection), matching "kola" as part of a surname.
  - **After Enter (M6b): wrong domain.** **Car repair shops**: 1. Auto BALVIN (4.8, 31) 2. AM servis plus (4.5, 11), and on the map AUTOSERVIS ANDRÉ, Pneuservis Zborovská, Auto Pokorný… *Kola* = bikes, but also wheels, so the search read it as car or wheel repair.
  - The top 2 results carry an **ⓘ icon** next to the name, and #1 has phone and WEBSITE buttons. This is probably an ad disclosure (unverified).
  - **Right result? no.** Suggestions and results disagree, and the results lose the bike intent.
- **`kde se najíst levně`** (where to eat cheaply) (M6c): **"We didn't find anything"**, offering "ADD A MISSING PLACE".
  - **Right result? no.** A natural-language intent gets zero results, not even restaurants.

### M7 – Misspellings (suggestions only; Enter not pressed)
- `lekarna` (M7a): Brno pharmacies (Lékárna Na Kobližné, Lemon, Dr.Max, Aventa, BENU…). **Missing accents handled fine.**
- `mekdonald` (M7b): 5× McDonald's in Brno, then **McDonald's Liptovský Mikuláš, Slovakia** (8,762 km), then Jiříkovice. Spelling by sound handled fine.
- `ikae` (M7c): IKEA Brno (store, parcel locker, restaurant, bistro, warehouse), then IKEA Prague. Swapped letters handled fine.
- Correction message: only seen for `bills brno` (see M1).
- **Surprise:** the Slovak McDonald's ranks above other Czech branches, perhaps because it is closer to the user's *real* location (Taiwan). This suggests the user's real distance is a ranking factor in suggestions, alongside the map view (unverified).

### M8 – Language
- The app UI was already in **English** for all tests (`lang` = en in data terms).
- `pharmacy` (M8): first suggestion "**pharmacy – Category**", then the same Czech pharmacies as `lekarna`. **The English category query works.**

### M9 – Phone vs desktop: **not done.** All Mapy.cz tests were on the phone app. Offline mode was not tested.

---

## Part 2: Firmy.cz (mobile web, Czech UI, logged in)

**Seen on every results page:**
- **Location chip "Hledáme v Brno"** ("searching in Brno"), shown even on queries without a city, so the location carries over from the first query.
- Filter chips: `Mapa`, `Upřesnit` (refine), `V mém okolí` (near me), `Nyní otevřeno` (open now). On category-like queries there is also `🏆 Nejlepší firmy` ("best businesses"), **shown highlighted (white)** as if it were active by default (F1b, F2b, F5b, F7b). It's missing on name queries and on queries containing "nejlepší" or "levný" (F3a, F7c, F7d).
- Card elements: photo, logo, **blue "verified" tick**, rating with label (Fantastické / Výborné / Průměrné…) and review count, category, address, open status, description excerpt, buttons (**Objednat se** = book, **Kontaktovat** = contact, **Ceník** = price list, Tel, Web), **"TOP FIRMA 2025" badge**, **"Akce" / "Nabídka" promo line** (e.g. "Akce: Banány").
- Suggestions are titled "**Našli jsme tyto firmy**" ("we found these businesses"). They match **names only and ignore location** (F2a, F7a).
- **Native ads** for **Bezrealitky** (a real-estate brand) appear **between results** (F5a, F6c). **No ad label is visible** in the screenshots.

### F1 – Tradesperson with a city: `instalatér brno` (plumber)
- Suggestions (F1a): businesses with "instalatér" in the **name**: aleš filipín – instalatér nonstop; instalatér bc. petr čorňák; instalatér milichovský; instalatér brno město – luboš kučera.
- Search (F1b): **query rewritten** to `instalatér` + location chip "Brno", with the offer *"Chcete hledat v: 'instalatér brno'"* ("Do you want to search for: …").
- **Top 3:** 1. **INSTAVA** ✔ 4.9 Fantastické (**4 reviews**), Královo Pole, closed, `Objednat se` + phone + web 2. **Instalatér Bc. Petr Čorňák** ✔ 4.8 (**31 reviews**), **TOP FIRMA 2025**, Tel/Web 3. (not visible)
- **Labels:** "TOP FIRMA 2025" on #2. Nothing marked as an ad.
- **Right result?** yes, both are plumbers in Brno. But **4.9 from 4 reviews ranks above 4.8 from 31**, so rating doesn't seem to account for how many reviews it rests on.
- Filters: see the common elements above. `Nejlepší firmy` appears active.
- Detail page: **not opened.**
- **Surprise:** splitting "brno" into a location is smart. Treating 4 reviews like 31 is a weakness.

### F2 – Tradesperson without a city: `elektrikář` (electrician)
- **Location used:** "Brno", carried over from F1 (the user is in Taiwan, so it isn't from the IP address).
- Suggestions (F2a): name matches from **Prague, Jiřice, Sibřina, Čepřovice**, so not Brno.
- **Top 3** (F2b): 1. **Urbánek elektroinstalace** ✔, category *Elektrorevize* (electrical inspections), **no rating**, `Kontaktovat` 2. Elektro revize Hutárek, **2 reviews, no score**, "Otevřeno · po telefonické domluvě" (open by phone arrangement) 3. (cut off, "TOP FIRMA 2025" badge)
- **Right result?** partly. Electrical businesses in Brno, but #1 has no rating and #2 has two reviews. Under a highlighted "best businesses" chip, that's weak.

### F3 – Specific businesses by name
- **Big one: `alza`** (F3a): #1 **Alza.cz** ✔ 3.9 (173), Skořepka, Brno. **Position 1, correct.** The category shown is "**Prodej odšťavňovačů a citrusovačů**" (sale of juicers and citrus presses), an oddly specific category for a general electronics retailer.
- **Small one: `expedition club`** (F3b): one suggestion, the right business (Jezuitská 6/1, Brno). **Found.**
- **Generic name: `pizzeria roma`** (F3c, location Brno): 1. PIZZA ROMA, **Tábor**, 2.4 Průměrné (32) 2. Pizza Roma, **Praha**, 2 reviews 3. Pizza roma, **Liberec**, 9 reviews. **None in Brno**, even though the location chip says Brno.
- **Surprise:** the order among the generic-name matches doesn't follow distance to Brno (Tábor < Prague < Liberec) or rating (2.4 first). Maybe there is no Brno "Pizza Roma", but the location chip promises Brno and then doesn't apply it.

### F4 – One branch of a chain: `albert`
- **Top 1** (F4): **Albert Supermarket**, Kosmova, Brno-Královo Pole, **2.0 Průměrné (62)**, open until 21:00, "Akce: Banány" (promotion: bananas). Further results not captured.
- **Is the closest branch first?** I can't tell. There is no "near me" reference (user in Taiwan), and Královo Pole isn't the city centre.
- **Surprise:** a 2.0-rated branch is first. With no user location, it's unclear what decides which branch comes first.

### F5 – Time-sensitive (at about 18:02 Czech time)
- **`lékárna otevřeno`** ("pharmacy open") (F5a):
  - **Only 1 result:** Lékárna Aventa (1 review), Brno-město, "**Brzy zavírá** · dnes do 19:00" (closing soon, today until 19:00).
  - **Wrong photo:** the card shows the **Albert supermarket photo** from F4 (the same "sleva 20 %" and dinosaur posters).
  - Footer: *"Zobrazujeme 1 výsledek nalezený pro hledání výrazu **instalatér** v Brně"* ("Showing 1 result found for **instalatér** in Brno"). **The footer echoes the wrong query** (a stale query from F1).
  - Then a native Bezrealitky ad and related categories "Lékárny", "Léky a farmaka".
  - The word `otevřeno` seems to act as a **text filter**: it narrows the many Brno pharmacies down to one. It isn't understood as "open now", and the `Nyní otevřeno` chip was not switched on.
  - **Right result? no.** Mapy.cz lists many Brno pharmacies for `lekarna` (M7a), but Firmy.cz returns 1.
- **`pohotovost`** ("emergency") (F5b):
  - 1. Top Moravia Health ✔ 4.6 (13), **polyclinic for prevention**, closed 2. Remedis (4 reviews), gastroenterology, closed 3. Poliklinika Bystrc 4.3 (6).
  - **Right result? no.** None is an emergency service, the top 2 are closed, and `Nejlepší firmy` is active. For an urgent intent, "open now" should outweigh rating. (The footer links include "Pohotovost" and "Zubní pohotovost" categories, so the categories exist; F6c.)

### F6 – Vague need
- **`dárek pro tátu`** ("gift for dad") (F6a): 1. HobbyDárky (Praha, embroidery and textile printing) 2. Trikoo.cz (Rakovník, online clothing, 2 reviews) 3. Panikonzervova.cz (Jaroměř, online food, "kazety pro tátu" = gift boxes for dad). **Useful? partly.** Gift shops, but none in Brno; the matches come from description text.
- **`kam s dětmi`** ("where to go with kids"):
  - Suggestion (F6b): "kam s dětmi v praze", a web portal in Jablonec.
  - Results (F6c): **1 result**, *Veronika Kameníková – rodinná & svatební fotografka* (family and wedding photographer), then a Bezrealitky ad. **The footer again says "…výrazu instalatér v Brně".**
  - **Useful? no.** The intent (activities for kids) isn't understood. The match is on "rodinná" (family).

### F7 – Quality words
- **`kadeřník`** ("hairdresser") (F7a, F7b):
  - Suggestions: hairdresser cooperatives in **Chomutov** and **Frýdek-Místek**, and a supplier in Zlín. Again not Brno.
  - Top 3: 1. **Clipinhair.cz** – **TOP FIRMA 2025**, 4.4 Výborné (**1,364**), but it's an **online hair-extension shop** 2. **Vlasy-k-prodlouzeni.cz** – another hair-extension shop, **same address** (Sibiřská 907/55), 3 reviews 3. Alena Raabová, Salón SPIRIT ✔ (31 reviews), a real salon.
  - **Right result?** partly. The top 2 aren't hairdressers and look like one owner listed twice.
- **`nejlepší kadeřník`** ("best hairdresser") (F7c):
  - The `Nejlepší firmy` chip **disappears**.
  - 1. Kadeřnický salón Helena Tanzerová (**1 review**, description "…používáme **nejlepší**…") 2. GARDIN (2 reviews) 3. **BARVA Beauty** ✔ 5.0 (44), a **beauty salon** whose description says "**Nejlepší** specialisté".
  - **Is the order different from plain `kadeřník`? yes, completely.** It isn't sorted by rating. The word "nejlepší" is **matched against the business's own description text**.
- **`levný autoservis`** ("cheap car repair") (F7d):
  - 1. Pneuservis DK PNEU 4.8 (15), tyre service, description "Prodej **levný**…" 2. Pneumatiky.cz 4.7 (**49,155**), online tyre shop, description "**levných** pneumatik" 3. Autoservis Flek 4.2 (10), **Němčice** (outside Brno), description "**levný** servis".
  - Any sign of price? Only in the descriptions. The chips are just `Mapa` and `V mém okolí`.
  - **Right result?** partly. Again the matching is on description text.

### F8 – Business detail page: *Levný pneuservis Havířov* (added later)
*The page has "Zpět na výpis" (back to the list) and "Další firma" (next business), so it was opened from a results list. Which query isn't visible.*
- **Header:** name ✔ verified; categories *Pneuservisy · Prodej pneumatik*; main button **"Ceník přezutí"** (tyre-change price list); buttons Web, Napsat (write), Hodnocení (reviews), Fotogalerie; **4.9 Fantastické (5 reviews)**, "Přidat hodnocení" (add a review).
- **Location:** address in Havířov, a text landmark ("3 minutes from the Globus hypermarket"), Navigovat (navigate), and **"Vzdálenost z místa: – / –, Zadejte výchozí místo"**. The distance is empty because the site doesn't know the user's location. Map with the pin.
- **Contacts and IDs:** website, phone, e-mail, **today's hours ("17. 12. 9:00–17:00")**, **IČO** (company registration number) with "více informací / prověřit firmu" (more info / check the company), "Další pobočky" (other branches).
- **Content:** a free-text description; amenity "Parkoviště" (parking); **"Opravit údaje"** (suggest a correction).
- **Structured price list ("Ceník"):** service tabs (wheel removal and fitting, tyre fitting, balancing, repairs, surcharges, other) and **prices per item** (e.g. "Demontáž a montáž kola R13–R14 … 75 Kč"), each with an add-to-cart icon, "Celý ceník" (full price list), and source "pneumatiky-havirov.cz".
- **"Nabídky firmy" (offers):** promo cards, e.g. "Přezutí pneumatik na počkání **od 700 Kč**" (tyre change while you wait, from 700 Kč) and "Prodej pneumatik na splátky" (tyres in instalments).
- **Crowdsourced attribute question:** "Mají zde bezbariérový vstup? Ano / Ne / Nevím" (wheelchair access? yes / no / don't know), "Otázka 1/3" (question 1 of 3).
- **Photo gallery** (5 photos) and "Máte odsud fotky? Přidejte je" (have photos from here? add them).
- **Reviews:** 5 reviews. Each shows the **reviewer's total review count** (9, 6, 1), date, stars, text (one is just ":-)") and "Líbí se" (likes). One is a 5★ from a reviewer with 1 review, dated 3 Dec 2026.
- **Categories:** Pneuservisy, Prodej pneumatik, Bazary pneumatik (used-tyre shops). **Tags ("Štítky"):** Michelin, Přezutí pneu, Celoroční pneu, Letní pneu, Použité pneu…; "Zobrazit podobné firmy v okolí" (show similar businesses nearby).
- **Footer:** links to other verticals (Nemovitosti = real estate, Práce = jobs, Prodej aut = cars, TV program).
- **Takeaways:**
  - **The detail page is very rich in structured data:** prices, offers, hours, IČO, amenities, tags, branches, photos. Much of it could become ranking signals, and none of it seemed to be used by the queries in F7 (e.g. `levný` could use real prices).
  - **The business name itself contains "Levný" (cheap).** Combined with F7c/F7d, that makes keyword stuffing in names *and* descriptions a real risk.
  - **Reviewer metadata** (the reviewer's review count) exists, so review trust could be weighted.

### F9 – Misspelling on Firmy.cz: `ikae` (added later)
- **Location chip:** "Hledáme v **České republice**" (the whole Czech Republic), **not Brno**. So the location does **not** always carry over (compare F2b; see to_verify #9).
- **Correction:** "Chcete hledat v: **ikea**" ("Do you want to search for: ikea"), offered as a link. The results are already IKEA, so the search seems to fuzzy-match anyway.
- **Top 3:** 1. **Švédská restaurace a kavárna IKEA Brno** (the IKEA restaurant), 4.2 (93) 2. Plánovací studio IKEA Hradec Králové (planning studio, 3 reviews) 3. (the IKEA store, photo only, cut off).
- **Right result?** partly. A user typing "ikea" most likely wants the **store**, but the restaurant inside it ranks #1. This is the same pattern as M1 (the U Starýho Billa restaurant above the Billa supermarkets): a side business with a strong rating outranks the main entity.

---

## Part 3: The same queries on both sites

Only one query was run on both sites; the other comparisons use the nearest equivalent.

| query | Mapy.cz | Firmy.cz | remark |
|---|---|---|---|
| `expedition club` | #1 correct (M2a) | #1 correct (F3b) | both fine for an exact name |
| `lekarna` (Mapy) / `lékárna otevřeno` (Firmy) | ≥7 Brno pharmacies (M7a) | 1 pharmacy (F5a) | not the same query, but shows how the extra word "otevřeno" kills recall on Firmy.cz |
| `billa brno`, `pizza`, `instalatér brno` | done on Mapy only | not run | **gap**: worth running on Firmy.cz to compare |

---

## Takeaways (Claude's judgement, to review)

### For Task 1 (what the data columns probably mean)
- **`query_type`:** the app clearly treats a name (M2), a category (M3, M8 "pharmacy – Category"), a place (M4) and coordinates (M5) differently. This fits the values firm / cat / area / coor. Free text (M6) is where the system breaks down, so the share and success of `text` queries is a likely focus.
- **`correction`:** the blended correction ("We've also searched for billa brno. Do you want to search only for bills brno?") suggests a "searched the original anyway" state. `forcesearched` plausibly = the user clicked "search only for <original>".
- **`zoom` + `search_center`:** results follow the map view (M3b vs M3c), so the search area is defined by them. Business search at country-level zoom behaves very differently from city zoom.
- **`qaction` = `detail`:** opening a result shows a detail panel (M1d, M2c). That's consistent with `detail` = "user opened a result's detail".
- **`lang`:** the app UI language was English, and the English category query worked (M8).
- **Location:** distances are computed from the user's real position, separately from the map centre. That fits having both `country_geoip` (where the user is) and `ab_country` (perhaps where the map is).

### For Task 2 (query types, signals, risks, metrics)
- **Query types that behaved differently** (candidates for point 1):
  1. **Exact name**, unique: works on both sites (M2, F3b, F3a).
  2. **Name of a chain / brand**: works, but which branch comes first is unclear (M1, F4). Location should dominate.
  3. **Generic or ambiguous name** (`pizzeria roma`): the location chip is ignored (F3c).
  4. **Category / tradesperson**: works best. Ranking issues: few reviews beat many reviews (F1), and off-category businesses rank high (F7b).
  5. **Category + modifier** (`otevřeno`, `nejlepší`, `levný`): **modifiers are matched as text** against names and descriptions instead of being understood as intent. This is the clearest weakness (F5a, F7c, F7d).
  6. **Urgent need** (`pohotovost`): closed businesses rank first (F5b).
  7. **Vague / natural-language need** (`kam s dětmi`, `kde se najíst levně`): 0–1 irrelevant results (M6c, F6c).
- **Signals visible on the page** (candidate features): rating and **number of reviews**, verified tick, TOP FIRMA badge, opening hours and the open-now state, distance / location, category, description text, photos, contact options (phone, web, booking, price list), promotions (Akce / Nabídka), profile completeness.
- **Problems / risks noticed:**
  - **Rating without accounting for review count** (4 reviews > 31): needs a confidence-weighted rating.
  - **Description-text matching is easy to game:** writing "nejlepší" or "levný" in your own description wins those queries (F7c, F7d).
  - **Paid-looking results without visible labels:** extra buttons, brand pins, ⓘ icons on Mapy.cz (M3a, M6b) and native ads between Firmy.cz results (F5a, F6c). A trust risk, and a "bring customers to businesses" angle.
  - **The same owner listed twice** fills the top 2 (F7b).
  - **Ambiguous words** (`kola` = bikes or wheels) are resolved differently by suggestions and by search (M6a vs M6b).
  - **Data quality:** a wrong photo, a stale query in the footer (F5a, F6c), an oddly specific category for Alza (F3a), duplicate POIs (M2a).
- **Metric ideas this suggests:** zero/low-result rate per query type (M6c, F5a, F6c); how far a correct suggestion is from the top results (M6a vs M6b); detail opens and contact actions (call, web, booking, Objednat se) as success signals for "bring customers".

### To add to to_verify.md
- See items 3–9 in [../to_verify.md](../to_verify.md), added from this exploration.
