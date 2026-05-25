class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} is {self.age} years old."
person1 = Person("Alice", 30)
person1.name = "Bob"
print(person1)  # Output: Bob is 30 years old.
#s private a _ atribut by nemel byt pouzit z venku 
class Person2:
    def __init__(self, name, age):
        self.__name = name  # Private attribute
        self.__age = age    # Private attribute

    def __str__(self):
        return f"{self.__name} is {self.__age} years old."
person2 = Person2("Alice", 30)
person2.__name = "Bob"  # This will not change the private attribute __name
print(person2)  # Output: Alice is 30 years old.

#lambda funkce
add = lambda x, y: x + y
print(add(5, 3))  # Output: 8


Users = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]

nejstarsi = sorted(Users,key=lambda x: x['age'],reverse=True)
print(nejstarsi)

#magic methody - specialni metody, ktere se volaji automaticky v urcitych situacich, napr __str__, __add__, __len__ atd.
