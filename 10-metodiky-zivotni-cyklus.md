# 10 — Metodiky a životní cyklus SW (~15 min)

Teorie procesu — propoj s **tvým Python projektem**. U každého: **co → proč → příklad**.

---

## 1. SDLC (životní cyklus softwaru)

### Co to je
Fáze od **nápadu** po **údržbu** — jak se software vyrábí systematicky.

### Proč to existuje
Bez procesu: chaos, zapomenuté testy, nasazení rozbité verze.  
SDLC = **kontrolní body** — víš kdy je hotovo analýza, kdy test, kdy release.

### 6 fází + tvůj příklad

| Fáze | Co děláš | `textova_hra.py` |
|------|----------|------------------|
| Analýza | co má dělat | naučit OOP principy |
| Návrh | třídy, soubory | `Postava`, kroky 1–7 |
| Implementace | kód | Python třídy a metody |
| Testování | pytest, ruční běh | `python textova_hra.py` |
| Nasazení | spustitelný produkt | `.py` + README |
| Údržba | opravy, rozšíření | DB, vzory |

---

## 2. Waterfall vs Agile

### Co to je
- **Waterfall** — všechno naplánuješ dopředu, jdeš po fázích.
- **Agile/Scrum** — krátké **sprinty**, dodáváš **fungující kousky**, reaguješ na změny.

### Proč Agile u školního projektu
Po týdnu zjistíš že DB nestíháš — ve Waterfallu pozdě.  
V Agile přesuneš DB do dalšího sprintu, OOP increment už běží.

| | Waterfall | Scrum |
|---|-----------|-------|
| Změna požadavků | drahá | běžná |
| Výstup | jednou na konci | každý sprint |
| Plán | pevný dopředu | backlog + sprint |

**Scrum pojmy:** Product backlog, Sprint (1–4 týdny), Daily standup, Review, Retrospective.

---

## 3. Git, CI/CD, code review

### Proč Git
Historie změn — „co jsem rozbil včera“, větve pro experimenty.

```bash
git commit -m "krok 3: inventář"
git branch feature/dedicnost
```

### Proč CI/CD
Po pushi automaticky **`pytest`** — chybu chytíš dřív než učitel.

### Proč code review
Druhý pár očí najde bug a špatný návrh dřív než maturity.

---

## Co říct u maturity

1. „SDLC: u projektu nejdřív požadavky, návrh tříd, kód v Pythonu, test, README.“
2. „Agile = sprinty — každý týden něco běží, ne vše až na konci.“
3. „Git pro verze, CI pro automatické testy po commitu.“

→ [`11-navrhove-vzory.md`](./11-navrhove-vzory.md)
