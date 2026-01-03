import random
import string
def generar_contraseña(longitud=12, usar_letras=True , usar_numeros=True, usar_simbolos=True):
    caracteres= ""
    if usar_letras:
        caracteres += string.ascii_letters
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation
    if not caracteres:
        return "Debes seleccionar al menos un tipo de caracteres."
    contraseña = "".join(random.choice(caracteres) for _ in range(longitud))
    return contraseña
#uso
print("Generador de contraseñas")
longitud = int(input("¿De cuantos caracteres quieres tu contraseña?"))
print("¿Incluir letras?(s/n):", end="")
letras = input().lower() == "s"
print("¿Incluir numero?(s/n):", end= "")
numeros = input().lower() == "s"
print("¿Incluir simbolos?(s/n)", end= "")
simbolos = input().lower() == "s"

print("Tu contraseña es:",generar_contraseña(longitud, letras, numeros, simbolos))