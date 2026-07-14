import arreglo as arre
def main():
    coleccion_arreglos = []
    while True:
        arre.leer_opcione()
        opcion = arre.leer.opcion()
        if opcion == 1:
            arre.registrar_arreglo(coleccion_arreglos)
        elif opcion == 2:
            print("---Buscar arreglo ----")
            busqueda = input("Ingrese el tipo de arrelo a buscar: ")
            posicion = arre.localizar_arreglo(coleccion_arreglos,busqueda)
            if posicion != -1:
                arreglo = coleccion_arreglos[posicion]
                print(f"Arreglo encontrado en la posición: {posicion}")
                print(f"Nombre: {arreglo['nombre']}")
                print(f"tipo: {arreglo['tipo']}")
                print(f"Carga: {arreglo['carga']}")
               
            else:
                print(f"El servidor '{busqueda}' no se encuentra registrado")
        elif opcion == 3:
            print("--- Eliminar Servidores ---")
            eliminar = input("Ingrese el nombre del servidor a eliminar: ")
            posicion = vld.localizar_servidor(coleccion_servidores,eliminar)
            if posicion != -1:
                coleccion_servidores.pop(posicion)
                print(f"El servidor ha sido eliminado del sistema")
            else:
                print(f"El servidor '{eliminar}' no se encuentra registrado")
        elif opcion == 4:
            vld.procesar_alertas(coleccion_servidores)
            print("Servidores analizados y actualizados globalmente")
        elif opcion == 5:
            vld.procesar_alertas(coleccion_servidores)
            print("\n=== LISTA DE SERVIDORES ===")
            for serv in coleccion_servidores:
                texto_estado = "CRITICO" if serv["critico"] else "ESTABLE"
                print(f"Nombre: {serv['nombre']}")
                print(f"Uptime: {serv['uptime']} días")
                print(f"Carga: {serv['carga']}")
                print(f"Estado: {texto_estado}")
                print("**********************************")
        elif opcion == 6:
            print("Saliendo del sistema...")
            break
if __name__ == "__main__":
    main()