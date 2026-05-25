"""
SKUPINA 3 — bug v kodu
LOGIKA: podminka NESMI byt spatna -> ASSERT

KDY assert:
  - po slozitem vypoctu: "connection musi existovat"
  - testy, debug
  - invariant: HP >= 0 po spravne metode

KDY NE assert:
  - vstup od uzivatele (!) — vypne se: python -O
  - misto try/except
  - misto raise u validace
"""


def vydel_interne(a: int, b: int) -> float:
    assert b != 0, "BUG: sem se nesmi dostat b=0"
    return a / b


def main() -> None:
    print("=" * 50)
    print("SKUPINA 3a: assert")
    print("LOGIKA: NESMI nastat = chyba V KODU")
    print("=" * 50)

    print("\nOK:")
    print(" ", vydel_interne(10, 2))

    print("\nBUG (AssertionError):")
    try:
        vydel_interne(10, 0)
    except AssertionError as e:
        print(" ", e)


if __name__ == "__main__":
    main()
