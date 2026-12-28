
class Person:
    def __init__(self, name, age):
        if (age > 17):
            self.name = name
            self.age = age

person1 = Person("Eduardo", 36)

print(person1)
print(person1.name)
print(person1.age)

person2 = Person("Daniel", 17)
# print(person2.name)
# print(person2.age)
