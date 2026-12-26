
python_course = {'Ana', 'Luis', 'María', 'Pedro'}
java_course = {'Pepito', 'Pedro', 'Carlos', 'Eduardo'}

two_course = python_course.intersection(java_course)
# print(two_course)

only_python = python_course.difference(java_course)
# print(only_python)

all_students = python_course.union(java_course)
# print(all_students)


