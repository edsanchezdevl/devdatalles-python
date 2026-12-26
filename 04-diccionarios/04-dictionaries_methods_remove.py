
user = {
    "name": "Eduardo",
    "age": 36,
    "greet": "Hola mundo",
    "numbers": [7, 0, 9, 153]
}

# .copy
user_copy = user.copy()
user_copy["age"] = 20
print(user_copy)

# .pop() => Elimina la llave que recibe como argumento
user_copy.pop("age")
print(user_copy)

# .popitem() => Elimina el último elemento del diccionario
user_copy.popitem()
print(user_copy)

# update() => Actualiza el item que se recibe como argumento con su valor
user_copy.update({"name": "Eduardo D."})
print(user_copy)

# .append()
user["skills"] = user.get("skills", [])
user["skills"].append("python")
user["skills"].append("django")
print(user)
