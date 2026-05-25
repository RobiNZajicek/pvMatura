# 12 — Databáze: připojení, CRUD, mapování entit (~15 min)

Modul: **`sqlite3`**. U každého: **co → proč → jak → příklad**.

---

## 1. Proč databáze místo souboru

| Soubor JSON | SQLite DB |
|-------------|-----------|
| celý soubor do paměti | dotaz jen na řádky co potřebuješ |
| těžké hledat „všechny hráči se skóre > 10“ | `SELECT ... WHERE skore > 10` |
| souběh více programů = přepis | transakce, zámky |

**Entity** = věc v reálném světě (hráč, místnost) → **tabulka** v DB, **řádek** = jeden záznam.

---

## 2. Připojení

### Co / proč
**Spojení** s DB serverem/souborem — kanál pro SQL příkazy.  
**Proč zavírat:** omezený počet spojení, únik zdrojů.

```python
import sqlite3

conn = sqlite3.connect("hra.db")
try:
    cur = conn.cursor()
    cur.execute("SELECT 1")
finally:
    conn.close()
```

---

## 3. CRUD

| Operace | SQL | Proč |
|---------|-----|------|
| **C**reate | `INSERT` | nový hráč |
| **R**ead | `SELECT` | načíst stav |
| **U**pdate | `UPDATE` | změnit skóre |
| **D**elete | `DELETE` | smazat záznam |

```python
cur.execute(
    "INSERT INTO hraci (jmeno, skore) VALUES (?, ?)",
    ("Robin", 10),
)
conn.commit()
```

**Proč `?`:** SQL injection — data oddělená od příkazu (soubor 07).

---

## 4. Mapování entit

### Co to je
Třída v Pythonu ↔ řádek v tabulce.  
`Hrac(jmeno="Robin", skore=10)` ↔ `| id | Robin | 10 |`

### Proč mapování
- Herní logika **nemluví SQL** — volá `repo.uloz(hrac)`.
- Změníš DB schéma — upravíš jen mapování, ne celou hru.

```python
@dataclass
class Hrac:
    id: int | None
    jmeno: str
    skore: int

    @classmethod
    def from_row(cls, row: tuple) -> "Hrac":
        return cls(id=row[0], jmeno=row[1], skore=row[2])

    def to_insert_params(self) -> tuple:
        return (self.jmeno, self.skore)
```

### Repository pattern — proč
**Jediné místo** kde je SQL. Testy mockují repository, ne DB.

```python
class HracRepository:
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def uloz(self, hrac: Hrac) -> int:
        cur = self._conn.cursor()
        cur.execute(
            "INSERT INTO hraci (jmeno, skore) VALUES (?, ?)",
            hrac.to_insert_params(),
        )
        self._conn.commit()
        return cur.lastrowid
```

---

## 5. Transakce — proč

**Integrita:** převod skóre mezi dvěma hráči — oba UPDATE nebo žádný (`rollback`).

---

## Co říct u maturity

1. „DB místo JSON když potřebuju dotazovat a transakce — **`sqlite3.connect('hra.db')`**.“
2. „CRUD: **`INSERT`**, **`SELECT ... WHERE ?`**, **`UPDATE`**, **`DELETE`** — vždy **`?`**.“
3. „Entita **`@dataclass Hrac`** — **`from_row()`** načte, **`to_insert_params()`** uloží.“
4. „**Repository** drží SQL mimo herní logiku.“

→ [`13-sit-socket-berkeley.md`](./13-sit-socket-berkeley.md)
