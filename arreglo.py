def leer_opcion():
    print ("========== MENÚ PRINCIPAL ==========")
    print ("1. Unidades por tipo de arreglo")
    print ("2. Búsqueda de arreglos por rango de precio")
    print ("3. Actualizar precio de arreglo")
    print ("4. Agregar arreglo")
    print ("5. Eliminar arreglo")
    print ("6. Salir")
    print ("=====================================")

def solicitar_opcion():
    try:
        opcion = int (input("Selecione una opcion"))
        return opcion
    except ValueError:
        return -1

def nombre(arreglo_floral,nombre,color_princiapl,temporada):
    return len(arreglo_floral.strip()) > 0
    return len(nombre.strip()) > 0
    return len(color_princiapl.strip()) > 0
    return len(temporada.strip()) > 0


def tamaño_arreglo(tamaño):
    try:
        altura = int (tamaño)
        return altura str(S,M,L)
    except ValueError:
        return False

def busqueda_precio(p_min, p_max):
    try:
        valor = int (p_min,p_max)
        return valor > 0
    except ValueError:
        return False

def incluye_tarjeta(tarjeta):
    tarjeta = str(input("indique si incluye tarjeta S o N"))
    try:
        tarjeta = 'S':
        return True
    except ValueError:
        return False

def validar_precio(precio):
    try:
        valor = int (precio)
        return 1 <= valor <= 999999999
    except ValueError:
        return False

def bodega(unidades):
    try:
        cantidad = int (unidades)
        return 1 <= cantidad <= 999999
    except ValueError:
        return False

def registrar_arreglo(lista_arreglos):
    nom = input ("Nombre del arreglo floral")
    tipo = input ("tipo de arreglo")
    cp = input ("Color principal del arreglo")
    tam = input ("Tamaño del arreglo")
    tarj = input ("incluye tarjeta")
    temp = input ("Temporada de disponibilidad")
    pre = input (f"El valor es: {precio}")
    uni = input (f"La cantidad es: {unidades} ")
    if not nombre(nom):
        print("[ERROR]: El nombre no puede estar vacío")
        return
    if not nombre(tipo):
        print("[ERROR]: El tipo de arrelgo no puede estar vacío")
        return
    if not nombre(color_princiapl):
        print("[ERROR]: El Color priciapl no puede estar vacío")
        return
    if not tamaño_arreglo(tamaño):
        print("[ERROR]: El tamaño debe ser S, M o L")
        return
    if not incluye_tarjeta(tarj):
        print("[ERROR]: Debe indicar si lleva o no tarjeta")
        return
    if not nombre(temp):
        print("[ERROR]: La temporada no puede estar vacío")
        return

    registro_arreglos = {
        "Nombre del arrelgo":nom.strip(),
        "Tipo de arreglo":tipo.strip(),
        "Color del arreglo":cp.strip(),
        "Tamaño del arreglo":tam.strip(),
        "Incliuye tarjeta":str(tarj),
        "Temporada":tem.strip(),
        "Precio":int(pre),
        "Unidades":int(uni)
    }
    lista_arreglos.append(Nuevo_arreglo)
    print("Arreglo añadido con exito")

def localizar_arreglo(lista_arreglos,nombre_buscar):
    for i in range(len(lista_arreglos)):
        if [lista_arreglos]["nombre"].lower()==nombre_buscar.strip().lower():
            return i
    return -1

