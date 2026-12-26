
name = input('Nombre del candidato: ')
experience = int(input('Años de experiencia: '))
skills = input(
    'Ingrese sus habilidades separadas con comas(eje. Python, Laravel, Golang, Django, etc): ').split(',')

evaluate_skills = 'Python' in skills or 'Django' in skills

result = ''
if evaluate_skills:
    if experience >= 3:
        result = 'Candidato optimo'
    elif experience >= 1:
        result = 'Buen candidato'
    else:
        result = 'Posible candidato'
else:
    result = 'No apto, se guardará CV para futuras ofertas'

print(f"El candidato {name} es: {result}")
