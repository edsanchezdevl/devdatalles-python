
# For: para iterables(diccionarios, listas, string, duplas, arreglos, etc) cuando sepamos cuando va a terminar
# While: Cuando no sabemos cuando terminará y necesitamos una condición

my_list = [1,2,3,4,5]
for item in my_list:
    print(item)

item = 0
while item < len(my_list):
    print(item)
    item += 1

