# 04 — Dědičnost, overriding, overloading (~15 min)

Syntax: **`class Potomek(Rodic):`**, **`super()`**. U každého: **co → proč → jak → příklad**.

---

## 1. Dědičnost

### Co to je
Potomek **přebírá** atributy a metody rodiče a **rozšiřuje** je.  
Vztah **„je-a“**: `Bojovnik` **je** `Postava`.

### Proč to používáš
- **Nepíšeš znovu** `jmeno`, `__init__` logiku pro každý typ postavy.
- **Společné chování** na jednom místě — změna v `Postava` platí i pro `Bojovnik`.
- **Polymorfismus** — funkce bere `Postava`, funguje i s `Bojovnik`.

### Proč NE dědit všude
```python
class Auto(Motor): ...   # auto NENÍ motor — špatný model
```
Hluboká hierarchie = těžká údržba. Když jen skládáš objekty → **kompozice** (soubor 03).

### Python
```python
class Postava:
    def __init__(self, jmeno: str):
        self.jmeno = jmeno

class Bojovnik(Postava):
    def __init__(self, jmeno: str, sila: int):
        super().__init__(jmeno)   # MUSÍš zavolat rodiče
        self.sila = sila
```

**MRO** — pořadí hledání metod:
```python
Bojovnik.__mro__   # Bojovnik → Postava → object
```

---

## 2. Method overriding

### Co to je
Potomek **přepíše** metodu rodiče — **stejný název**, **jiné tělo**.

### Proč to potřebuješ
```python
def vypis(postavy: list[Postava]):
    for p in postavy:
        print(p.popis())   # každý typ vypíše JINAK — ale volání je stejné
```
Volající kód **neví** jestli je to `Bojovnik` nebo `Mag` — nemusí `if isinstance`.

### Proč je to dobré (polymorfismus)
- **Rozšiřitelnost** — přidáš `Lupic(Postava)` bez úpravy `vypis()`.
- **Open/Closed** — otevřené pro rozšíření, zavřené pro úpravy volajícího kódu.

### Python
```python
class Bojovnik(Postava):
    def popis(self) -> str:
        return f"Bojovník {self.jmeno}, síla {self.sila}"

# rozšíření rodiče místo úplného přepsání:
def popis(self) -> str:
    return super().popis() + f", síla {self.sila}"
```

---

## 3. Function overloading

### Co to je (Java/C#)
Dvě metody **stejné jméno**, **různé parametry** — kompilátor vybere správnou.

### Proč v Pythonu jinak
Python **nemá** overloading — druhá `def f(...)` **přepíše** první.

### Proč to není velký problém
Python má **volitelné parametry** a `*args` — jedna funkce zvládne víc tvarů volání.

### Řešení v Pythonu

**Defaultní parametry:**
```python
def area(a: int, b: int | None = None) -> int:
    if b is None:
        return a * a      # jeden argument = čtverec
    return a * b          # dva = obdélník
```

**`@overload`** — jen pro **mypy/IDE**, za běhu existuje jen jedna implementace:
```python
from typing import overload

@overload
def convert(x: int) -> str: ...
@overload
def convert(x: str) -> int: ...

def convert(x: int | str) -> int | str:
    ...
```

---

## 4. Abstraktní třída (interface)

### Co to je
Třída, která **definuje co musí potomek implementovat**, ale sama to neumí celé.

### Proč to potřebuješ
Všechny předměty ve hře musí mít `pouzij()` — ale `Klic` a `Jidlo` dělají něco jiného.  
Abstraktní `Predmet` **vynutí** metodu u každého potomka.

### Python — modul `abc`
```python
from abc import ABC, abstractmethod

class Predmet(ABC):
    @abstractmethod
    def pouzij(self, hrac: Postava) -> str:
        pass

class Klic(Predmet):
    def pouzij(self, hrac: Postava) -> str:
        return "Odemčeno."

# Predmet()   # TypeError — ABC nejde instancovat
```

---

## Co říct u maturity

1. „Dědičnost jen pro **je-a** — **`Bojovnik(Postava)`**, v **`__init__`** volám **`super().__init__()`**.“
2. „Overriding: stejná metoda **`popis()`**, jiný výstup — volající nemusí znát konkrétní typ.“
3. „Overloading v Pythonu není — řeším **`b=None`** nebo **`*args`**; **`@overload`** jen pro typy.“
4. „Interface = **`ABC`** + **`@abstractmethod`** — potomek musí implementovat.“

→ [`05-lambda-magicke-staticke-delegaty.md`](./05-lambda-magicke-staticke-delegaty.md)
