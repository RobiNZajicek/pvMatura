"""
Dedicnost + method overriding

__init__ + super()  = potomek ROZSIRI rodice (prida magic_power, sila)
method overriding   = potomek PREPISe metodu (stejny nazev, jine telo)
                      typicky popis(), utok(), __str__()
"""


class Person:
    def __init__(self, name: str, age: int):
        self._name = name
        self._age = age

    def popis(self) -> str:
        """Metoda v rodici - potomci ji PREPISOU (override)."""
        return f"{self._name}, {self._age} let"

    def __str__(self) -> str:
        return self.popis()


class Mage(Person):
    def __init__(self, name: str, age: int, magic_power: str):
        super().__init__(name, age)      # NE prepis - volame rodice, pak pridame
        self.magic_power = magic_power

    def popis(self) -> str:
        # OVERRIDE - stejna metoda popis(), jine telo
        return f"Mag {self._name}, kouzlo: {self.magic_power}"


class Bojovnik(Person):
    def __init__(self, name: str, age: int, sila: int):
        super().__init__(name, age)
        self.sila = sila

    def popis(self) -> str:
        # OVERRIDE
        return f"Bojovnik {self._name}, sila: {self.sila}"


# --- polymorfismus: vypis nevi, kdo je kdo ---

def vypis(postavy: list[Person]) -> None:
    for postava in postavy:
        print(postava.popis())   # stejne volani, jiny vystup podle typu


if __name__ == "__main__":
    print("MRO (poradi hledani metod):")
    print(Mage.__mro__)
    print()

    postavy = [
        Person("Alice", 30),
        Mage("Gandalf", 2019, "Fireball"),
        Bojovnik("Conan", 100, 12),
    ]

    print("=== vypis() - polymorfismus pres overriding ===")
    vypis(postavy)
#function overloading v 1 tride treba vice konstruktoru bere se posledni 


#abstraktni trida - nelze vytvorit instanci, ale muze mit potomky, kteri ji implementuji

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass
class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return 3.14 * self.radius ** 2
#shape = Shape(3)  # TypeError: Can't instantiate abstract class Shape with abstract methods area
circle = Circle(5)
print(circle.area())  # Output: 78.5