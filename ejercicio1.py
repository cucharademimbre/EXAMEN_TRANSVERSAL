def leer_opcion():
    try:
        opcion = int(input("Ingrese opción: "))
        if opcion < 1 or opcion > 6:
            print("Debe seleccionar una opción válida")
            opcion = 0
    except ValueError:
        print("Debe seleccionar una opción válida")
        opcion = 0
    return opcion


def unidades_categoria(herramientas, bodega, categoria):
    totalUnidades = 0
    for codigo in herramientas:
        if herramientas[codigo][1].lower() == categoria.lower():
            totalUnidades = totalUnidades + bodega[codigo][1]
    print("El total de unidades disponibles es:", totalUnidades)


def busqueda_precio(herramientas, bodega, p_min, p_max):
    listaEncontradas = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if precio >= p_min and precio <= p_max and unidades != 0:
            nombre = herramientas[codigo][0]
            listaEncontradas.append(nombre + "--" + codigo)
    if len(listaEncontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        print("Las herramientas encontradas son:", sorted(listaEncontradas))


def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False


def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    return False


def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_categoria(categoria):
    return categoria.strip() != ""


def validar_subcategoria(subcategoria):
    return subcategoria.strip() != ""


def validar_marca(marca):
    return marca.strip() != ""


def validar_pais_origen(pais_origen):
    return pais_origen.strip() != ""


def validar_es_electrica(es_electrica):
    return es_electrica == "s" or es_electrica == "n"


def validar_precio(precio):
    return precio > 0


def validar_unidades(unidades):
    return unidades >= 0


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    if buscar_codigo(herramientas, codigo):
        return False
    herramientas[codigo] = [nombre, categoria, subcategoria, marca, pais_origen, es_electrica]
    bodega[codigo] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    return False


herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
}

bodega = {
    'H001': [89990, 8],
    'H002': [12990, 15],
    'H003': [149990, 3],
    'H004': [199990, 0],
    'H005': [34990, 6],
    'H006': [79990, 4]
}

opcionElegida = 0

while opcionElegida != 6:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")
    opcionElegida = leer_opcion()

    if opcionElegida == 1:
        categoriaConsultada = input("Ingrese categoría a consultar: ")
        unidades_categoria(herramientas, bodega, categoriaConsultada)

    elif opcionElegida == 2:
        preciosValidos = False
        while not preciosValidos:
            try:
                precioMinimo = int(input("Ingrese precio mínimo: "))
                precioMaximo = int(input("Ingrese precio máximo: "))
                if precioMinimo < 0 or precioMinimo > precioMaximo:
                    print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                else:
                    preciosValidos = True
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo)

    elif opcionElegida == 3:
        deseaContinuar = "s"
        while deseaContinuar == "s":
            codigoIngresado = input("Ingrese código de la herramienta: ").upper()
            try:
                nuevoPrecio = int(input("Ingrese nuevo precio: "))
                if nuevoPrecio > 0:
                    if actualizar_precio(bodega, codigoIngresado, nuevoPrecio):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El precio debe ser mayor que cero")
            except ValueError:
                print("Debe ingresar valores enteros")
            deseaContinuar = input("¿Desea actualizar otro precio (s/n)?: ")

    elif opcionElegida == 4:
        codigoNuevo = input("Ingrese código de la herramienta: ")
        nombreNuevo = input("Ingrese nombre: ")
        categoriaNueva = input("Ingrese categoría: ")
        subcategoriaNueva = input("Ingrese subcategoría: ")
        marcaNueva = input("Ingrese marca: ")
        paisOrigenNuevo = input("Ingrese país de origen: ")
        esElectricaTexto = input("¿Es eléctrica? (s/n): ")
        try:
            precioNuevo = int(input("Ingrese precio: "))
            unidadesNuevas = int(input("Ingrese unidades: "))
        except ValueError:
            print("Debe ingresar valores enteros")
        else:
            datosValidos = True
            if not validar_codigo(codigoNuevo):
                print("Código inválido")
                datosValidos = False
            if not validar_nombre(nombreNuevo):
                print("Nombre inválido")
                datosValidos = False
            if not validar_categoria(categoriaNueva):
                print("Categoría inválida")
                datosValidos = False
            if not validar_subcategoria(subcategoriaNueva):
                print("Subcategoría inválida")
                datosValidos = False
            if not validar_marca(marcaNueva):
                print("Marca inválida")
                datosValidos = False
            if not validar_pais_origen(paisOrigenNuevo):
                print("País de origen inválido")
                datosValidos = False
            if not validar_es_electrica(esElectricaTexto):
                print("Debe ingresar s o n")
                datosValidos = False
            if not validar_precio(precioNuevo):
                print("El precio debe ser mayor que cero")
                datosValidos = False
            if not validar_unidades(unidadesNuevas):
                print("Las unidades deben ser mayores o iguales a cero")
                datosValidos = False

            if datosValidos:
                esElectricaNueva = esElectricaTexto == "s"
                if agregar_herramienta(herramientas, bodega, codigoNuevo, nombreNuevo, categoriaNueva, subcategoriaNueva, marcaNueva, paisOrigenNuevo, esElectricaNueva, precioNuevo, unidadesNuevas):
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")

    elif opcionElegida == 5:
        codigoEliminar = input("Ingrese código de la herramienta: ").upper()
        if eliminar_herramienta(herramientas, bodega, codigoEliminar):
            print("Herramienta eliminada")
        else:
            print("El código no existe")

    elif opcionElegida == 6:
        print("Programa finalizado.")