"""
SKUPINA 2 — ja rikam "tady je chyba"
LOGIKA: vim ze vstup/pravidlo muze byt spatne -> RAISE

KDY POUZIT raise:
  - if age < 0: raise ValueError
  - neplatny stav objektu
  - custom Exception (NeplatnyPrikazError)

KDY NE raise:
  - chytam cizi chybu -> try/except (skupina 1)
  - interni bug -> assert (skupina 3)
"""


def set_age(age: int) -> int:
    if age < 0:
        raise ValueError("vek nesmi byt zaporny")
    if age > 150:
        raise ValueError("vek je nerealisticky")
    return age


def main() -> None:
    print("=" * 50)
    print("SKUPINA 2a: raise")
    print("LOGIKA: ja aktivne vyvolam chybu (validace)")
    print("=" * 50)

    # raise sam o sobe program NEOSETRE — spadne nahoru
    # proto volajici pouzije try/except (dalsi soubor)
    for vek in [25, -5]:
        try:
            print(f"  set_age({vek}) ->", set_age(vek))
        except ValueError as e:
            print(f"  set_age({vek}) -> CHYTA VOLAJICI: {e}")


if __name__ == "__main__":
    main()
