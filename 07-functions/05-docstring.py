'''
Esto es un bloque de comentario
'''
"""Este es otro bloque de comentario"""

# 
def hello(greet="Hola", name="invitado"):
    """
    Info: Esta es una función para devolver un saludo personalizado.
    Devuelve un string o un print
    """
    
    print(f"{greet}, {name}")

# Keyword arguments
hello(name="Eduardo", greet="Hola")

def multiply(a:float, b: int)-> float:
    """
    Info: Multiplica dos números y devuelve el resultado
    """
    return a*b

print(multiply(20.5, 3))
    


