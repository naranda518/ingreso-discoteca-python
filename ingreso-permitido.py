

# Paso 1: Solicitar al usuario que ingrese la edad del cliente

from operator import truediv


edad = int(input("Por favor, ingresa tu edad: "))
# se debe castear a entero


# Paso 2: Solicitar al usuario que ingrese la edad del cliente

permitido = True
if edad >= 18:
    permitido = True
else:
    permitido = False 

# ----- Otra forma de hacerlo es con ternario
# permitido = True if edad >= 18 else False y se sigue en el paso 3

# Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca

if permitido:
    print("Puedes ingresar a la discoteca")
else:
    print("Lo sentimos mucho, no se puede ingresar a la discoteca siendo menor de edad")

