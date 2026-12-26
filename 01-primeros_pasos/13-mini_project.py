
# Recibir de forma dinámica el nombre, año de nacimiento, correo y password

name = input('¿Cuál es tu nombre?')
year_of_birth = input('¿En qué año naciste?')
email = input('¿Cuál es tu correo electrónico?')
password = input('Escribe tu contraseña: ')

future_age = 2050 - int(year_of_birth)
password_length = len(password)

card = f"""
    Nombre: {name}
    Email: {email}
Tendrás {future_age} años en 2050
Tu contraseña es: {'*' * password_length}
"""

print(card)
