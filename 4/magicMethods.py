class Pokemon:
    def __init__(self, name, level):
        self.name = name
        self.level = level

    def __str__(self):
        return f'status: {self.name} (level {self.level})'
    def __eq__(self, other):
        return self.name == other.name and self.level == other.level
    def __repr__(self):
        return f'Pokemon(name={self.name}, level={self.level})'
    def __gt__(self,other):
	    return self.level > other.level


pikachu = Pokemon('Pikachu', 10)
print(pikachu)  # Output: status: Pikachu (level 10)
pikachu2 = Pokemon('Pikachu', 10)
print(pikachu == pikachu2)  # Output: True
print(repr(pikachu))  # Output: Pokemon(name=Pikachu, level=10)
bulbasaur = Pokemon('Bulbasaur', 5)
print(pikachu > bulbasaur) 
print(dir(Pokemon))