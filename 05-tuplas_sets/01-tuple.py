
# Son ordenadas
# Inmutable
# Permiten duplicados
# Son indexadas

my_tuple = (1, 2, 3, 4, "Hola", True, "Hi", 5, 6, 7, "Hi")
print(my_tuple)

# Métodos

# .count() cuenta cuantos elementos existen en la tupla
print(my_tuple.count("Hi"))

# .index() retorna el indice del valor que se busca. En caso de que se vuelva a repetir el valor, retorna la posición del primer valor encontrado
print(my_tuple.index("Hi"))

# my_tuple[6] = "Mundo" # Esto no se puede porque es inmutable
new_tuple = my_tuple[6]
print(new_tuple)

week = ('Lunes', 'Martes', 'Miércoles',
        'Jueves', 'Viernes', 'Sábado', 'Domingo')
