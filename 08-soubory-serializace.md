# 08 — Soubory a serializace (~15 min)

Moduly: **`open()`**, **`json`**, **`csv`**, **`pickle`**. U každého: **co → proč → jak → příklad**.

---

## 1. Soubory

### Co to je
Data **trvale** na disku — po vypnutí programu zůstanou.

### Proč `with open(...)`
```python
f = open("data.txt")
# ... když tady spadne výjimka, soubor zůstane otevřený
f.close()

with open("data.txt") as f:
    ...
# automaticky close() i při chybě — jako finally
```

### Proč vždy `encoding="utf-8"`
Windows default může být `cp1250` — soubor s **`č`** a **`ř`** bez UTF-8 = **`UnicodeDecodeError`**.

| Režim | Účel |
|-------|------|
| `"r"` | čtení textu |
| `"w"` | zápis (smaže obsah) |
| `"a"` | přidat na konec |
| `"rb"` / `"wb"` | binární (obrázky, pickle) |

---

## 2. Serializace

### Co to je
Převod **objektu/struktury v paměti** → **formát pro disk nebo síť** (text nebo bytes).  
Deserializace = opačně.

### Proč to potřebuješ
- Uložit **stav hry** (jméno, inventář, místnost).
- Poslat data **na web** (JSON).
- Konfigurace programu v souboru.

### Který formát kdy

| Formát | Proč ho použít | Modul |
|--------|----------------|-------|
| **JSON** | web, konfigurace, čitelné | `json` |
| **CSV** | tabulky, Excel | `csv` |
| **pickle** | jen Python interně | `pickle` — **ne z internetu** |
| **XML** | starší systémy | `xml.etree` |

### Proč JSON ne pickle na síť
Pickle umí spustit **libovolný kód** při načtení — útočník pošle škodlivý `.pkl`.  
JSON = jen data (dict, list, str, int…) — bezpečnější.

```python
import json

stav = {"jmeno": "Robin", "skore": 10, "inventar": ["meč"]}

with open("save.json", "w", encoding="utf-8") as f:
    json.dump(stav, f, ensure_ascii=False, indent=2)

with open("save.json", "r", encoding="utf-8") as f:
    nacteno = json.load(f)
```

### Vlastní třída — JSON neumí objekt přímo
```python
def postava_to_dict(p: Postava) -> dict:
    return {"jmeno": p.jmeno, "inventar": list(p._inventar)}
```
(Navazuje na mapování entit — soubor 12.)

---

## Co říct u maturity

1. „Soubor: **`with open(cesta, 'r', encoding='utf-8')`** — **`with`** kvůli zavření.“
2. „Serializace = objekt → text; **`json.dump`** / **`json.load`** pro dict a list.“
3. „Vlastní třídu ukládám přes **`to_dict()`** — JSON nezná Python objekty.“
4. „**pickle** jen lokálně — z internetu **`json`** + validace.“

→ [`09-testovani-unit-dokumentace.md`](./09-testovani-unit-dokumentace.md)
