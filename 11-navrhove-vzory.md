# 11 — Návrhové vzory (~15 min)

Vzor = **pojmenované řešení** opakujícího se problému v OOP. U každého: **co → proč → Python → příklad**.

---

## Proč vzory vůbec

Bez vzoru:
```python
if typ == "klic":
    ...
elif typ == "jidlo":
    ...
# 50 elif — nepřehledné, těžké rozšířit
```
Vzor ti dá **šablonu** — komise slyší Factory/Strategy a ví co myslíš.

**Pravidlo:** nepoužívej vzor všude — až když problém **opravdu** opakuje známý tvar.

---

## Creational — kdo vytváří objekty

### Factory Method

**Co:** funkce/třída rozhodne **jaký konkrétní typ** vytvořit.  
**Proč:** volající nechce `if typ == "klic": return Klic()` na 20 místech — logika vytváření na **jednom místě**.  
**Proč je to dobré:** přidáš `Lektvar` = jeden řádek ve factory, zbytek kódu beze změny.

```python
def vytvor_predmet(typ: str):
    if typ == "klic":
        return Klic()
    if typ == "jidlo":
        return Jidlo()
    raise ValueError(typ)
```

### Singleton

**Co:** maximálně **jedna instance** třídy (typicky DB spojení).  
**Proč:** dva connection objekty = plýtvání, konflikty.  
**Pozor:** v moderním kódu často antipattern — raději předat `conn` parametrem.

### Builder

**Co:** skládáš složitý objekt **po krocích**.  
**Proč:** konstruktor s 15 parametry je nečitelný — `HraBuilder().s_hracem().pridej_mistnost().build()`.

---

## Structural — skládání tříd

### Facade

**Co:** jedna třída s **jednoduchým API** nad složitým systémem.  
**Proč:** hráč nevolá 5 objektů — volá `hra.zpracuj_prikaz("jdi sever")`.  
**Python:** třída `Hra` skrývá `Postava`, `Mistnost`, parser.

### Adapter

**Co:** obalí **staré/nekompatibilní API** tak, aby sedělo na nové rozhraní.  
**Proč:** máš `save_dict()` ale chceš `uloz_postavu(Postava)` — adapter převede.

---

## Behavioral — chování a komunikace

### Strategy

**Co:** algoritmus **vyměníš za běhu** bez změny volajícího kódu.  
**Proč:** boj mečem vs lukem — stejné `boj(hrac, nepritel, typ)`, jiná funkce z dict.

```python
STRATEGIE = {"melee": utoc_mele, "luk": utoc_lukem}
STRATEGIE[typ](hrac, nepritel)
```

### Command

**Co:** akce jako **objekt** (nebo callable ve slovníku).  
**Proč:** místo 20 `elif prikaz ==` — dict `PRIKAZY["jdi"]`. Přidání příkazu = jeden řádek.

### Observer

**Co:** při změně stavu **notifikuješ** posluchače.  
**Proč:** hráč sebral meč → log, UI, achievement — bez hardcodování všeho v `vezmi()`.

---

## Přehled pro maturity

| Vzor | Problém který řeší | Python |
|------|-------------------|--------|
| Factory | kdo vytvoří správný typ | `vytvor_predmet(typ)` |
| Facade | zjednodušit složitý systém | třída `Hra` |
| Strategy | vyměnit algoritmus | `dict[str, callable]` |
| Command | akce jako mapování | `PRIKAZY = {...}` |

---

## Co říct u maturity

1. „Vzor = ověřené řešení — **Factory** centralizuje vytváření objektů.“
2. „**Facade** — hráč volí jen **`zpracuj_prikaz()`**, detaily uvnitř.“
3. „**Strategy/Command** — slovník funkcí místo dlouhého if/elif.“

→ [`12-databaze-mapovani-entit.md`](./12-databaze-mapovani-entit.md)
