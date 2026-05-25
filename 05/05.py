"""
05 - magicke metody (spustitelny prehled)

python 05/05.py
"""

from __future__ import annotations


# --- A) __str__, __repr__ ---


class Postava:
    def __init__(self, jmeno: str, hp: int):
        self.jmeno = jmeno
        self.hp = hp

    def __str__(self) -> str:
        return f"{self.jmeno} ({self.hp} HP)"

    def __repr__(self) -> str:
        return f"Postava({self.jmeno!r}, {self.hp})"


# --- B) __eq__, __lt__ ---


class Hrac:
    def __init__(self, jmeno: str, skore: int):
        self.jmeno = jmeno
        self.skore = skore

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Hrac):
            return False
        return self.jmeno == other.jmeno and self.skore == other.skore

    def __lt__(self, other: Hrac) -> bool:
        return self.skore < other.skore

    def __str__(self) -> str:
        return f"{self.jmeno}={self.skore}"


# --- C) __add__, __sub__, __iadd__ ---


class Zlato:
    def __init__(self, amount: int):
        self.amount = max(0, amount)

    def __add__(self, other: Zlato) -> Zlato:
        return Zlato(self.amount + other.amount)

    def __sub__(self, other: Zlato) -> Zlato:
        return Zlato(self.amount - other.amount)

    def __iadd__(self, other: Zlato) -> Zlato:
        self.amount += other.amount
        return self

    def __str__(self) -> str:
        return f"{self.amount} zlata"


# --- D) __len__, __contains__, __getitem__, __setitem__ ---


class Inventar:
    def __init__(self):
        self._polozky: list[str] = []

    def pridej(self, vec: str) -> None:
        self._polozky.append(vec)

    def __len__(self) -> int:
        return len(self._polozky)

    def __contains__(self, item: str) -> bool:
        return item in self._polozky

    def __getitem__(self, index: int) -> str:
        return self._polozky[index]

    def __setitem__(self, index: int, value: str) -> None:
        self._polozky[index] = value


# --- E) __call__ ---


class Prikaz:
    def __init__(self, akce: str):
        self.akce = akce

    def __call__(self, hrac: Postava) -> str:
        return f"{hrac.jmeno} provadi: {self.akce}"


# --- F) __enter__, __exit__ ---


class OtevreneSaveni:
    def __enter__(self):
        print("  [SAVE] oteviram")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("  [SAVE] ukladam a zaviram")
        return False


def main() -> None:
    print("=== __str__ / __repr__ ===")
    p = Postava("Robin", 100)
    print(p)
    print(repr(p))

    print("\n=== __eq__ / __lt__ ===")
    a, b, c = Hrac("Ana", 30), Hrac("Bob", 10), Hrac("Ana", 30)
    print(a == c, a == b, b < a)
    print(sorted([a, b], reverse=True))

    print("\n=== __add__ / __iadd__ ===")
    penezenka = Zlato(10)
    penezenka += Zlato(25)
    print(penezenka)
    print(Zlato(50) - Zlato(15))

    print("\n=== __len__ / __contains__ / __getitem__ ===")
    inv = Inventar()
    inv.pridej("mec")
    inv.pridej("stit")
    print(len(inv), "mec" in inv, inv[0])
    inv[0] = "sekera"
    print(inv[0])

    print("\n=== __call__ ===")
    print(Prikaz("utok")(p))

    print("\n=== __enter__ / __exit__ ===")
    with OtevreneSaveni():
        print("  hra bezi...")


if __name__ == "__main__":
    main()
