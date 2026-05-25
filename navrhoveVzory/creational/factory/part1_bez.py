"""
DUNGEONEER (textova hra) - Factory, cast 1: BEZ vzoru

Spust: python navrhoveVzory/creational/factory/part1_bez.py
Pak:   python navrhoveVzory/creational/factory/part2_s.py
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


def room_les(enemy_name: str):
    print("  [LES]")
    if enemy_name == "goblin":
        e = Goblin()
    elif enemy_name == "wolf":
        e = Wolf()
    else:
        e = Dragon()
    print(f"    {e.fight()}")


def room_jeskyne(enemy_name: str):
    print("  [JESKYNE]")
    if enemy_name == "goblin":
        e = Goblin()
    elif enemy_name == "wolf":
        e = Wolf()
    else:
        e = Dragon()
    print(f"    {e.fight()}")


def main():
    print("=== Dungeoneer | Factory part1: BEZ vzoru ===\n")
    room_les("wolf")
    room_jeskyne("goblin")
    print()
    print("=> Kazda mistnost ma vlastni if/elif -> part2_s.py")


if __name__ == "__main__":
    main()
