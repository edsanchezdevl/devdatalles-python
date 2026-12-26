
# Se utiliza la clase range para generar un arreglo con el rango indicado
# Se utiliza la clase lista para poder generar la lista del rango enviado
numbers = list(range(100))
print(numbers)

# join para poder unir diferentes items de una lista
sentence = ' '.join(['Hola mundo', 'desde', 'un', 'join'])
print(sentence)

total = sum(numbers)
mayor = max(numbers)
menor = min(numbers)
elements = len(numbers)

print(total)
print(mayor)
print(menor)
print(elements)
