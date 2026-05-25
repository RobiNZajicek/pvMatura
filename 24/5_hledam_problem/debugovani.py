"""
SKUPINA 5 — debugovani
LOGIKA: nefunguje to -> hledam PROC (ne resim chybu pro uzivatele)

Rozdil oproti skupine 1:
  try/except = osetreni pro BEH programu
  debug      = nastroj pro PROGRAMATORA pri vyvoji
"""

import logging
import traceback


def main() -> None:
    print("=" * 50)
    print("SKUPINA 5: debugovani")
    print("=" * 50)

    logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")

    x, y = 10, 0

    print("\n1) print — rychle:")
    print("   x =", x, "y =", y)

    print("\n2) logging — profi:")
    logging.debug("x=%s y=%s", x, y)

    print("\n3) traceback — kde spadlo:")
    try:
        x / y
    except ZeroDivisionError:
        traceback.print_exc()

    print("\n4) breakpoint() — odkomentuj pro pauzu:")
    # breakpoint()


if __name__ == "__main__":
    main()
