

# Métodos de adición: metodos que agregan cosas a las listas

number_list = [1, 2, 3, 4, 5]

# append:agrega un valor a la lista
print(number_list)
number_list.append(6)

# insert: inserta un valor en la lista. Recibe la posición en dónde se desea insertar el nuevo valor y el valor a insertar, en ese orden especifico
number_list.insert(2, 8)
print(number_list)

# extends: agrega una lista dentro de otra lista
number_list.extend([11, 12, 13, 14])
print(number_list)
