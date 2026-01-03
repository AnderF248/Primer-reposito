def menu_comidas():
    print(" Comidas " )
    print("Opción 1 = Hamburgesas " )
    print("Opción 2 = Tacos " )
    print("Opción 3 = Pizzas " )
    print("Opcion 4 = Regresar al menu principal" )
    opcion_comida = int(input(" ¿Que opción elijes? "))
    if opcion_comida == 1:
        menu_comidas_1()
    elif opcion_comida == 2:
        menu_comidas_2()
    elif opcion_comida == 3:
        menu_comidas_3()
    elif opcion_comida == 4:
        menu()
    else:
        print("Error, repite el menu")
        menu_comidas()

def menu_comidas_1():
    print(" Precios " )
    print("Opción 1 = $1 " )
    print("Opción 2 = $2 " )
    print("Opción 3 = $3 " )
    print("Opcion 4 = Regresar al menu de comidas")
    respuesta = int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria una Hamburgesa de un dolar")
        pedido_1 = ("Hamburgesa = $1")
        pedido.append(pedido_1)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 2 :
        print( "Bien, su pedido seria una Hamburgesa de dos dolares")
        pedido_2 = ("Hamburgesa = $2")
        pedido.append(pedido_2)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3 :
        print( "Bien, su pedido seria una Hamburgesa de tres dolares")
        pedido_3 = ("Hamburgesa = $3")
        pedido.append(pedido_3)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_comidas()
    else:
        print(" Precio invalido ")
        print("Repetimos el menu")
        menu_comidas_1()
def menu_comidas_2():
    print(" Precios " )
    print("Opción 1 = $0.50 " )
    print("Opción 2 = $1 " )
    print("Opción 3 = $1.50 " )
    print("Opcion 4 = Regresar al menu de comidas")
    respuesta = int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria un taco de $0.50 ")
        pedido_4 = ("Taco = $0.50")
        pedido.append(pedido_4)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")    
    elif respuesta == 2:
        print( "Bien, su pedido seria un taco de un dolar")
        pedido_5 = ("Taco = $1")
        pedido.append(pedido_5)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3:
        print( "Bien, su pedido seria un taco de un dolar con cincuenta centavos")
        pedido_6 = ("Taco = $1.50")
        pedido.append(pedido_6)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_comidas()
    else:
        print("Pedido ivalido")
        print("Repetimos el menu")
        menu_comidas_2()
def menu_comidas_3():
    print(" Precios " )
    print("Opción 1 = $2 " )
    print("Opción 2 = $2.50 " )
    print("Opción 3 = $3.50 " )
    print("Opcion 4 = Regresar al menu de comidas")
    respuesta= int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria una pizza de $2")
        pedido_7 = ("pizza = $2")
        pedido.append(pedido_7)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")    
    elif respuesta == 2:
        print( "Bien, su pedido seria una pizza de $2.50")
        pedido_8 = ("pizza = $2.50")
        pedido.append(pedido_8)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3:
        print( "Bien, su pedido seria una pizza de $3.50")
        pedido_9 = ("Taco = $3.50")
        pedido.append(pedido_9)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de comidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_comidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_comidas()
    else:
        print("Pedido invalido")
        print("Repetimos el menu")
        menu_comidas_3()
def menu_bebidas():
    print(" Bebidas " )
    print("Opción 1 = Cafe " )
    print("Opción 2 = Gaseosa " )
    print("Opción 3 = Jugo " )
    print("Opcion 4 = Regresar al menu principal" )
    opcion_bebidas = int(input(" ¿Que opción elijes? "))
    if opcion_bebidas == 1 :
        menu_bebidas_1()
    elif opcion_bebidas == 2 :
        menu_bebidas_2()
    elif opcion_bebidas == 3 :
        menu_bebidas_3()
    elif opcion_bebidas == 4 :
        menu()
    else:
        print("Repetimos es menu")
        menu_bebidas()
def menu_bebidas_1():
    print(" Precios " )
    print("Opción 1 = $0.25 " )
    print("Opción 2 = $0.50 " )
    print("Opción 3 = $0.75 " )
    print("Opcion 4 = Regresar al menu de bebidas")
    respuesta = int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria un cafe de $0.25 ctvs")
        pedido_10 = ("Cafe = $0.25")
        pedido.append(pedido_10)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = input("¿Que opcion elijes?")
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 2 :
        print( "Bien, su pedido seria un cafe de $0.50 ctvs")
        pedido_11 = ("Cafe = $0.50")
        pedido.append(pedido_11)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3 :
        print( "Bien, su pedido seria un cafe de $0.75 ctvs")
        pedido_12 = ("Cafe = $0.75")
        pedido.append(pedido_12)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_bebidas()
    else:
        print(" Precio invalido ")
        print("Repetimos el menu")
        menu_bebidas_1() 
def menu_bebidas_2():
    print(" Precios " )
    print("Opción 1 = $0.50 " )
    print("Opción 2 = $0.75 " )
    print("Opción 3 = $1 " )
    print("Opcion 4 = Regresar al menu de bebidas")
    respuesta = int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria una gaseosa de $0.50 ")
        pedido_13 = ("Gaseosa = $0.50")
        pedido.append(pedido_13)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = input("¿Que opcion elijes?")
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")    
    elif respuesta == 2:
        print( "Bien, su pedido seria una gaseosa de $0.75")
        pedido_14 = ("Gaseosa = $0.75")
        pedido.append(pedido_14)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3:
        print( "Bien, su pedido seria un gaseosa de un dolar")
        pedido_15 = ("Gaseosa = $1")
        pedido.append(pedido_15)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_bebidas()
    else:
        print("Opcion invalida")
        print("Repetimos es menu")
        menu_bebidas_2()

def menu_bebidas_3():
    print(" Precios " )
    print("Opción 1 = $0.50 " )
    print("Opción 2 = $0.75 " )
    print("Opción 3 = $1 " )
    print("Opcion 4 = Regresar al menu de bebidas")
    respuesta = int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria un jugo de $0.50")
        pedido_16 = ("Jugo = $0.50")
        pedido.append(pedido_16)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")    
    elif respuesta == 2:
        print( "Bien, su pedido seria una jugo de $0.75")
        pedido_17 = ("Jugo = $0.75")
        pedido.append(pedido_17)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3:
        print( "Bien, su pedido seria una jugo de $1")
        pedido_18 = ("Cafe = $1")
        pedido.append(pedido_18)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de bebidas")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_bebidas()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_bebidas()
    else:
        print("Opcion invalida")
        print("Repetimos el menu")
        menu_bebidas_3()
def menu_postres():
    print(" Postres " )
    print("Opción 1 = Pastel de chocolate " )
    print("Opción 2 = Helado " )
    print("Opción 3 = Coctel de frutas " )
    print("Opcion 4 = Regresar al menu principal")
    opcion_postres = int(input(" ¿Que opción elijes? "))  
    if opcion_postres == 1:
        menu_postres_1()
    elif opcion_postres == 2:
        menu_postres_2()
    elif opcion_postres == 3:
        menu_postres_3()
    elif opcion_postres == 4 :
        menu()
    else:
        print("Opcion invalida")
        print("Repetimos el menu")
        menu_postres()
def menu_postres_1():
    print(" Precios " )
    print("Opción 1 = $1.25 " )
    print("Opción 2 = $2.50 " )
    print("Opción 3 = $2.75 " )
    print("Opcion 4 = Regresar al menu de postres")
    respuesta = int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria un paste de chocolate de $1.25 ctvs")
        pedido_19 = ("Pastel de chocolate = $1.25")
        pedido.append(pedido_19)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")
    elif respuesta == 2 :
        print( "Bien, su pedido seria un paste de chocolate de $2.50 ctvs")
        pedido_20 = ("Pastel de chocolate = $2.50")
        pedido.append(pedido_20)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3 :
        print( "Bien, su pedido seria un paste de chocolate de $2.75")
        pedido_21 = ("Pastel de chocolate = $2.75")
        pedido.append(pedido_21)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_postres()    
    else:
        print(" Precio invalido ")
        print("Repetimos el menu")
        menu_postres_1()

def menu_postres_2():
    print(" Precios " )
    print("Opción 1 = $1.50 " )
    print("Opción 2 = $1.75 " )
    print("Opción 3 = $2 " )
    print("Opcion 4 = Regresar al menu de postres")
    respuesta = int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria un helado de $1.50 ")
        pedido_22 = ("Helado = $1.50")
        pedido.append(pedido_22)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")    
    elif respuesta == 2:
        print( "Bien, su pedido seria un helado de $1.75")
        pedido_23 = ("Helado = $1.75")
        pedido.append(pedido_23)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3:
        print( "Bien, su pedido seria un helado de $2")
        pedido_23 = ("Helado = $2")
        pedido.append(pedido_23)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_postres()
    else:
        print("Opcion invalida")
        print("Repetimos menu")
        menu_postres_2()

def menu_postres_3():
    print(" Precios " )
    print("Opción 1 = $1.50 " )
    print("Opción 2 = $1.75 " )
    print("Opción 3 = $2 " )
    print("Opcion 4 = Regresar al menu de postres")
    respuesta = int(input(" ¿Que opción de precio elijes? "))
    if respuesta == 1:
        print( "Bien, su pedido seria un coctel de futas de $1.50")
        pedido_24 = ("Coctecl de frutas = $1.50")
        pedido.append(pedido_24)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")    
    elif respuesta == 2:
        print( "Bien, su pedido seria un coctel de futas de $1.75")
        pedido_25 = ("Coctecl de frutas = $1.75")
        pedido.append(pedido_25)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")
    elif respuesta == 3:
        print( "Bien, su pedido seria un coctel de futas de $2")
        pedido_26 = ("Coctecl de frutas = $2")
        pedido.append(pedido_26)
        print("--Opciones--")
        print("Opcion 1 = Finalizar pedido")
        print("Opcion 2 = Regresar al menu de postres")
        seguido = int(input("¿Que opcion elijes?"))
        if seguido == 1:
            print("Pedido relizado")
            guardar_pedido()
        elif seguido == 2:
            menu_postres()
        else:
            print("Intenta de nuevo")
    elif respuesta == 4 :
        menu_postres()
    else:
        print("Opcion invalida")
        print("Repetimos menu")
        menu_postres_3()
def menu():
    print("Tuchoza")
    print("Bienvenido")
    print( "Menu "  )
    print("Opción 1 = Comidas " )
    print("Opción 2 = Bebidas " )
    print("Opción 3 = Postres " )
    print("Opcion 4 = Salir ")
    opcion_de_compra = int(input(" ¿Que opción elijes? "))
    if opcion_de_compra == 1:
        menu_comidas()
    elif opcion_de_compra == 2:
        menu_bebidas()
    elif opcion_de_compra == 3:
        menu_postres()
    else:
        ("saliendo =(")

pedido = []
from datetime import datetime

def guardar_pedido():
    # Crear nombre único con fecha y hora actual
    fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nombre_archivo = f"pedido_{fecha}.txt"
    
    # Guardar el pedido en el nuevo archivo
    with open(nombre_archivo, "w") as f:
        f.write("\n".join(pedido))
    suma()
    
    print(f"✅ Pedido guardado correctamente en '{nombre_archivo}'.")
def suma():
    total = 0.0
    for linea in pedido:
        try:
            nombre, precio = linea.split("-")
            total += float(precio.strip())
        except ValueError:
            print(f"No se pudo leer el precio en: {linea}")
    print("\nTotal a pagar :$¨{total:.2f}")
menu()
