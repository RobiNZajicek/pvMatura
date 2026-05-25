"""
DUNGEONEER (textova hra) - Factory, cast 2: SE vzorem
"""

from abc import ABC, abstractmethod


class Enemy(ABC):
    @abstractmethod
    def fight(self) -> str:
        pass


class Goblin(Enemy):
    def fight(self) -> str:
        return "Goblin! (-5 HP)"


class Wolf(Enemy):
    def fight(self) -> str:
        return "Vlk! (-15 HP)"


class Dragon(Enemy):
    def fight(self) -> str:
        return "Drak! (-40 HP)"


class EnemyFactory:
    @staticmethod
    def create(name: str) -> Enemy | None:
        types = {"goblin": Goblin, "wolf": Wolf, "dragon": Dragon}
        cls = types.get(name.lower())
        return cls() if cls else None


def enter_room(room: str, enemy_name: str):
    print(f"  [{room}]")
    enemy = EnemyFactory.create(enemy_name)
    if enemy:
        print(f"    {enemy.fight()}")
    else:
        print(f"    Neznamy: {enemy_name}")


def main():
    print("=== Dungeoneer | Factory part2: SE vzorem ===\n")
    enter_room("LES", "wolf")
    enter_room("JESKYNE", "goblin")
    enter_room("HRAD", "dragon")
    print()
    print("=> Vytvareni jen v EnemyFactory.create()")


if __name__ == "__main__":
    main()
