"""
SKUPINA 1 — pokracovani
LOGIKA: otevrel jsem zdroj (soubor) -> MUSIM ho zavrit i pri chybe

KDY POUZIT finally/with:
  - soubor, databaze, sitove spojeni
  - cokoliv co musis "uklidit"

Souvisi s try/except: chyba muze nastat UPROSTRED prace se zdrojem.
"""

# finally = vzdy probehne
# with    = Python zavre sam (u souboru lepsi)


def demo_finally() -> None:
    print("--- finally ---")
    file = None
    try:
        file = open("neexistuje.txt")
        print(file.read())
    except FileNotFoundError:
        print("  soubor neexistuje (ocekavana chyba ze sveta venku)")
    finally:
        if file:
            file.close()
            print("  soubor zavren")
        else:
            print("  finally: uklid probehl i bez souboru")


def demo_with() -> None:
    print("\n--- with (lepsi u souboru) ---")
    try:
        with open("neexistuje.txt") as f:
            print(f.read())
    except FileNotFoundError:
        print("  soubor chybi — with stejne uklidi kdyz existuje")


def main() -> None:
    print("=" * 50)
    print("SKUPINA 1b: finally / with")
    print("LOGIKA: zdroj + chyba muze nastat -> vzdy uklidim")
    print("=" * 50)
    demo_finally()
    demo_with()


if __name__ == "__main__":
    main()
