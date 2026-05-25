"""
DUNGEONEER (textova hra) - Singleton, cast 2: SE vzorem
"""


class GameState:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.hp = 100
            cls._instance.gold = 0
            print("  [SAVE] Jeden save pro celou hru")
        return cls._instance

    @classmethod
    def get_instance(cls):
        return cls()


def menu():
    save = GameState.get_instance()
    save.gold += 50
    print(f"  [MENU] zlato: {save.gold}, HP: {save.hp}")


def boj():
    save = GameState.get_instance()
    save.hp -= 30
    print(f"  [BOJ] zlato: {save.gold}, HP: {save.hp}")


def main():
    print("=== Dungeoneer | Singleton part2: SE vzorem ===\n")
    menu()
    boj()
    s = GameState.get_instance()
    print()
    print(f"Stejny save? {GameState.get_instance() is s}")
    print(f"Vysledek: HP={s.hp}, zlato={s.gold}")


if __name__ == "__main__":
    main()
