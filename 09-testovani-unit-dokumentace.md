# 09 — Testování, unit testy, dokumentace (~15 min)

Nástroje: **`pytest`**, **`unittest`**, docstring. U každého: **co → proč → jak → příklad**.

---

## 1. Unit test

### Co to je
Test **nejmenší jednotky** — jedna funkce nebo metoda — **izolovaně**.

### Proč testovat
- **Regression** — opravíš bug, test zajistí že se nevrátí.
- **Odvaha refaktorovat** — změníš kód, `pytest` řekne co se rozbilo.
- **Dokumentace chování** — test ukazuje co funkce má dělat.

### Proč unit (ne hned celá hra)
Unit test běží **milisekundy**. E2E test celé hry = pomalý, když spadne, nevíš kde.

```python
# math_utils.py
def soucet(a: int, b: int) -> int:
    return a + b

# test_math_utils.py
def test_soucet():
    assert soucet(2, 3) == 5

def test_soucet_zaporne():
    assert soucet(-1, 1) == 0
```

Spuštění: `pytest` nebo `python -m pytest -v`

### Struktura AAA
**Arrange** — připrav data. **Act** — zavolej funkci. **Assert** — ověř výsledek.

---

## 2. Mock

### Co to je
Náhrada závislosti (DB, síť) **falešnou** implementací.

### Proč
Test `uloz_hrace()` nemá volat reálnou DB — pomalé, nestabilní, potřebuje soubor `hra.db`.

```python
from unittest.mock import MagicMock
conn = MagicMock()
# ověříš že se zavolalo execute, bez reálné DB
```

---

## 3. Dokumentace

### Co to je
Text vysvětlující **jak použít** kód.

### Proč
Za rok nevíš co funkce dělá. U maturity komise chce vidět že umíš kód **vysvětlit**.

| Forma | Kdy |
|-------|-----|
| **docstring** | u každé veřejné funkce/třídy |
| **type hints** | signatura = živá dokumentace |
| **README.md** | jak spustit projekt, závislosti |

```python
def validuj_email(email: str) -> bool:
    """Vrátí True, pokud email projde základní regex kontrolou."""
```

---

## Co říct u maturity

1. „Unit test v **`pytest`**: **`test_*.py`**, uvnitř **`assert ocekavani == skutecnost`**.“
2. „Testuji po každé změně — **`pytest -v`** ukáže co padlo.“
3. „Mockuju DB přes **`MagicMock`** — test nezávisí na externím systému.“
4. „Dokumentuju docstringem a README se spuštěním.“

→ [`10-metodiky-zivotni-cyklus.md`](./10-metodiky-zivotni-cyklus.md)
