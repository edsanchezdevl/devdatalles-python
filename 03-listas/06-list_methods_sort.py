
letters = ['a', 'b', 'z', 'g', 'm', 'o', 'c', 'd', 'e']

# sort: ordena una lista según el tipo de dato
print(letters)

letters.sort()
# print(letters)

# sorted: ordena la lista creando una nueva
new_letters = sorted(letters)
print(new_letters)

new_letters = letters.copy()
new_letters.sort()

# reverse: altera la lista ordenandola de forma inversa
letters.reverse()
print(letters)
