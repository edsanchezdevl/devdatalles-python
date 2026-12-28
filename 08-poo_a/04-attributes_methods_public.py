
class Person:
    species = "Humano"

    def __init__(self, name, age):
        if (age > 17):
            self.name = name #atributos de instancia
            self.age = age

    def work(self):
        return f"{self.name} está trabajando duro"

    def eat(self, food):
        if food.lower() == 'tacos':
            return 'SUPERPOWERS'
        else:
            return '+Energía'

person1 = Person("Eduardo", 36)
print(person1.name)
print(person1.age)
print(person1.species)
print(person1.work())
print(person1.eat('TAcos'))
print(person1.eat('Pizza'))

