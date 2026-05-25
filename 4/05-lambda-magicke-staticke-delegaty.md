# 05 — Lambda, magické metody, statické metody, delegát (~15 min)

U každého: **co → proč → jak v Pythonu → příklad**.

---

## 1. Lambda (anonymní funkce)

### Co to je
Malá funkce **bez jména**: `lambda parametr: výraz` — jen **jeden výraz**, ne blok kódu.

### Proč existuje
Někdy potřebuješ funkci **jen na jedno místo** — třeba „seřaď podle druhého prvku tuple“.  
Psát `def porovnej_hrace(h): return h[1]` pro jeden řádek je zbytečně dlouhé.

### Proč NE lambda všude
- Nelze víc řádků, `if/else` jen zkráceně.
- Složitá logika = **`def nazev()`** — čitelnější, testovatelné.

### Kdy lambda použít
| Situace | Příklad |
|---------|---------|
| `sorted` / `.sort(key=...)` | `key=lambda x: x[1]` |
| `map` / `filter` | `map(lambda n: n*2, cisla)` |
| krátký callback | `button.on_click(lambda: print("klik"))` |

```python
hraci = [("Ana", 30), ("Bob", 10)]
hraci.sort(key=lambda h: h[1])   # podle skóre — druhý prvek
```

---

## 2. Magické metody (`__jmeno__`)

### Co to je
Speciální metody, které Python **automaticky volá** při operaci — `print`, `==`, `+`, `len`…

### Proč je potřebuješ
Bez `__str__` ti `print(postava)` vypíše `<__main__.Postava object at 0x...>` — k ničemu pro hráče.  
S `__str__` vypíše `"Robin (100 HP)"`.

Bez `__eq__` porovnání `hrac1 == hrac2` porovná **identitu objektu** (jestli je to stejný objekt v paměti), ne obsah.

Bez `__add__` nemůžeš psát `zlato_a + zlato_b` — musíš volat vlastní metodu.

### Proč je to dobré
- Tvoje třída se **chová jako vestavěný typ** — `a + b`, `a == b`, `len(obj)`.
- U maturity: „propojím objekt s operátory jazyka“.

---

### Přehled — co píšeš a co se zavolá

#### A) Reprezentace (výpis)

| Napíšeš | Python zavolá | K čemu |
|---------|---------------|--------|
| `print(obj)` | `__str__` | hezký text pro uživatele |
| `repr(obj)` | `__repr__` | technický popis pro debug |

```python
class Postava:
    def __init__(self, jmeno: str, hp: int):
        self.jmeno = jmeno
        self.hp = hp

    def __str__(self) -> str:
        return f"{self.jmeno} ({self.hp} HP)"      # pro hrace

    def __repr__(self) -> str:
        return f"Postava({self.jmeno!r}, {self.hp})"  # pro programatora

p = Postava("Robin", 100)
print(p)        # Robin (100 HP)
print(repr(p))  # Postava('Robin', 100)
```

**Rozdíl:** `__str__` = lidsky čitelné, `__repr__` = přesné, ideálně aby z něj šlo objekt zrekonstruovat.

---

#### B) Porovnávání (equal, greater…)

| Napíšeš | Python zavolá |
|---------|---------------|
| `a == b` | `__eq__` |
| `a != b` | `__ne__` (nebo opak `__eq__`) |
| `a < b` | `__lt__` |
| `a <= b` | `__le__` |
| `a > b` | `__gt__` |
| `a >= b` | `__ge__` |

```python
class Hrac:
    def __init__(self, jmeno: str, skore: int):
        self.jmeno = jmeno
        self.skore = skore

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Hrac):
            return False
        return self.jmeno == other.jmeno and self.skore == other.skore

    def __lt__(self, other: "Hrac") -> bool:
        return self.skore < other.skore   # mensi skore = "mensi" hrac

a = Hrac("Ana", 30)
b = Hrac("Bob", 10)
c = Hrac("Ana", 30)

print(a == c)   # True  — stejne jmeno a skore
print(a == b)   # False
print(b < a)    # True  — Bob ma mensi skore
print(sorted([a, b], reverse=True))  # [Ana(30), Bob(10)] — funguje i bez lambda!
```

**Proč `__eq__`:** dva různé objekty se stejným obsahem = „stejní hráči“.  
**Proč `__lt__`:** můžeš řadit `sorted(seznam_hracu)` bez `key=lambda`.

---

#### C) Aritmetika (+, -, *, …)

| Napíšeš | Python zavolá | Typicky |
|---------|---------------|---------|
| `a + b` | `__add__` | secti obsah |
| `a - b` | `__sub__` | odecti |
| `a * n` | `__mul__` | nasob |
| `a += b` | `__iadd__` | uprav set (in-place) |

```python
class Zlato:
    def __init__(self, amount: int):
        self.amount = max(0, amount)

    def __add__(self, other: "Zlato") -> "Zlato":
        return Zlato(self.amount + other.amount)

    def __sub__(self, other: "Zlato") -> "Zlato":
        return Zlato(self.amount - other.amount)

    def __iadd__(self, other: "Zlato") -> "Zlato":
        self.amount += other.amount
        return self   # dulezite: vrati self pro a += b

    def __str__(self) -> str:
        return f"{self.amount} zlata"

penezenka = Zlato(10)
loot = Zlato(25)
penezenka += loot          # __iadd__
print(penezenka)           # 35 zlata
print(Zlato(50) - Zlato(15))  # 35 zlata
```

**Proč:** místo `penezenka.pridej_zlato(loot)` píšeš přirozeně `penezenka += loot`.

---

#### D) Kontejner (len, in, index)

| Napíšeš | Python zavolá |
|---------|---------------|
| `len(obj)` | `__len__` |
| `"x" in obj` | `__contains__` |
| `obj[i]` | `__getitem__` |
| `obj[i] = x` | `__setitem__` |

```python
class Inventar:
    def __init__(self):
        self._polozky: list[str] = []

    def pridej(self, vec: str) -> None:
        self._polozky.append(vec)

    def __len__(self) -> int:
        return len(self._polozky)

    def __contains__(self, item: str) -> bool:
        return item in self._polozky

    def __getitem__(self, index: int) -> str:
        return self._polozky[index]

    def __setitem__(self, index: int, value: str) -> None:
        self._polozky[index] = value

inv = Inventar()
inv.pridej("meč")
inv.pridej("stít")

print(len(inv))        # 2
print("meč" in inv)    # True
print(inv[0])          # meč
inv[0] = "sekera"
print(inv[0])          # sekera
```

**Proč:** inventář se chová cas jako list — `len`, `in`, `[index]`.

---

#### E) Volání objektu jako funkce

| Napíšeš | Python zavolá |
|---------|---------------|
| `obj()` | `__call__` |

```python
class Prikaz:
    def __init__(self, akce: str):
        self.akce = akce

    def __call__(self, hrac) -> str:
        return f"{hrac.jmeno} provadi: {self.akce}"

class Postava:
    def __init__(self, jmeno: str):
        self.jmeno = jmeno

utoc = Prikaz("utok")
hrac = Postava("Robin")
print(utoc(hrac))   # Robin provadi: utok
```

**Proč:** objekt, který se chová jako funkce — blízko **delegátu** / Strategy.

---

#### F) Context manager (with)

| Napíšeš | Python zavolá |
|---------|---------------|
| `with obj:` | `__enter__`, `__exit__` |

```python
class OtevreneSaveni:
    def __enter__(self):
        print("Oteviram save...")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("Ukladam a zaviram.")
        return False   # False = chyba se normalne sirit dal

with OtevreneSaveni():
    print("Hra bezi...")
# Oteviram save...
# Hra bezi...
# Ukladam a zaviram.
```

**Proč:** garantuje „otevřu → použiju → vždy zavřu/uložím“ — soubory, DB, save.

---

#### G) Konstrukce objektu

| Kdy | Metoda |
|-----|--------|
| vytvoření instance | `__init__` |
| alokace objektu (vzácně) | `__new__` |

`__init__` znáš — nastaví atributy.  
`__new__` se hodí u **Singletonu** (vytvoří/vrátí instanci dřív než `__init__`).

---

### Shrnutí magických metod (na maturitu stačí znát tyhle)

| Metoda | Operace | Příklad ve hře |
|--------|---------|----------------|
| `__str__` | `print(obj)` | `"Robin (100 HP)"` |
| `__repr__` | `repr(obj)` | debug |
| `__eq__` | `a == b` | stejní hráči? |
| `__lt__` | `a < b` | řazení podle skóre |
| `__add__` | `a + b` | sečti zlato |
| `__iadd__` | `a += b` | přidej loot do peněženky |
| `__len__` | `len(obj)` | kolik věcí v inventáři |
| `__contains__` | `x in obj` | má meč? |
| `__getitem__` | `obj[i]` | i-tá věc v inventáři |
| `__call__` | `obj()` | příkaz jako callable |
| `__enter__` / `__exit__` | `with obj` | bezpečné ukládání |

Spustitelný příklad: `05/05.py`

```python
class Inventar:
    def __len__(self) -> int:
        return len(self._polozky)

    def __contains__(self, item: str) -> bool:
        return item in self._polozky
```

---

## 3. Statická a class metoda

### Co to je
- **`@staticmethod`** — funkce v třídě, **nepotřebuje** `self` ani instanci.
- **`@classmethod`** — dostane **`cls`** (třídu), ne instanci — alternativní konstruktor.

### Proč ne dát funkci mimo třídu
Logicky patří k třídě — `Validace.je_sude(4)` je jasné, že jde o validaci čísel.  
Organizace kódu — vše k tématu na jednom místě.

### Kdy co

| Typ | Kdy | Příklad |
|-----|-----|---------|
| instance metoda | potřebuje `self.jmeno` | `hrac.utrpij(10)` |
| `@staticmethod` | nepotřebuje instanci | `Validace.je_sude(n)` |
| `@classmethod` | vytvoří instanci jinak | `Postava.z_dict(data)` |

```python
class Validace:
    @staticmethod
    def je_sude(n: int) -> bool:
        return n % 2 == 0

Validace.je_sude(4)   # True — voláš na třídě, ne na instanci
```

---

## 4. Delegát (ukazatel na metodu)

### Co to je
Předáš **funkci nebo metodu jako hodnotu** — někdo jiný ji zavolá později.  
V C# = `Action`, `Func`. V Pythonu = callable.

### Proč to potřebuješ
```python
# místo 20 if/elif pro příkazy hry:
PRIKAZY = {
    "jdi": cmd_jdi,
    "vezmi": cmd_vezmi,
    "konec": cmd_konec,
}
PRIKAZY[akce](hrac, args)   # deleguješ na správnou funkci
```
- **Rozšiřitelnost** — přidáš příkaz = přidáš řádek do dict.
- **Strategy pattern** — vyměníš algoritmus bez změny volajícího kódu.

### Python
```python
def vykonej(fn, x):
    return fn(x)

vykonej(lambda x: x * 2, 5)   # 10

u = Uloha()
fn = u.spust    # bound method — self už je navázaný
fn("běžím")
```

---

## Co říct u maturity

1. „Lambda = krátká anonymní funkce — hlavně **`key=lambda`** u řazení; složitější věci jako **`def`**.“
2. „Magické metody — **`__str__`** (`print`), **`__repr__`** (debug), **`__eq__`** (`==`), **`__lt__`** (řazení), **`__add__`/`__iadd__`** (`+`/`+=`), **`__len__`**, **`__contains__`**, **`__getitem__`**, **`__call__`**, **`__enter__`/`__exit__`** (`with`).“
3. „**`@staticmethod`** — pomocná funkce u třídy bez instance; **`@classmethod`** — alternativní konstruktor s **`cls`**.“
4. „Delegát = předám **`fn`** jako parametr — slovník příkazů ve hře, Strategy pattern.“

→ [`06-vyjimky-aserce-debugovani.md`](06-vyjimky-aserce-debugovani.md)
