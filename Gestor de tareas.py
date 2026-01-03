print("=== Gestor de Tareas ===")

tareas = []

def mostrar_tareas():
    if not tareas:
        print("No hay tareas registradas.")
    else:
        for i, t in enumerate(tareas, start=1):
            estado = "✔️" if t["completada"] else "❌"
            print(f"{i}. {t['nombre']} - {estado}")

def agregar_tarea():
    nombre = input("Ingrese el nombre de la tarea: ")
    tareas.append({"nombre": nombre, "completada": False})
    print("Tarea agregada con éxito.")

def completar_tarea():
    mostrar_tareas()
    try:
        indice = int(input("Número de la tarea a completar: ")) - 1
        tareas[indice]["completada"] = True
        print("Tarea marcada como completada.")
    except:
        print("Número inválido.")

def eliminar_tarea():
    mostrar_tareas()
    try:
        indice = int(input("Número de la tarea a eliminar: ")) - 1
        eliminado = tareas.pop(indice)
        print(f"Tarea '{eliminado['nombre']}' eliminada.")
    except:
        print("Número inválido.")

opcion = ""
while opcion != "5":
    print("\nOpciones:")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")

    opcion = input("Elija una opción: ")

    if opcion == "1":
        agregar_tarea()
    elif opcion == "2":
        mostrar_tareas()
    elif opcion == "3":
        completar_tarea()
    elif opcion == "4":
        eliminar_tarea()
    elif opcion == "5":
        print("Saliendo del gestor...")
    else:
        print("Opción inválida.")