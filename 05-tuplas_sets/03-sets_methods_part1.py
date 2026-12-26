
# Comparación de conjuntos

# .add() => Agrega un nuevo elemento, en caso de que ya existe lo omite
my_set = {123, 456, 789}
my_set.add(77)

print(my_set)

# .remove() => elimina el item enviado, en caso de que no exista el item causa un error
my_set.remove(123)
print(my_set)

# .discard() => elimina el item enviado, no marca error si no existe el item
# my_set.discard(77)
my_set.discard(7)
print(my_set)

# pop() => Elimina un elemento al azar y lo devuelve
print(my_set.pop())
print(my_set)
