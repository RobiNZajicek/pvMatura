"""
SKUPINA 4 — v praxi (vsechny 3 logiky v hre)

  try/except  = hrac zada text (skupina 1)
  raise       = utrpij() validuje dmg (skupina 2)
  assert      = HP nesmi byt < 0 po spravne logice (skupina 3)
"""

# ... same as 05_vse_dohromady


class Postava:
    def __init__(self, hp: int = 100):
        self._hp = hp

    def utrpij(self, dmg: int) -> None:
        if dmg < 0:
            raise ValueError("dmg nemuze byt zaporne")
        self._hp -= dmg
        assert self._hp >= 0, "BUG: HP pod nulou — pridej max(0, ...)"

    @property
    def hp(self) -> int:
        return self._hp


def zpracuj_utok(postava: Postava, dmg: str) -> None:
    try:
        postava.utrpij(int(dmg))
        print(f"  HP = {postava.hp}")
    except ValueError as e:
        print(f"  hrac: {e}")


def main() -> None:
    print("=" * 50)
    print("SKUPINA 4: v praxi")
    print("=" * 50)
    h = Postava(30)
    print("\nutok OK:"); zpracuj_utok(h, "10")
    print("\nutok abc:"); zpracuj_utok(h, "abc")
    print("\nutok 999 (assert):"); 
    try:
        zpracuj_utok(h, "999")
    except AssertionError as e:
        print("  programator:", e)


if __name__ == "__main__":
    main()
