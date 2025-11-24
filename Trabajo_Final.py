Productos = []
Citas = []

def registro_producto():
    print("\n ----- Registro del producto ----- ")
    Nombre_P = input("Nombre del Producto: ").strip().title()
    Codigo = int(input("Codigo del Producto: "))
    Precio = int(input("Precio del Producto: "))
    
    Producto = {"Nombre_P": Nombre_P, "Codigo": Codigo, "Precio": Precio}
    Productos.append(Producto) 
    print(" Producto Registrado Con Exito ")

def registro_cita():
    print("\n Registro de cita")
    Nombre_M = input("Nombre de la mascota: ").strip().title()
    Tipo_Ani = input("Tipo de animal: ")
    Nombre_D = input("Nombre del dueño: ")
    Cedula = int(input("Numero de Cedula: "))
    Telefono = int(input("Numero del Telefono: "))
    Fecha = input("Fecha de la cita: ")
    
    Cita = {"Nombre_M": Nombre_M, "Tipo_Ani": Tipo_Ani, "Nombre_D": Nombre_D, "Cedula": Cedula, "Telefono": Telefono, "Fecha": Fecha}
    Citas.append(Cita) 
    print(" Cita Registrado Con Exito ")

def Buscar_Producto():
    print("\n ----- Buscar Productos ----- ")
    codigo = int(input("Codigo del producto a buscar: "))
    
    Encontrados = [e for e in Productos if e["Codigo"] == codigo]  
    
    if Encontrados:
        for e in Encontrados:
            print(f"{e['Nombre_P']} - {e['Codigo']} - {e['Precio']}")
    
    else:
        print(" No se encontro ningun producto en la base de datos ")

def Buscar_Cita():
     print("\n ----- Buscar Cita ----- ")
     Cedula = int(input("Ingresa la Celuda del dueño de la mascota: "))
    
     Encontrados = [e for e in Citas if e["Cedula"] == Cedula] 
    
     if Encontrados:
        for e in Encontrados:
            print(f"{e['Nombre_M']} - {e['Tipo_Ani']} - {e['Nombre_D']} - {e['Cedula']} - {e['Telefono']} - {e['Fecha']}")
    
     else:
        print(" No se encontro ningun producto en la base de datos ")

def menu():
    
    while True:
        print("\n ==== MENÚ PRINCIPAL === ")
        print("1. Registrar Producto ")
        print("2. Programar Cita")
        print("3. Consultar Producto")
        print("4. Consultar Cita ")
        print("5. Salir")
        
        opcion = input("Elije una opcion (1-5): ")
        
        if opcion == "1":
            registro_producto()
        elif opcion == "2":
            registro_cita()
        elif opcion == "3":
            Buscar_Producto()
        elif opcion == "4":
            Buscar_Cita()
        elif opcion == "5":
            print("\n === Hasta Luego === ")
            break
        else:
            print("Opcion Invalida, Vuelve A Intentarlo")

def main():
    menu()

if __name__ == "__main__":
    main()
