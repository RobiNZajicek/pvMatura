# 14 — Vlákna, paralelní, async, concurrent patterns (~15 min)

Moduly: **`threading`**, **`asyncio`**, **`multiprocessing`**. U každého: **co → proč → jak → příklad**.

---

## 1. Proces vs vlákno

### Co to je
- **Proces** — samostatný program, vlastní paměť.
- **Vlákno** — běh uvnitř procesu, **sdílí paměť** s ostatními vlákny.

### Proč vlákna
Zatímco jedno vlákno **čeká** na síť (`recv`) nebo disk, druhé může obsloužit jiného klienta.

| Python modul | Co |
|--------------|-----|
| `threading` | vlákna |
| `multiprocessing` | procesy |
| `asyncio` | async I/O v jednom vlákně |

---

## 2. GIL — proč na to ptají

### Co to je
**Global Interpreter Lock** v CPythonu — jen **jedno vlákno** najednou interpretuje Python bytecode.

### Proč vlákna stejně pomáhají
U **I/O** (socket, sleep, čtení souboru) vlákno **čeká na OS** — GIL se uvolní, jiné vlákno běží.

### Proč NE vlákna na výpočty
```python
# 2 vlákna počítají — NEBUDE 2× rychlejší kvůli GIL
for i in range(10**9):
    ...
```
Na CPU-bound → **`multiprocessing`** (každý proces vlastní GIL).

---

## 3. threading — kdy a proč

**Proč:** jednoduchý echo server pro **více klientů** — každý klient = vlákno.

```python
import threading
import time

def stahni(jmeno: str) -> None:
    time.sleep(2)   # simulace I/O — GIL se uvolní
    print("hotovo", jmeno)

threads = [threading.Thread(target=stahni, args=(f"s{i}",)) for i in range(3)]
for t in threads: t.start()
for t in threads: t.join()
# ~2 s celkem, ne 6 s
```

### Race condition — proč Lock
Sdílená proměnná `pocet += 1` ve dvou vláknech = **ztráta inkrementů**.  
**Proč Lock:** jen jedno vlákno najednou mění `pocet`.

```python
lock = threading.Lock()
with lock:
    pocet += 1
```

---

## 4. asyncio — proč async

### Co to je
**Jeden thread**, **event loop** — při `await` na I/O přepne na jiný úkol.

### Proč ne threading na 1000 HTTP požadavků
1000 vláken = hodně paměti. 1000 async coroutines = lehčí.

```python
import asyncio

async def stahni(jmeno: str) -> None:
    await asyncio.sleep(1)   # neblokuje celý program
    print("hotovo", jmeno)

async def main():
    await asyncio.gather(stahni("A"), stahni("B"))   # ~1 s

asyncio.run(main())
```

| Sync | Async |
|------|-------|
| `time.sleep(1)` blokuje | `await asyncio.sleep(1)` uvolní loop |
| `def` | `async def` |

---

## 5. Kdy co — rozhodovací tabulka

| Úloha | Použij | Proč |
|-------|--------|------|
| Mnoho I/O (HTTP) | `asyncio` | lehké, neblokující |
| Socket, pár klientů | `threading` | jednoduché |
| Těžký výpočet | `multiprocessing` | obchází GIL |
| Producer-consumer | `queue.Queue` + vlákna | bezpečné předávání dat |

---

## Co říct u maturity

1. „Vlákno sdílí paměť — **`threading.Thread(target=f, args=(...))`**, **`start()`**, **`join()`**.“
2. „GIL: vlákna nezrychlí CPU smyčku — pomůžou u **`recv`**, **`sleep`**, souboru.“
3. „Async: **`async def`**, **`await asyncio.gather(...)`** — hodně I/O bez 1000 vláken.“
4. „Race condition: **`threading.Lock()`** nebo design bez sdíleného stavu.“

→ [`00-PLAN-UCENI.md`](./00-PLAN-UCENI.md)
