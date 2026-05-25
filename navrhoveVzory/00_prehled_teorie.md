# Návrhové vzory – přehled

Všechny ukázky jsou **Dungeoneer** (textová hra): parts ve složkách `creational/singleton/`, `creational/factory/`, celek v `textova_hra/hra.py`.

## Tři typy

| Typ | Řeší | V naší hře |
|-----|------|------------|
| Creational | Vytváření objektů | Singleton = jeden save, Factory = nepřátelé |
| Structural | Skládání tříd | (později) |
| Behavioral | Spolupráce objektů | (později) |

## Singleton (jeden save)

- **Bez:** `GameState()` v menu i v boji = dva různé hráče
- **S:** `GameState.get_instance()` = menu i boj vidí stejné HP a zlato

## Factory (továrna na nepřátele)

- **Bez:** každá místnost má `if goblin ... elif wolf`
- **S:** `EnemyFactory.create("goblin")` – vytváření na jednom místě

```bash
python navrhoveVzory/creational/singleton/part1_bez.py
python navrhoveVzory/creational/singleton/part2_s.py
python navrhoveVzory/textova_hra/hra.py
```
