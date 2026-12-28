
class Person:
    
    def __init__(self, name, age):
        if (age > 17):
            self.name = name
            self.age = age
            self.__password = "" #atributo privado => name mangling: Renombra de forma interna el atributo/metodo para evitar que se acceda a los valores _NOMBRECKASE__password
            # Renombre del atributo _Person__password

    def __generate_password(self):
        return f"$${self.name}{self.age}"

person1 = Person("Eduardo", 36)
print(person1.name)
# print(person1.__password) => Marca error de compilación
print(person1._Person__generate_password()) # Se puede acceder a ellos mediante el renombre que hace el compilador
# print(person1.__generate_password)
