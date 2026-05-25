#static a class metody 
class Calculator:
    def __init__(self, value):
        self.value = value
    @staticmethod
    def plus(x, y):
        return x+y

print(Calculator.plus(2,3))
class Calculator2:
    def __init__(self,value):   
        self.value=value
    
    def plus(x,y):
        return x+y
print(Calculator2.plus(2,3))#nebude funvat bez instance 

class Person :
    def __init__(self,name):
        self._name=name

    @classmethod
    def jmeno_prijmeni(cls,jmeno,prijmeni):
        return cls(f"{jmeno} {prijmeni}")
p = Person.jmeno_prijmeni("Alice","Smith")
print(p._name)