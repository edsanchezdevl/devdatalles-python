
students = {
    "Ana": [8, 7, 9],
    "Luis": [6, 5, 7],
    "Sofía": [10, 9, 10]
}

students["Eduardo"] = [10, 7, 9]

name = input("Ingresa el nombre del alumno: ")
if name in students:

    student_grades = students[name]
    total_grade = (student_grades[0] +
                   student_grades[1] + student_grades[2]) / 3
    if total_grade >= 6.0:
        print(f"{name} arpobó con un promedio de: {total_grade}")
    else:
        print(f"El alumno reprobó con un promedio de: {total_grade}")

else:
    print("El estudiante no esta registrado.")
