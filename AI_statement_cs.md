# Jak jsem v zadání používal AI

Zadání se u obou úkolů ptá, *do jaké míry (a s čím přesně) vám pomáhala umělá inteligence*.

**Stručně:** AI jsem používal hodně, jako pracovní nástroj, pod přísnou kontrolou. V obou úkolech jsem po celou dobu pracoval s **Claude Code (model Claude Opus 5.5) ve VS Code**. AI odvedla většinu výkonu: kód, běhy analýz a první verze textů. Já jsem nastavil pravidla, udělal každé rozhodnutí, řídil práci a ověřoval, co z ní vzešlo. Úplný záznam po jednotlivých sezeních je v `AI_sessions.md`.

## Jak jsem práci kontroloval

Tato pravidla jsem zapsal do instrukcí projektu (`CLAUDE.md`) ještě předtím, než začala jakákoli analýza. AI se jimi řídí v každém sezení:

1. **Nejdřív navrhnout, pak počkat na můj souhlas.** U každého rozhodnutí (rozsah, definice, která zjištění zařadit, volba grafů, doporučení, struktura dokumentu) AI navrhne možnosti s doporučením a zastaví se. Nic se neprovede, dokud to neschválím. Bez samostatného schválení běží jen mechanická práce v rámci schváleného plánu, například psaní kódu nebo oprava chyby.
2. **Žádná vymyšlená čísla ani tvrzení.** Každé číslo ve výstupech pochází z notebooku v tomto repozitáři, který lze znovu spustit, a u každého je odkaz na buňku, která ho spočítala. AI nesmí doplňovat mezery obecnými znalostmi o Seznamu, Mapy.cz nebo Firmy.cz.
3. **Co není ověřené, se zapíše, ne tvrdí.** Vše nepotvrzené (co znamená sloupec v datech, interpretace, fakt o produktech) jde do `to_verify.md` (24 položek). Výstupy tyto body označují jako interpretace nebo odhady, ne jako fakta.
4. **Každé sezení se zaznamenává** v `AI_sessions.md`: cíl, co udělala AI, co jsem rozhodl já, výstupy. Každé sezení pokrývá jeden malý úkol a končí jedním commitem.

Všechno, co AI vytvořila, jsem přečetl a před schválením zkontroloval. Jedna část byla úsudkem AI záměrně: AI provedla labeling vzorku 600 vyhledávání podle záměru metodou **LLM-as-a-judge**, což je standardní metoda pro labeling ve velkém. Tyto labely jsem nekontroloval jeden po druhém, proto je každé zjištění, které na nich stojí, označené jako „AI-labeled odhad“ i se svou statistickou chybou.

**Ověřování v praxi:**

- Před dokončením jsem nechal všech pět notebooků znovu spustit nad surovými daty a každé číslo v obou výstupech porovnat s čerstvým výsledkem.
- Kontroly zachytily skutečné chyby, které se pak opravily: dvě chybné citace při psaní úkolu 2, číslo ve storyline, které neplatilo (37 %, ne ~30 %), a při závěrečné kontrole větu v návrhu, která přiřazovala podíly z dat špatným typům dotazů.
- PDF se zadáním obsahovalo skrytý text určený jazykovým modelům (prompt injection). AI ho nahlásila; potvrdil jsem, že se podle něj nesmí postupovat, a nechal jsem repozitář, dataset a stažené webové stránky prověřit, jestli neobsahují další. Žádné se nenašly.

## Úkol 1: analýza dat

| AI udělala | Já jsem |
| --- | --- |
| Přeložila zadání do angličtiny; založila repozitář | Stanovil výše uvedená pracovní pravidla; schválil nástroje a formáty výstupů, které AI navrhla |
| Napsala veškerý analytický kód (notebooky `01`–`04`) a pět grafů | Rozhodl, co se počítá jako „vyhledávání firem“ (`firm` + `cat` + `catloc`) |
| Provedla labeling náhodného vzorku 600 vyhledávání podle záměru (LLM-as-a-judge) | Rozhodl používat tyto labely jen jako odhad |
| Navrhla interpretace nezdokumentovaných sloupců a zapsala je jako nepotvrzené | Rozhodl postavit příběh na datech, ne na svých dřívějších hypotézách o produktu |
| Navrhla storyline, texty slajdů a znění doporučení | Schválil nebo upravil storyline, grafy, pořadí doporučení a texty |
| Vyrenderovala slajdy a zkontrolovala rozvržení | Přečetl a schválil výslednou prezentaci |

## Úkol 2: produktový návrh

| AI udělala | Já jsem |
| --- | --- |
| Prošla 39 snímků obrazovky z mého ručního testování Mapy.cz a Firmy.cz a přepsala je do poznámek, s prvním posouzením každého výsledku (označeným jako posouzení AI) | Všechna ruční vyhledávání provedl sám |
| Napsala notebook `05` (jak často uživatelé píšou slova jako „nejlepší“, „levný“, „otevřeno“) | Schválil dodatečnou analýzu a pravidla pro práci s podklady |
| Přečetla veřejnou nápovědu Seznamu k Firmy.cz a shrnula ji s citacemi a odkazy | Rozhodl ponechat placenou aukci, ale až nad relevance floor; definoval „přivádění zákazníků“ jako kontaktování |
| Navrhla typy dotazů, váhy signálů podle typu, metriky a rizika | Schválil nebo upravil každý návrh; zvolil logování jako první krok |
| Nakreslila diagram pipeline; napsala a přepracovala text | Určil strukturu a délku dokumentu a zkontroloval text |

## Rozsah

- **AI:** většina výkonu, tedy kód, zpracování dat, labeling vzorku, shrnutí rešerší a první verze textů.
- **Já:** pracovní metoda a její pravidla, každé rozhodnutí, ruční testování produktu, řízení každého sezení a čtení a ověření všech výstupů. Závěry a doporučení v obou výstupech jsou moje.
