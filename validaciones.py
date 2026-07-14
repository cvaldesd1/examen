def leer_opcion():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
    print("=====================================")

def solicitar_opcion():
    try:
        opción = int(input("Seleccione una opción"))
        return opcion
    except ValueError:
        return -1

def validar_nombre(nombre):
    return len(nombre.strip()) > 0

def validar_
