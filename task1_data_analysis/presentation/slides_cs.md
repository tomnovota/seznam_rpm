---
marp: true
paginate: true
size: 16:9
lang: cs
title: Vyhledávání firem na Mapy.cz – co ukazují data o dotazech
style: |
  section { font-family: "DejaVu Sans", sans-serif; font-size: 24px; color: #191919; padding: 40px 56px; }
  h1 { font-size: 36px; color: #191919; margin-bottom: 12px; }
  h2 { font-size: 26px; color: #191919; }
  .label { font-size: 16px; color: #666666; text-transform: uppercase; letter-spacing: 0.06em; margin: 0 0 4px 0; }
  .rec { background: #eef5fd; border-left: 6px solid #257de0; padding: 8px 14px; font-size: 19px; margin-top: 4px; line-height: 1.35; }
  .note { font-size: 16px; color: #666666; }
  table { font-size: 19px; }
  th { background: #f2f2f2; }
  section.chart img { display: block; margin: 0 auto; }
  section.lead h1 { font-size: 44px; }
  footer { font-size: 13px; color: #999999; }
footer: "Úkol 1 · Vyhledávání firem na Mapy.cz · zdroje: task1_data_analysis/notebooks"
---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Vyhledávání firem na Mapy.cz: co ukazují data o dotazech

Jak dnes vypadá vyhledávání firem, kde viditelně selhává a na co se zaměřit nejdřív

<br>

<span class="note">Vychází z 846 572 vyhledávacích dotazů z Mapy.cz. Každé číslo pochází z notebooků v `task1_data_analysis/notebooks/` a dá se znovu spočítat.</span>

---

# Shrnutí

**Zjištění**
1. **Vyhledávání firem tvoří 18 % všech vyhledávání**, ve dvou podobách: kategorie opakují pár dotazů, hledání firem podle názvu je long tail (dlouhý chvost).
2. **Označení „firma“ je děravé.** 37 % označených jako firma firmou není; asi 22 % hledání se záměrem najít firmu jako firma označeno není *(AI-labeled odhad)*.
3. **Hledání řetězců zřejmě končí prázdné při přiblížené mapě:** 17–20 % při zoom level 13–18, pod 5 % při oddálené.
4. **U dotazů „název + místo“ uživatelé zřejmě odmítají spelling correction** v 16 % případů, 4–6× častěji než jinde.
5. **Žádný sloupec neukazuje úspěch.** Jediný sloupec o výsledku sleduje, jak konkrétní je dotaz.

**Na co se zaměřit, v tomto pořadí:** ① měřit úspěch → ② fallback při prázdné viditelné oblasti → ③ chránit názvy firem před spelling correction → ④ posílat záměr najít firmu do rankingu firem

---

# Data a omezení

| Téma | Podrobnosti |
|---|---|
| **Data** | 846 572 vyhledávání, 11 sloupců. 2 166 poškozených řádků (0,26 %) vyřazeno. |
| **Co chybí** | Časová značka, ID uživatele i session ID (ID relace): nejde sledovat trychtýře, opakovaná hledání ani trendy. Jeden řádek se bere jako jedno vyhledávání. |
| **„Vyhledávání firem“** | Řádky, které produkt zařadil jako `firm` (konkrétní firma), `cat` (druh firmy) nebo `catloc` (název nebo druh + místo): **155 655 řádků, 18,4 %**. Zvoleno proto, že jde o jedinou definici, kterou lze použít na každý řádek. |
| **Význam sloupců** | Datový slovník neexistuje. `query_type`, `qaction` a `correction` jsou vyložené podle svých hodnot; použité interpretace jsou označené na každém slajdu. |
| **AI labeling** | Jedno zjištění používá 600 vyhledávání, kterým záměr přiřadil LLM v roli hodnotitele (LLM-as-a-judge), bez ruční kontroly. Je uvedeno jako odhad. |

<span class="note">Zdroje: 01_profiling [P1], [P3], [P4]; 02_business_scope [B1], [B6]. Otevřené předpoklady: to_verify.md #10, #11, #17, #18, #19.</span>

---

<!-- _class: chart -->

<p class="label">Zjištění 1 · Velikost a tvar</p>

![h:430](../figures/chart1_query_concentration_cs.png)

<div class="rec"><b>Co z toho plyne:</b> jde o dva různé problémy. U hledání <b>kategorií</b> pokryje dobrý ranking malé skupiny nejčastějších dotazů (restaurace, ubytování, lékárna…) velkou část provozu. U hledání <b>podle názvu</b> tvoří 45–60 % řádků dotazy, které se objevily jen jednou: úkolem je tu jednu firmu vůbec najít, takže to nejde ladit dotaz po dotazu.</div>

---

<!-- _class: chart -->

<p class="label">Zjištění 2 · Porozumění dotazu</p>

![h:430](../figures/chart2_label_leakage_cs.png)

<div class="rec"><b>Co z toho plyne:</b> zhruba 22 % vyhledávání se záměrem najít firmu (~26 800 řádků) má typ <code>none</code> nebo <code>text</code>, takže se k rankingu firem nejspíš vůbec nedostane; zároveň třetinu <code>cat</code> tvoří parkoviště, dětská hřiště a tipy na výlet. <b>Nejdřív zlepšit porozumění dotazu, až potom ladit ranking.</b> <i>AI-labeled odhad.</i></div>

---

<!-- _class: chart -->

<p class="label">Zjištění 3 · Prázdné výsledky</p>

![h:430](../figures/chart3_chain_none_by_zoom_cs.png)

<div class="rec"><b>Co z toho plyne:</b> uživatel s mapou přiblíženou na město, který napíše „lidl“, zřejmě nedostane nic, když na obrazovce není žádná pobočka. <b>Když je viditelná oblast prázdná, rozšířit hledání nebo ukázat nejbližší pobočku.</b> Nejméně 3 171 vyhledávání firem končí jako <code>none</code> (2,0 % vyhledávání firem). <i>Opírá se o výklad <code>none</code>, který je třeba potvrdit s týmem vyhledávání.</i></div>

---

<!-- _class: chart -->

<p class="label">Zjištění 4 · Spelling correction</p>

![h:410](../figures/chart4_forcesearched_by_type_cs.png)

<div class="rec"><b>Co z toho plyne:</b> odmítnuté opravy jsou většinou názvy místních firem s místem, např. <i>alphega lékárna jičín</i>, <i>cake bar na poříčí</i>, <i>opava servis přibyla</i>. Spelling correction „opravuje“ názvy, které nezná. <b>Neopravovat slova, která odpovídají názvu firmy v indexu.</b> 10 677 odmítnutých oprav ve vyhledávání firem (6,9 %). <i>Opírá se o výklad <code>forcesearched</code>.</i></div>

---

<!-- _class: chart -->

<p class="label">Zjištění 5 · Měření</p>

![h:430](../figures/chart5_detail_by_specificity_cs.png)

<div class="rec"><b>Co z toho plyne:</b> <code>detail</code> je vysoký, když dlouhý konkrétní dotaz vede rovnou na jedno místo, a nízký u řetězců, jejichž výsledkem je seznam poboček. To není selhání. <b>Dnes nepoznáme, jestli hledání firmy uspělo.</b> Logovat kliknutí na výsledky, pozici kliknutí, akce (trasa, volání, web) a session ID, pak definovat metriku úspěchu.</div>

---

# Na co se zaměřit, v tomto pořadí

| # | Zaměření | Proč (zjištění) | Rozsah v těchto datech |
|---|---|---|---|
| **1** | **Měřit úspěch:** logovat kliknutí, pozici kliknutí, akce a session ID; dohodnout jednu metriku úspěchu | Žádný sloupec neukazuje úspěch (5) | všech 155 655 vyhledávání firem (18,4 %) |
| **2** | **Fallback pro prázdnou oblast:** rozšířit hledání nebo ukázat nejbližší pobočku | Hledání řetězců je při přiblížení prázdné (3) | ≥ 3 171 vyhledávání, 2,0 % vyhledávání firem (dolní mez) |
| **3** | **Chránit názvy firem před spelling correction** | Uživatelé odmítají opravy u dotazů název + místo (4) | 10 677 vyhledávání, 6,9 % (6 933 v `catloc`) |
| **4** | **Posílat záměr najít firmu do rankingu firem** | ~22 % záměru najít firmu má typ `none`/`text` (2) | ~26 800 vyhledávání *(AI-labeled odhad)* |

**Proč nejdřív měření:** bez metriky úspěchu nepoznáme, jestli body 2–4 fungují, ani který z nich je nejdůležitější.
**Než se začne stavět 2 a 3:** ověřit s týmem vyhledávání, co znamená `none` a `forcesearched`. Je to levné a může to změnit obě doporučení.

<span class="note">Rozsahy: 04_figures [F6]. Řádky jsou počítané v tomto datasetu; není známo, jaké období nebo vzorek pokrývá.</span>

---

# Příloha A: metoda a otevřené předpoklady

**Metoda:** 4 notebooky v Pythonu, které lze znovu spustit od začátku do konce: `01_profiling` → `02_business_scope` → `03_outcome_signals` → `04_figures`. ID buněk v hranatých závorkách odkazují na buňku, ze které číslo pochází.

**Interpretace použité v této prezentaci (nepotvrzené, viz `to_verify.md`)**
- **#10** `qaction = detail` = vyhledávání vedlo rovnou na jedno místo, nejde o kliknutí v seznamu *(silné důkazy: 03 [O5], [O8])*
- **#11** `query_type = none` = nic nenalezeno, u řetězců nejspíš nic ve viditelné oblasti *(03 [O3])*
- **#17** `correction = forcesearched` = uživatel trval na původním zápisu *(03 [O7], [O9])*
- **#18** každý řádek je samostatné vyhledávání (9,2 % řádků jsou přesné duplicity) *(01 [P3])*
- **#19** 600 vzorových vyhledávání, kterým záměr přiřadil LLM-as-a-judge; bez ruční kontroly; ±6–10 p. b. u každého typu *(02 [B5])*

---

# Příloha B: jak jsem používal AI

Hodně jsem používal **Claude Code (Claude Opus 5.5) ve VS Code**: psal kód pro analýzu a grafy, provedl labeling vzorku 600 vyhledávání (LLM-as-a-judge) a navrhl texty slajdů. Pracoval podle mých pravidel: navrhuje a já schvaluji každé rozhodnutí, každé číslo pochází ze znovu spustitelného kódu a vše neověřené je zapsané a jako takové označené. Každé sezení jsem řídil a výstupy jsem ověřoval; rozsah, úsudky i sdělení jsou moje.

<span class="note">Úplné prohlášení: `AI_statement_cs.md`. Záznam sezení: `AI_sessions.md`.</span>
