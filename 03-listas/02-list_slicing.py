
# Rebanar/cortar listas


shopping_cat = [
    'Camisas',
    'Tenis',
    'Calcetas',
    'Pantalones']


print(shopping_cat[0])  # Crea una lista nueva

# [Inicio : Fin]
print(shopping_cat[0:2])  # Crea una lista nueva
new_list = shopping_cat[0:2]
print(new_list)

new_list[0] = 'Zapatos'
print(new_list)

# se crea una lista nueva con los items del primero al último elemento
new_cart = shopping_cat[:]
