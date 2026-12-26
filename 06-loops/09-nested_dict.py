
nested_dict = {
    "Persona1": { "Nombre":"Eduardo", "Edad": "36", "ciudad":"Monterrey" },
    "Persona2": { "Nombre":"Daniel", "Edad": "35", "ciudad":"Cancún" },
    "Persona3": { "Nombre":"Karen", "Edad": "30", "ciudad":"Monterrey" }
}

# print(nested_dict)

for key, value in nested_dict.items():
    # print(f"{key}")
    for sub_key , sub_value in value.items():
        print(f"{sub_key}: {sub_value}")


