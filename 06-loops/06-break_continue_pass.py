
# Pass: brinca la línea
for item in [1,2,3,4,5]:
    pass


# break: Corta el bloque de códgio
for item in [1,2,3,4,5]:
    if item == 4:
        break
    print(item)


# continue: ignora la siguiente línea de código
number = 0
while number < len([1,2,3,4,5]):
    number += 1
    continue
    print(number)

