"""
DUNGEONEER (textova hra) - Singleton, cast 1: BEZ vzoru

Spust: python navrhoveVzory/creational/singleton/part1_bez.py
Pak:   python navrhoveVzory/creational/singleton/part2_s.py
"""


class GameState:
    def __init__(self):
        self.hp = 100
        self.gold = 0


def menu():
    save = GameState()
    save.gold += 50
    print(f"  [MENU] mas {save.gold} zlata. HP: {save.hp}")


def boj():
    save = GameState()
    save.hp -= 30
    print(f"  [BOJ] HP: {save.hp}, zlato: {save.gold}")


def main():
    print("=== Dungeoneer | Singleton part1: BEZ vzoru ===\n")
    menu()
    boj()
    print()
    print("Problem: zlato z menu v boji neni. HP v menu stale 100.")
    print("=> Potrebujes jeden sdileny save -> part2_s.py")


if __name__ == "__main__":
    main()
