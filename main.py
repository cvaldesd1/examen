import validaciones as vld
def main():
    coleccion_arreglos = []
    coleccion_bodega = []
    while True:
        vld.mostrar_opciones()
        opcion = vld.solicitar_opcion()
        
        if opcion == 1:
        tipo = input("Ingrese tipo de areglo: ")
        unidades_tipo(tipo, arreglos, bodega)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min <= p_max:
                        break
                    else:
                        print("El precio mínimo debe ser menor o igual al máximo.")
                except:
                    print("Debe ingresar valores enteros")
                
        busqueda_precio(p_min, p_max, arreglos, bodega)
        
        elif opcion == 3:
            continuar = "s"
            while continuar.lower() == "s":
                codigo = input("Ingrese código del arreglo: ")
                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                            if nuevo_precio > 0:
                            break
                    except ValueError:
                        pass
                if actualizar_precio(codigo, nuevo_precio, bodega):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                continuar = input("¿Desea actualizar otro precio (s/n)?: ")
        elif opcion == 4:
            codigo = input("Ingrese código del arreglo: ")
            nombre = input("Ingrese nombre: ")
            tipo = input("Ingrese tipo: ")
            color = input("Ingrese color principal: ")
            tamano = input("Ingrese tamaño (S/M/L): ")
            tarjeta = input("¿Incluye tarjeta? (s/n): ")
            temporada = input("Ingrese temporada: ")
            try:
                precio = int(input("Ingrese precio: "))
                unidades = int(input("Ingrese unidades: "))
            except ValueError:
                print("Precio o unidades inválidos")
                continue
            if not validar_codigo(codigo):
                print("Código inválido")
            elif not validar_nombre(nombre):
                print("Nombre inválido")
            elif not validar_tipo(tipo):
                print("Tipo inválido")
            elif not validar_color(color):
                print("Color inválido")
            elif not validar_tamano(tamano):
                print("Tamaño inválido")
            elif not validar_tarjeta(tarjeta):
                print("Dato de tarjeta inválido")
            elif not validar_temporada(temporada):
                print("Temporada inválida")
            elif not validar_precio(precio):
                print("Precio inválido")
            elif not validar_unidades(unidades):
                print("Unidades inválidas")
            else:
                incluye_tarjeta = tarjeta.lower() == "s"
                if agregar_arreglo(
                    codigo,
                    nombre,
                    tipo,
                    color,
                    tamano,
                    incluye_tarjeta,
                    temporada,
                    precio,
                    unidades,
                    arreglo,
                    bodega):
                    print("Arreglo agregado")
            else:
                print("El código ya existe")
  
        elif opcion == 5:
            codigo = input("Ingrese código del arreglo: ")
        if eliminar_arreglo(codigo, arreglos, bodega):
            print("Arreglo eliminado")
        else:
            print("El código no existe")
        
        else:
            print("Programa finalizado.")
        break
 


