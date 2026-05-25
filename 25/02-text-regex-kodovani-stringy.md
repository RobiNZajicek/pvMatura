# 02 — Text, regex, kódování, stringy (~15 min)

Typ: **`str`**. Moduly: **`re`**, **`json`**. U každého pojmu: **co → proč → jak → příklad**.

---

## 1. String (`str`)

### Co to je
Textový řetězec znaků — v paměti Unicode, typ **`str`**, **immutable**.

### Proč skoro všechno v programu projde stringem
- **`input()`** vrací vždy `str` — i když uživatel napíše `42`.
- Soubory, HTTP, JSON = text nebo bytes převedené na text.
- Příkazy ve hře: `"jdi sever"` musíš **rozdělit a pochopit**.

### Proč immutable
```python
s = "ahoj"
# s[0] = "A"   # TypeError — nemůžeš měnit znak
s = s + "!"    # vytvoří NOVÝ string "ahoj!"
```
Bez immutable by sdílené stringy v paměti mohly měnit jiné části programu.

### Konkrétní metody

| Metoda | Co dělá | Příklad |
|--------|---------|---------|
| `.strip()` | ořízne mezery/`\n` | `"  a  ".strip()` → `"a"` |
| `.lower()` / `.upper()` | velikost písmen | `"Ahoj".lower()` → `"ahoj"` |
| `.split(sep)` | rozdělí na list | `"a,b".split(",")` → `["a","b"]` |
| `sep.join(list)` | spojí list | `"-".join(["a","b"])` → `"a-b"` |
| `.replace(old, new)` | nahradí text | |
| `.find(sub)` | index nebo -1 | |
| f-string | formátování | `f"{jmeno}: {skore}"` |

```python
vek_text = input("Věk: ")   # "17" — string!
vek = int(vek_text)         # 17 — int
```

---

## 2. Parsování textu

### Co to je
Převod **textu** na **strukturu** programu rozumí — `list`, `dict`, tuple.

### Proč to potřebuješ
Uživatel píše `"  Jdi   Sever  "` — program musí získat akci `"jdi"` a argument `"sever"`.

### Jak v Pythonu
```python
prikaz = "  Jdi   Sever  "
prikaz = prikaz.strip().lower()   # "jdi sever"
slova = prikaz.split()          # ["jdi", "sever"]
akce = slova[0]                 # "jdi"
argumenty = slova[1:]           # ["sever"]
```

### Proč JSON místo vlastního formátu
Vlastní formát `"Robin;10;meč,lektvar"` — snadno rozbiješ, těžko validuješ.  
**JSON** = standard, knihovna `json`, stejný formát jako web API.

```python
import json
data = json.loads('{"jmeno": "Robin", "skore": 10}')
print(data["jmeno"])   # Robin
print(type(data["skore"]))  # int — json.loads převede typy
```

---

## 3. Regulární výrazy (`re`)

### Co to je
**Vzor** popisující tvar textu — „celé číslo“, „email“, „datum DD.MM.RRRR“.

### Proč ne jen `.split()` nebo `.isdigit()`
- `"  -42  "` — split nestačí na všechny mezery a minus.
- Email `a@b.cz` — bez regexu píšeš desítky `if`.
- Z logu `"Error code 404 at 12:30"` chceš vytáhnout **všechna čísla** najednou.

### Proč je to dobré
- Jedna řádka místo 20 podmínek.
- Validace **formátu** (ne jen obsahu).

### Kdy NE regex
Parsování celého JSON/XML — použij **`json.load`**, ne regex.

### Python — modul `re`

```python
import re

re.fullmatch(r"-?\d+", "42")       # celé číslo — Match
re.fullmatch(r"-?\d+", "42.5")     # None — není celé

re.findall(r"\d+", "mám 3 jablka a 15 hrusí")  # ['3', '15']

m = re.match(r"(\d{2})\.(\d{2})\.(\d{4})", "21.05.2026")
den, mesic, rok = m.groups()   # ("21", "05", "2026")
```

| Znak | Význam |
|------|--------|
| `\d` | číslice |
| `\w` | písmeno, číslice, `_` |
| `+` | 1 a více |
| `^` `$` | začátek / konec celého řetězce (u `fullmatch`) |

---

## 4. Kódování — Unicode, UTF-8, bytes

### Co to je
- **`str`** = text v paměti (Unicode — abstraktní znaky).
- **`bytes`** = surové bajty na disku/síti.
- **UTF-8** = nejběžnější mapování znak → bajty (č = 2 bajty, emoji víc).

### Proč to potřebuješ
Bez `encoding="utf-8"` u souboru s **`č`** a **`ř`** dostaneš **`UnicodeDecodeError`**.  
Socket posílá **`bytes`**, ne `str` — musíš **`encode`** / **`decode`**.

### Python
```python
text = "čaj"
b = text.encode("utf-8")     # b'\xc4\x8daj' — 5 bajtů
text2 = b.decode("utf-8")  # "čaj"

with open("data.txt", "r", encoding="utf-8") as f:
    obsah = f.read()
```

| Chyba | Příčina |
|-------|---------|
| `UnicodeDecodeError` | špatné encoding u `open()` |
| `'str' has no attribute 'decode'` | už máš str, ne bytes |

---

## Co říct u maturity

1. „**`str`** je immutable — měním metodami **`strip`, `split`, `join`**; **`input()`** vrací vždy string.“
2. „Parsuju text na strukturu — ve hře **`split()`**, pro data **`json.loads()`**.“
3. „**Regex** v modulu **`re`** — **`fullmatch`** na validaci formátu, **`findall`** na extrakci.“
4. „V paměti **`str`**, na disk **`bytes`** — vždy **`encoding='utf-8'`** u **`open()`**.“

→ [`03-oop-principy-agregace-kompozice.md`](./03-oop-principy-agregace-kompozice.md)
