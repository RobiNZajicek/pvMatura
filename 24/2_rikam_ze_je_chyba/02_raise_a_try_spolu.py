"""
SKUPINA 2 + SKUPINA 1 SPOLU
============================

Nejcastejsi pattern v praxi:

  VNITR (skupina 2)     raise     = "tady je spatne"
  VNEJSI (skupina 1)    try/except = "chytim a ukazu uzivateli"

Proc dve vrstvy?
  - set_age() nevi JAK zobrazit hlasku (GUI? konzole?)
  - main/menu rozhodne co ukazat hraci
"""

# --- SKUPINA 2: vnitrni logika (raise) ---


class Postava:
    def nastav_hp(self, hp: int) -> None:
        if hp < 0:
            raise ValueError("HP nemuze byt zaporne")
        if hp > 9999:
            raise ValueError("HP je moc vysoke")
        self.hp = hp


# --- SKUPINA 1: vnejsi vrstva (try/except) ---


def menu_nastav_hp(postava: Postava, vstup: str) -> None:
    try:
        hp = int(vstup)           # skupina 1: int muze spadnout
        postava.nastav_hp(hp)     # skupina 2: raise muze spadnout
        print(f"  HP nastaveno na {postava.hp}")
    except ValueError as e:
        print(f"  Hracovi hlaska: {e}")


def main() -> None:
    print("=" * 50)
    print("SKUPINA 2b: raise + try/except spolu")
    print("=" * 50)

    hrac = Postava()
    hrac.hp = 100

    print("\n1) spatne pismeno:")
    menu_nastav_hp(hrac, "abc")

    print("\n2) zaporne HP (raise):")
    menu_nastav_hp(hrac, "-5")

    print("\n3) OK:")
    menu_nastav_hp(hrac, "80")
    print(f"  vysledne HP: {hrac.hp}")


if __name__ == "__main__":
    main()
