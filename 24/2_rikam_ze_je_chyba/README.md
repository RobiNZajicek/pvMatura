# Skupina 2: Já říkám „tady je chyba“

**Logika:** Validuju pravidla — špatný vstup, porušená business logika.
**Řešení:** `raise` — aktivně vyvolám výjimku.

| Soubor | Co řeší |
|--------|---------|
| `01_raise.py` | samotný raise v metodě |
| `02_raise_a_try_spolu.py` | raise dole + try/except nahoře (spolupráce se skupinou 1) |

**Flow:** `set_age()` raise → `main()` try/except (skupina 1 chytí)

**Nepatří sem:** assert (skupina 3 — to není validace vstupu)
