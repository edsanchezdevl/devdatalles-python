

numbers_list = [1, 2, 3, 4, 5]

# index: devuelve la posición del valor que queremos encontrar
print(numbers_list.index(3))

# index: se puede delimitar el rango de búsqueda
print(numbers_list.index(3, 0, 4))

# in: indica si un valor está en la lista o no
print(2 in numbers_list)

# count: cuenta las veces que aparece el valor que se envía como argumento
print(numbers_list.count(2))
