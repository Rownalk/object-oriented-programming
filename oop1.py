class Dog:
    species = "Canis familiars"
    def __init__(self,naam,age):
        self.name = naam
        self.age = age
    def bark(self):
        return f"{self.name} says WOOF!"

dog1 = Dog("Irish", 4)
dog2 = Dog("Perrie", 6)

print(dog1.name)
print(dog2.age)
print(Dog.species)
print(dog1.species)

print(dog1.bark())


class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

car1 = Car("Mercedes","Model-25")

print(car1.brand)
print(car1.model)