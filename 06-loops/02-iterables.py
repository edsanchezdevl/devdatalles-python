
numbers = [1,2,3,4,5]
# Iterables: Iterables, listas, diccionarios, Set, tuplas
# Iterador: Objeto que recuerda su posición

# for number in numbers:
#     print(number)

iterator = iter(numbers)
# print(iterator)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

user = {
    'name':'Eduardo',
    'age': 36,
    'can_swim': True
}

for key, value in user.items():
    print(key, value)
