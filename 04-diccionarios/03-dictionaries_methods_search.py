
user = {
    "name": "Eduardo",
    "age": 36,
    "greet": "Hola mundo",
    "numbers": [7, 0, 9, 153]
}

# .get()
print(user.get("name"))

# in
print(user.values())
print(user.keys())
print("Eduardo" in user)
print("name" in user)
print("Eduardo" in user.keys())
print("Eduardo" in user.values())

# items()
print(user.items())
