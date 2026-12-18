---
title: "Zlepšení vyhledávání na Firmy.cz"
lang: cs
---

# 1. Současné řešení a jeho nedostatky

**Jak dnes funguje ranking.** Podle nápovědy Seznamu závisí ranking na typu dotazu:

- **dotazy na kategorii:** řazené podle paltby firmy do aukce v dané kategorii;
- **dotazy na značku:** aukce je neovlivňuje;
- **fulltextové dotazy:** řazené podle textové relevance, mezi podobnými výsledky rozhoduje výše částky.

Hodnocení jsou vážené podle stáří recenzí a recenze se moderují.

**Nedostatky**

1. **Slova vyjadřující potřebu se porovnávají jako text.** Dotazy „nejlepší kadeřník“ a „levný autoservis“ vracejí firmy, jejichž název nebo popis tato slova obsahuje; „lékárna otevřeno“ zúží výsledky na jedinou lékárnu, místo aby ukázal ty, které mají právě otevřeno. Vyhraje každý, kdo si ta slova napíše do profilu.
2. **Na naléhavé potřeby se nabízejí zavřené firmy.** U dotazu „pohotovost“ jsou první dva výsledky zavřené a nejde o pohotovostní služby.
3. **V Dotazech na kategorii převládají slabé výsledky.** U dotazu „kadeřník“ jsou první dva výsledky e-shopy s prodlužováním vlasů na jedné adrese. Instalatér se 4 recenzemi je výš než instalatér s 31; nepoznáme, jestli to způsobuje hodnocení, nebo aukce.
4. **Neurčité potřeby selhávají.** „Kam s dětmi“ vrací jeden nerelevantní výsledek. Na Mapy.cz nevrací „kde se najíst levně“ nic.
5. **Dotazy jsou špatně pochopené.** Na Mapy.cz není odhadem 22 % vyhledávání se záměrem najít firmu rozpoznáno jako vyhledávání firem a 37 % toho, co je jako vyhledávání firem označeno, firma není.
6. **Úspěch nejde měřit.** Logy Mapy.cz neobsahují žádný signál o tom, jestli vyhledávání pomohlo.

Společná příčina: vyhledávání nerozpozná potřebu, která za dotazem stojí. A tam, kde pořadí určuje aukce, může cena převážit relevanci.

# 2. Cíle

1. **Správná firma v top 3 pro každý typ dotazu** (definováno v tabulce níže).
2. **Víc vyhledávání končí kontaktováním firmy** (volání, web, trasa, rezervace), přičemž se prostor rozděluje férově, ne jen mezi největší nebo platící firmy.
3. **Zachovat placený model, ale zároveň relevanci:** aukce řadí jen výsledky, které už dotazu odpovídají. Platba posune firmu výš v rámci dobré sady výsledků, nikdy ji do ní nedostane.

| typ dotazu | uživatel potřebuje | ideální top 3 |
|---|---|---|
| **Firma podle názvu** (`alza`, `billa hradec králové`) | tu firmu, správnou pobočku | jmenovaná firma (pobočka nejblíž uživateli nebo výřezu mapy), pak její další pobočky poblíž; nikdy nepreferovat pouze podobný název |
| **Druh firmy v místě** (`instalatér brno`) | správný druh firmy a poblíž, možnosti k porovnání | tři *různé* firmy daného druhu poblíž, s hodnocením podloženým dostatkem recenzí a s možností je kontaktovat |
| **Naléhavá potřeba** (`pohotovost`, `zámečník`) | pomoc **hned** | tři firmy, které mají právě otevřeno, nejbližší první, každá s telefonem |
| **Neurčitá potřeba** (`kam s dětmi`) | nápady, jaký druh firmy hledat | několik vhodných druhů firem poblíž, nebo výzva k upřesnění; nikdy jeden náhodný výsledek |

Na Mapy.cz produkt zařazuje 5,6 % vyhledávání jako konkrétní firmu, 7,8 % jako druh firmy a 5,0 % jako název nebo druh plus místo; pro naléhavé ani neurčité potřeby označení nemá. Slova vyjadřující potřebu („nejlepší“, „levný“, „otevřeno“) upřesňují druhý typ a uživatelé je píšou zřídka: v 0,24 % vyhledávání firem. Naléhavost je proto nutné odvodit i z kategorie (pohotovosti, lékárny, zámečníci). **Když nic nesedí, říct to** a nabídnout širší oblast, místo aby se seznam zaplnil čímkoli nebo nezobrazil nic.

# 3. Metriky

**Offline, před nasazením.** Labelled set skutečných dotazů, rozdělený podle typu. Hodnotitelé známkují každý výsledek jako *výborný / dobrý / přijatelný / špatný* podle pravidel odvozených z tabulky výše; u naléhavé potřeby je zavřená firma nanejvýš *přijatelná*. Lze použít LLM-as-a-judge.

- Pro každý typ:
  - NDCG@3
  - podíl dotazů s dobrým výsledkem v top 3
  - správná firma na pozici 1 (dotazy podle názvu)
  - podíl firem, které mají právě otevřeno (naléhavé dotazy)
  - podíl dotazů bez relevantního výsledku
- **Podmínka nasazení:** žádný typ se nezhorší a cílový typ se zlepší.

**Online, po nasazení**, pro každý typ dotazu:

- **Hlavní:** podíl vyhledávání, která končí kontaktováním firmy.
- **Vedlejší:** kliknutí na top 3, podíl přeformulovaných dotazů, podíl dotazů bez výsledku, čas do prvního kontaktování.
- **Guardrails (ochranné metriky):** příjmy z aukce a provoz platících klientů; jak se kontaktování rozděluje mezi firmy (podíl, který připadne několika největším, a podíl malých a nových firem); latence.

**Bezpečné testování**

1. Shadow run (stínový provoz): spočítat nový ranking, ale nezobrazovat ho.
2. Interleaving, které potřebuje málo provozu.
3. A/B test na malém podílu provozu, s metrikami a délkou stanovenými předem.
4. Postupné nasazení po jednotlivých typech dotazů, s kill switch.
5. Dlouhodobá kontrolní skupina (holdout).

Žádnou z online metrik dnes nejde spočítat, proto je na prvním místě logování (oddíl 5).

# 4. Navrhovaná zlepšení

![](figures/pipeline_cs.png)

**Signály a jejich váha podle typu dotazu** (relativní; přesné váhy se naučí, až bude k dispozici labelled set):

| signál | název | druh + místo | naléhavá | neurčitá | proč |
|---|---|---|---|---|---|
| shoda v názvu | **rozhodující** | nízká | nízká | – | jinde svádí ke keyword stuffing (plnění textu klíčovými slovy) |
| shoda kategorie | nízká | **rozhodující** | vysoká | vysoká | určuje kandidáty |
| vzdálenost | vysoká u řetězců | vysoká | **vysoká** | střední | vybírá pobočku; naléhavost |
| právě otevřeno | nízká | nízká (vysoká, je-li v dotazu) | **filtr** | nízká | podstata naléhavosti |
| hodnocení upravené podle počtu recenzí | nízká | **vysoká** | střední | střední | hlavní signál kvality |
| strukturovaná data: ceny, tagy, nonstop | – | střední (vysoká se slovem potřeby) | vysoká | střední | „levný“ podle skutečných cen |
| možnosti kontaktu | nízká | střední | vysoká (telefon) | nízká | v naléhavé situaci lidé volají |
| popularita, se stropem | střední | střední | nízká | střední | skutečná firma mezi podobně pojmenovanými |
| text popisu | nízká | nízká | nízká | střední | snadno zneužitelný |

**Upravené hodnocení:** každé hodnocení přiblížit k průměru kategorie, tím silněji, čím méně má recenzí (Bayesian average), takže 4,9 ze 4 recenzí už neporazí 4,8 z 31. Navazuje to na stávající váhu podle stáří recenzí, které Seznam používá. **Strukturovaná data** (ceníky, tagy, vybavení) už v profilech firem jsou, ale ve vyhledáváních, která jsem zkoušel, se zřejmě neprojevila. Osobní historie se nepoužívá: problémy se soukromím a pro katalog firem jsou důležitější poloha a čas.

**Pořadí vývoje:** nejdřív transparentní pravidla pro každý typ dotazu, aby šla ručně zkontrolovat. Pak learning to rank (gradient-boosted trees), až budou k dispozici logy a labely. Když je typ dotazu nejistý, zobrazit smíšené výsledky.

| riziko | zmírnění |
|---|---|
| **Zvýhodnění velkých firem:** recenze a popularita se samy posilují; e-shop s 1 364 recenzemi vedl u dotazu „kadeřník“ | upravené hodnocení, popularita se stropem, guardrail na rozdělení kontaktování, několik pozic pro testování nových firem |
| **Manipulace:** slova vyjadřující potřebu v názvech a popisech; jeden vlastník uvedený dvakrát; falešné recenze | nízká váha textu popisu, jeden záznam na vlastníka, stávající moderování recenzí |
| **Chybějící data:** chybí otevírací doba, zatím žádné recenze | neznámou hodnotu brát jako neutrální, ne jako nulu; nové firmy začínají na průměru kategorie |
| **Placené vs. relevantní:** pořadí řízené aukcí; odznak TOP FIRMA jen s placeným tarifem; výsledky, které vypadají jako placené, bez označení | relevance floor, aukce jen nad ním, označit placené pozice (dohodnout s obchodním oddělením) |

# 5. Další krok: měřit, co uživatelé dělají

**Proč právě tohle.** Každé zlepšení výše se musí prokázat metrikami z oddílu 3 a žádnou z nich dnes nejde spočítat. Logování:

- nepředstavuje žádné riziko pro uživatele ani pro příjmy;
- dá výchozí stav, se kterým se porovná každý další test;
- ukáže, které typy dotazů selhávají nejvíc, a tím rozhodne o první změně ranking systému.

**Zadání pro vývojáře: logování výsledků vyhledávání**

- **Cíl:** u každého vyhledávání na Firmy.cz (web i aplikace) zaznamenat, co se zobrazilo a co uživatel udělal, aby šlo pro každý typ dotazu spočítat podíl vyhledávání s kontaktováním, bez výsledku a s přeformulováním.
- **Events:**
  1. **search**: dotaz tak, jak byl napsán a jak byl proveden (po opravě nebo přepisu); použitá poloha a její zdroj (napsaná, výběr lokality, zařízení); filtry a řazení; typ dotazu, pokud je rozpoznán; čas; zařízení; jazyk rozhraní; anonymní session ID.
  2. **results**: pro každou pozici ID firmy, zda je placená (a jaký má tarif) a zda šlo o jednu položku, nebo o seznam; navíc celkový počet výsledků.
  3. **interaction**: otevření detailu a každé kontaktování (volání, web, trasa, rezervace nebo poptávka), s pozicí.
- **Mimo rozsah:** jakékoli změny rankingu nebo UI; uživatelské profily.
- **Výstup:** denní tabulka, jeden řádek na vyhledávání, s jeho výsledky a interakcemi. Session ID se obměňuje a není propojené s přihlášením; doba uchování podle pravidel Seznamu pro ochranu soukromí (potvrdit s právním oddělením).
- **Hotovo, když:**
  - počet událostí search odpovídá počtu požadavků na serveru;
  - testovací sezení na webu i v aplikaci vytvoří očekávané události;
  - dashboard ukazuje denní podíl vyhledávání s kontaktováním, bez výsledku a s přeformulováním podle typu dotazu a platformy.
- **Otevřené otázky:**
  - Co se už loguje?
  - Dá se hovor sledovat i po klepnutí na tlačítko?
  - Umí stávající kód rankingu logovat typ dotazu?

**Potom:** sestavit labelled set, změřit výchozí stav a podle toho, co selhává nejvíc, vybrat první změnu rankingu.

\newpage

# Kde pomohou velké jazykové modely a kde ne

**Pomohou: v offline nebo předpočítané práci, kterou kontrolují lidé.**

- **Neurčité potřeby:** přiřadit frázi jako `kam s dětmi` vhodným kategoriím. Spouštět dávkově nad častými dotazy, výstup zkontrolovat a servírovat z cache: bez dodatečných nákladů nebo zpoždění u každého vyhledávání.
- **Varianty dotazů:** překlepy a fonetické zápisy (`mekdonald`), synonyma.
- **Získávání atributů** z popisů a recenzí (nonstop provoz, cenová hladina, služby) do strukturovaných polí, která lze použít jako signály.
- **Předběžný labeling testovací sady**, přičemž každý label kontrolují lidé.
- Seznam už zobrazuje shrnutí recenzí psaná AI; tato použití jsou stejného druhu.

**Nepomohou:**

- **Jako ranking v reálném čase:** na každé vyhledávání příliš pomalé a drahé, těžko vysvětlitelné, nestabilní mezi běhy.
- **Jako zdroj faktů o firmách:** vymyšlená otevírací doba je horší než chybějící.
- **Jako jediný soudce relevance:** jeho preference by se nenápadně staly definicí „relevantního“.
- **Nad textem, který píšou firmy, bez kontroly:** popis může skrývat instrukce určené modelu. Zadání tohoto úkolu takový skrytý text obsahovalo (viz použití AI níže).

# Příloha

**Z čeho návrh vychází.** Opírá se o tři zdroje; žádný z nich nejsou vlastní logy Firmy.cz, ke kterým nemám přístup:

- **Data o vyhledávání z Mapy.cz:** 846 tis. vyhledávání, analyzovaných v Pythonu. Mapy.cz jsou jiný produkt, takže jejich čísla beru pro Firmy.cz jako orientační, ne přesná.
- **Vyhledávání, která jsem ručně zadal** na Firmy.cz a Mapy.cz během jednoho sezení. Jsou to příklady, ne četnosti.
- **Veřejná nápověda Seznamu** k Firmy.cz, která popisuje, jak fungují ranking a recenze.

**Co není ověřené**

- **Nápověda může být zastaralá.** Není datovaná a v části si odporuje: u faktorů rankingu a u výpočtu celkového hodnocení.
- **Zjištění z Mapy.cz nemusí platit pro Firmy.cz.** Produkty se liší: vyhledávání na Mapy.cz se řídí viditelnou mapou, Firmy.cz používají výběr lokality.
- **Ručně zadaná vyhledávání:** jeden uživatel, jedno sezení, ze zahraničí, s lokalitou nastavenou na Brno. Příklady ukazují, že problém existuje, ne jak je častý. To, že se slova vyjadřující potřebu porovnávají jako text, je odvozeno ze tří vyhledávání.
- **Odhady 22 % / 37 %** pocházejí z 600 vyhledávání, kterým labely přiřadil LLM v roli hodnotitele (LLM-as-a-judge); člověk je nekontroloval jedno po druhém.
- **Význam polí v logu Mapy.cz** (např. jestli vyhledávání skončilo zobrazením detailu) je odvozený z dat, ne zdokumentovaný.
- **Výsledky s tlačítky navíc nebo s logem jsou pravděpodobně placené.** Nápověda uvádí, že placené profily dostávají logo a kontaktní tlačítka; výslovné označení „reklama“ se nenašlo.

**Odkud jsou čísla** (notebooky v `task1_data_analysis/notebooks/`)

| číslo | zdroj |
|---|---|
| 846 tis. vyhledávání; konkrétní firma 5,6 %, druh firmy 7,8 %, název nebo druh + místo 5,0 % vyhledávání | `01_profiling`, buňky P1, P4 |
| 22 % záměru najít firmu není rozpoznáno jako firma; 37 % vyhledávání označených jako firma firma není | `04_figures`, buňky F2, F6 |
| žádný signál úspěchu v logu | `03_outcome_signals`, buňka O8 |
| slova vyjadřující potřebu v 0,24 % vyhledávání firem | `05_modifier_queries`, buňka Q3 |

- Ručně zadaná vyhledávání: snímky obrazovky v `notes/screenshots/`, popsané v `notes/product_exploration.md`.
- Nápověda: napoveda.firmy.cz, přečteno 18. 12. 2026. Citace a URL jsou v `notes/public_sources.md`.

**Jak byla použita AI.** Hodně jsem používal Claude Code (Claude Opus 5.5) ve VS Code: provedl podpůrné analýzy dat, shrnul veřejnou nápovědu Seznamu, ke každému rozhodnutí navrhl možnosti a napsal koncept tohoto textu. Pracoval podle mých pravidel: navrhuje a já schvaluji, každé číslo pochází ze znovu spustitelného kódu a vše neověřené je jako takové uvedeno (výše). Strukturu i všechna rozhodnutí včetně prvního kroku jsem určil já a text jsem ověřil. Úplné prohlášení je v `AI_statement_cs.md`.
