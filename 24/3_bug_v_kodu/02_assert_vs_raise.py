"""
SKUPINA 3 — rozhodovaci strom
==============================

Stejna situace, tri moznosti — PODLE LOGIKY:

  MUZE nastat od uzivatele?     -> raise + try/except (skupina 1+2)
  NESMI nastat (bug)?           -> assert (skupina 3)
"""


def validace_veku_uzivatel(age: int) -> int:
    """SKUPINA 2: uzivatel muze zadat blbe."""
    if age < 0:
        raise ValueError("vek nesmi byt zaporny")
    return age


def vydel_po_validaci(a: int, b: int) -> float:
    """SKUPINA 3: b uz bylo zkontrolovano vyse — kdyz je 0, je to BUG."""
    assert b != 0, "BUG: b=0 i po validaci"
    return a / b


def zpracuj_vstup_uzivatele(text: str) -> None:
    """SKUPINA 1: int() muze spadnout — neovladam format."""
    try:
        b = int(text)
        validace_veku_uzivatel(b)  # skupina 2
        print("  vysledek:", vydel_po_validaci(100, b))
    except ValueError as e:
        print("  chyba pro hrace:", e)


def main() -> None:
    print("=" * 50)
    print("SKUPINA 3b: assert vs raise vs try")
    print("=" * 50)

    print("\n| Situace              | Nastroj      |")
    print("| uzivatel zada 'abc'  | try/except   |")
    print("| uzivatel zada -5     | raise        |")
    print("| b=0 po validaci      | assert (BUG) |")

    print("\n--- 'abc' ---")
    zpracuj_vstup_uzivatele("abc")

    print("\n--- '-5' ---")
    zpracuj_vstup_uzivatele("-5")

    print("\n--- '0' (validace projde, ale deleni = bug v designu) ---")
    zpracuj_vstup_uzivatele("0")

    print("\n--- '5' ---")
    zpracuj_vstup_uzivatele("5")


if __name__ == "__main__":
    main()
