# 06 — Výjimky, aserce, debugování (~15 min)

**Spustitelný kód:** [`24/`](./24/) — rozděleno podle **logiky** (5 skupin), ne podle jednotlivých slov.

Syntax: **`try/except/finally`**, **`raise`**, **`assert`**. U každého: **co → proč → jak → příklad**.

---

## 1. Výjimky

### Co to je
Signál, že nastala **mimořádná situace** — program přeruší běžný tok a hledá **handler** (`except`) výš.

### Proč ne jen `if` všude
```python
# bez výjimek — každá funkce vrací (vysledek, chyba)?
ok, data = nacti_soubor("x.txt")
if not ok:
    if not ok2:
        ...
```
Výjimky **oddělí** hlavní logiku od ošetření chyb — „šťastná cesta“ v `try`, chyby v `except`.

### Proč je to dobré
- **Čitelnost** — ne 5 úrovní vnořených `if`.
- **Automatické šíření** — chyba z hluboké funkce skočí až k tomu, kdo ji umí řešit.
- **`finally`** — uvolníš soubor/DB i když něco spadne.

### Běžné typy v Pythonu

| Výjimka | Kdy | Příklad |
|---------|-----|---------|
| `ValueError` | špatná hodnota | `int("abc")` |
| `TypeError` | špatný typ | `"a" + 1` |
| `KeyError` | chybí klíč | `d["x"]` |
| `IndexError` | mimo list | `[1][99]` |
| `ZeroDivisionError` | / 0 | `10/0` |
| `FileNotFoundError` | soubor | `open("ne.txt")` |

```python
try:
    x = int(input("číslo: "))
    print(10 / x)
except ValueError:
    print("to není číslo")
except ZeroDivisionError:
    print("nulou nedělit")
finally:
    print("konec — vždy")
```

---

## 2. raise — vlastní výjimka

### Co to je
**Vyhodíš** výjimku sám — signalizuješ chybu volajícímu.

### Proč vlastní třída
`raise Exception("něco")` je vágní.  
`raise NeplatnyPrikazError("jdi severr")` — **typ** říká co se stalo, dá se chytit specificky.

```python
class NeplatnyPrikazError(Exception):
    pass

if prikaz not in POVOLENE:
    raise NeplatnyPrikazError(f"neznámý: {prikaz!r}")
```

---

## 3. assert — aserce

### Co to je
Kontrola podmínky, která **musí** platit — „tady je nemožné mít prázdný seznam“.

### Proč NE assert na uživatelský vstup
Při `python -O` se **asserty vynechají** — útočník/obcházení.  
Na vstup od uživatele → **`raise ValueError`**.

| | `assert` | `raise ValueError` |
|---|----------|---------------------|
| Kdo chybu udělal | programátor (bug) | uživatel / data |
| Vypne se s `-O` | ano | ne |

```python
assert len(items) > 0, "interní chyba: prázdný seznam"
if vek <= 0:
    raise ValueError("věk musí být kladný")   # od uživatele
```

---

## 4. Debugování

### Co to je
Hledání **příčiny** bugu — proč program dělá něco jiného než má.

### Proč traceback
Ukáže **celý řetězec volání** — kde přesně spadlo a s jakými hodnotami.

### Nástroje v Pythonu
- **`traceback.print_exc()`** — vytiskne stack
- **`breakpoint()`** — zastaví v debuggeru (F10 krok)
- **`logging.debug(...)`** — místo rozházených `print`

---

## Co říct u maturity

1. „Výjimka oddělí hlavní kód od chyb — chytám **`ValueError`**, **`KeyError`**, ne všechno najednou.“
2. „**`finally`** na **`conn.close()`** — uvolnění zdroje vždy.“
3. „**`assert`** jen na invarianty uvnitř kódu; od uživatele **`raise ValueError`**.“
4. „Debug = **`traceback`** + **`breakpoint()`** — hledám poslední místo kde stav dával smysl.“

→ [`07-bezpecnost-integrita-logovani-vstupy.md`](./07-bezpecnost-integrita-logovani-vstupy.md)
