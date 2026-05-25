"""
DUNGEONEER - cela mini hra (Singleton + Factory)

Spust az mas part1 + part2 u singleton i factory.
"""

from abc import ABC, abstractmethod


class GameState:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.hp = 100
            cls._instance.gold = 10
        return cls._instance

    @classmethod
    def get(cls):
        return cls()


class Enemy(ABC):
    def __init__(self, dmg: int, name: str):
        self.dmg = dmg
        self.name = name

    @abstractmethod
    def line(self) -> str:
        pass


class Goblin(Enemy):
    def __init__(self):
        super().__init__(5, "Goblin")

    def line(self) -> str:
        return f"{self.name} utoci!"


class Wolf(Enemy):
    def __init__(self):
        super().__init__(15, "Vlk")

    def line(self) -> str:
        return f"{self.name} skoci!"


class EnemyFactory:
    @staticmethod
    def create(name: str) -> Enemy | None:
        if name == "goblin":
            return Goblin()
        if name == "wolf":
            return Wolf()
        return None


ROOMS = [("Chodba", "goblin"), ("Les", "wolf"), ("Chodba 2", "goblin")]


def fight(name: str) -> None:
    p = GameState.get()
    e = EnemyFactory.create(name)
    if not e:
        return
    print(f"  -> {e.line()} (-{e.dmg} HP)")
    p.hp -= e.dmg


def main():
    print("=" * 40)
    print("  DUNGEONEER")
    print("=" * 40)
    p = GameState.get()
    print(f"Start: HP={p.hp}, zlato={p.gold}\n")
    for room, enemy in ROOMS:
        print(f"[{room}]")
        fight(enemy)
        if p.hp <= 0:
            print("\nGAME OVER")
            return
    p.gold += 25
    print(f"\nVyhra! Zlato: {p.gold}, HP: {p.hp}")


if __name__ == "__main__":
    main()
