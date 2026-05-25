"""
SKUPINA 1 — chyba MUZE nastat
LOGIKA: neovladam vstup (uzivatel, soubor) -> CHYTAM chybu try/except

KDY POUZIT:
  - int(input())
  - otevreni souboru
  - cteni ze site

KDY NE:
  - validace kterou delam ja -> raise (skupina 2)
  - kontrola bugu -> assert (skupina 3)
"""

# --- BEZ osetreni: program spadne ---


def ukazka_bez(vstup: str) -> None:
    print("--- BEZ try/except ---")
    print(f"Vstup '{vstup}' -> int() nebo / muze spadnout")
    # x = int(vstup)   # ValueError
    # 10 / x           # ZeroDivisionError


# --- S osetrenim: chytim a reaguji ---


def vypocet_10_deleno(vstup: str) -> None:
    print(f"\n--- S try/except (vstup='{vstup}') ---")

    try:
        a = int(vstup)
    except ValueError:
        print("  CHYBA: zadej cele cislo")
        return

    try:
        vysledek = 10 / a
    except ZeroDivisionError:
        print("  CHYBA: nesmis delit nulou")
        return

    print(f"  OK: 10 / {a} = {vysledek}")


def main() -> None:
    print("=" * 50)
    print("SKUPINA 1a: try/except")
    print("LOGIKA: neco MUZE selhat -> chytim to")
    print("=" * 50)

    ukazka_bez("abc")
    vypocet_10_deleno("abc")
    vypocet_10_deleno("0")
    vypocet_10_deleno("5")


if __name__ == "__main__":
    main()
