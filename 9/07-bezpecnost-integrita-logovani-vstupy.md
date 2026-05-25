# 07 — Integrita, bezpečnost, logování, kontrola vstupů (~15 min)

Moduly: **`logging`**, **`re`**, **`sqlite3`**. U každého: **co → proč → jak → příklad**.

---

## 1. Kontrola vstupů (validace)

### Co to je
Ověření, že data **zvenku** (uživatel, síť, soubor) jsou **správného typu, rozsahu a formátu**.

### Proč „nikdy nedůvěřuj vstupu“
```python
# uživatel zadá: 999999999999999999999999999999
# nebo: '; DROP TABLE hraci; --
# nebo prázdný string
```
Program bez validace spadne, uloží nesmysl, nebo (u SQL) **SQL injection**.

### Proč je to dobré
- **Stabilita** — program nespadne na `int("abc")`.
- **Bezpečnost** — útočník nemůže zneužít SQL/XSS.
- **Integrita dat** — do DB jde jen to, co smí.

### Checklist validace

| Kontrola | Python |
|----------|--------|
| prázdný | `if not text.strip(): raise ValueError` |
| typ | `int(text)` v try, nebo `text.isdigit()` |
| rozsah | `0 <= vek <= 150` |
| whitelist | `if prikaz not in {"jdi","konec"}: ...` |
| formát | `re.fullmatch(r"...", email)` |

```python
def validuj_skore(text: str) -> int:
    text = text.strip()
    if not text.isdigit():
        raise ValueError("celé nezáporné číslo")
    hodnota = int(text)
    if hodnota > 1_000_000:
        raise ValueError("mimo rozsah")
    return hodnota
```

---

## 2. SQL injection

### Co to je
Útočník vloží SQL do vstupu — místo jména spustí `DROP TABLE`.

### Proč parametrizované dotazy
```python
# NEBEZPEČNÉ — string skládání:
cur.execute(f"SELECT * FROM hraci WHERE jmeno = '{jmeno}'")

# BEZPEČNÉ — DB oddělí kód od dat:
cur.execute("SELECT * FROM hraci WHERE jmeno = ?", (jmeno,))
```

---

## 3. Integrita dat

### Co to je
Data jsou **správná, úplná, konzistentní** — nic se neztratí ani nepoškodí.

### Proč transakce
Převod peněz: odečti z A **a** přičti B — obojí nebo nic.
```python
try:
    cur.execute("UPDATE ucty SET zustatek = zustatek - 100 WHERE id = 1")
    cur.execute("UPDATE ucty SET zustatek = zustatek + 100 WHERE id = 2")
    conn.commit()
except:
    conn.rollback()
    raise
```

### Constraints v DB
`PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL` — databáze sama hlídá pravidla.

---

## 4. Logování

### Co to je
Záznam událostí do souboru/konzole — **kdo, co, kdy**, při chybě i traceback.

### Proč ne jen `print`
- `print` nejde vypnout/změnit úroveň.
- V produkci nechceš debug výpisy u uživatele.
- **`logging`** má úrovně, formát, soubor.

### Proč nelogovat hesla
Log čte admin / útočník s přístupem k serveru.

```python
import logging
log = logging.getLogger(__name__)
log.info("přihlášen user_id=%s", user_id)      # OK
log.error("chyba uložení", exc_info=True)       # + traceback
# log.info("heslo=%s", heslo)   # NIKDY
```

| Úroveň | Kdy |
|--------|-----|
| DEBUG | detail pro vývoj |
| INFO | běžné události |
| WARNING | něco divného |
| ERROR | chyba |
| CRITICAL | fatální |

---

## Co říct u maturity

1. „Validuju typ, rozsah, formát — **`strip()`**, **`isdigit()`**, whitelist, **`raise ValueError`**.“
2. „SQL vždy s **`?`** a tuple — nikdy f-string od uživatele.“
3. „Integrita: **`commit`/`rollback`**, **`PRIMARY KEY`**, **`FOREIGN KEY`**.“
4. „Loguju přes **`logging`** — INFO/ERROR, hesla a tokeny neloguju.“

→ [`08-soubory-serializace.md`](./08-soubory-serializace.md)
