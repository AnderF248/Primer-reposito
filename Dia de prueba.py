print("Guardador de usuarios")
nombre = input("¿Cual es tu nombre?")
with open ("usuarios.txt", "a") as f:
    f.write(nombre + "\n" )
    print("Nombre guardado correctamente")
with open ("usuarios.txt", "r") as f:
    lineas = f.readlines()
print(f"Ahora hay {len(lineas)} usuarios registrados")

