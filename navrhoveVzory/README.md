# Návrhové vzory – Dungeoneer (textová hra)

Každý vzor = **vlastní složka** + **part1** (bez) + **part2** (s).

```
navrhoveVzory/
├── creational/
│   ├── singleton/
│   │   ├── part1_bez.py
│   │   └── part2_s.py
│   └── factory/
│       ├── part1_bez.py
│       └── part2_s.py
└── textova_hra/
    └── hra.py          # oba vzory v jedne mini hre
```

## Spuštění

```bash
python navrhoveVzory/creational/singleton/part1_bez.py
python navrhoveVzory/creational/singleton/part2_s.py
python navrhoveVzory/creational/factory/part1_bez.py
python navrhoveVzory/creational/factory/part2_s.py
python navrhoveVzory/textova_hra/hra.py
```
