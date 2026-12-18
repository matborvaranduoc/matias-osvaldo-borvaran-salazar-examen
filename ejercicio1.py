def leer_opcion():
    opcionMenu = 0
    while opcionMenu < 1 or opcionMenu > 6:
        try:
            opcionMenu = int(input("Ingrese opción: "))
            if opcionMenu < 1 or opcionMenu > 6:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcionMenu


def unidades_categoria(herramientas, bodega, categoriaBuscada):
    categoriaObjetivo = categoriaBuscada.strip().lower()
    totalUnidades = 0
    for codigoHerramienta, datosHerramienta in herramientas.items():
        if datosHerramienta[1].strip().lower() == categoriaObjetivo:
            if codigoHerramienta in bodega:
                totalUnidades += bodega[codigoHerramienta][1]
    print(f"El total de unidades disponibles es: {totalUnidades}")


def busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo):
    resultadosEncontrados = []
    for codigoHerramienta, datosBodega in bodega.items():
        precioActual = datosBodega[0]
        unidadesActuales = datosBodega[1]
        if precioMinimo <= precioActual <= precioMaximo and unidadesActuales != 0:
            if codigoHerramienta in herramientas:
                nombreHerramienta = herramientas[codigoHerramienta][0]
                resultadosEncontrados.append(
                    (nombreHerramienta.lower(), f"{nombreHerramienta}--{codigoHerramienta}")
                )
    if not resultadosEncontrados:
        print("No hay herramientas en ese rango de precios.")
    else:
        resultadosEncontrados.sort(key=lambda item: item[0])
        listaFormateada = [item[1] for item in resultadosEncontrados]
        print(f"Las herramientas encontradas son: {listaFormateada}")


def buscar_codigo(diccionario, codigoBuscado):
    codigoNormalizado = codigoBuscado.strip().upper()
    for claveActual in diccionario:
        if claveActual.upper() == codigoNormalizado:
            return True
    return False


def actualizar_precio(bodega, codigoHerramienta, nuevoPrecio):
    codigoNormalizado = codigoHerramienta.strip().upper()
    if not buscar_codigo(bodega, codigoNormalizado):
        return False
    bodega[codigoNormalizado][0] = nuevoPrecio
    return True


def validar_codigo(codigoIngresado):
    return isinstance(codigoIngresado, str) and codigoIngresado.strip() != ""


def validar_nombre(nombreIngresado):
    return isinstance(nombreIngresado, str) and nombreIngresado.strip() != ""


def validar_categoria(categoriaIngresada):
    return isinstance(categoriaIngresada, str) and categoriaIngresada.strip() != ""


def validar_subcategoria(subcategoriaIngresada):
    return isinstance(subcategoriaIngresada, str) and subcategoriaIngresada.strip() != ""


def validar_marca(marcaIngresada):
    return isinstance(marcaIngresada, str) and marcaIngresada.strip() != ""


def validar_pais_origen(paisIngresado):
    return isinstance(paisIngresado, str) and paisIngresado.strip() != ""


def validar_es_electrica(respuestaElectrica):
    return respuestaElectrica.strip().lower() in ("s", "n")


def validar_precio(precioEntero):
    return precioEntero > 0


def validar_unidades(unidadesEnteras):
    return unidadesEnteras >= 0


def agregar_herramienta(
    herramientas,
    bodega,
    codigoHerramienta,
    nombreHerramienta,
    categoriaHerramienta,
    subcategoriaHerramienta,
    marcaHerramienta,
    paisOrigen,
    esElectrica,
    precioVenta,
    unidadesStock,
):
    codigoNormalizado = codigoHerramienta.strip().upper()
    if buscar_codigo(herramientas, codigoNormalizado) or buscar_codigo(bodega, codigoNormalizado):
        return False
    herramientas[codigoNormalizado] = [
        nombreHerramienta.strip(),
        categoriaHerramienta.strip(),
        subcategoriaHerramienta.strip(),
        marcaHerramienta.strip(),
        paisOrigen.strip(),
        esElectrica,
    ]
    bodega[codigoNormalizado] = [precioVenta, unidadesStock]
    return True


def eliminar_herramienta(herramientas, bodega, codigoHerramienta):
    codigoNormalizado = codigoHerramienta.strip().upper()
    if not buscar_codigo(herramientas, codigoNormalizado):
        return False
    herramientas.pop(codigoNormalizado, None)
    bodega.pop(codigoNormalizado, None)
    return True


def main():
    herramientas = {
        "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
        "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
        "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
        "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
        "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
        "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True],
    }

    bodega = {
        "H001": [89990, 8],
        "H002": [12990, 15],
        "H003": [149990, 3],
        "H004": [199990, 0],
        "H005": [34990, 6],
        "H006": [79990, 4],
    }

    opcionActual = 0
    while opcionActual != 6:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de herramientas por rango de precio")
        print("3. Actualizar precio de herramienta")
        print("4. Agregar herramienta")
        print("5. Eliminar herramienta")
        print("6. Salir")
        print("=====================================")

        opcionActual = leer_opcion()

        if opcionActual == 1:
            categoriaConsulta = input("Ingrese categoría a consultar: ")
            unidades_categoria(herramientas, bodega, categoriaConsulta)

        elif opcionActual == 2:
            precioMinimo = -1
            precioMaximo = -1
            while precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                try:
                    precioMinimo = int(input("Ingrese precio mínimo: "))
                    precioMaximo = int(input("Ingrese precio máximo: "))
                    if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo)

        elif opcionActual == 3:
            repetirActualizacion = "s"
            while repetirActualizacion.strip().lower() == "s":
                codigoConsulta = input("Ingrese código de la herramienta: ").strip().upper()
                nuevoPrecio = 0
                while nuevoPrecio <= 0:
                    try:
                        nuevoPrecio = int(input("Ingrese nuevo precio: "))
                        if nuevoPrecio <= 0:
                            print("El precio debe ser un entero mayor que cero")
                    except ValueError:
                        print("Debe ingresar valores enteros")

                actualizado = actualizar_precio(bodega, codigoConsulta, nuevoPrecio)
                if actualizado:
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                repetirActualizacion = input("¿Desea actualizar otro precio (s/n)?: ")

        elif opcionActual == 4:
            codigoNuevo = input("Ingrese código de la herramienta: ").strip().upper()
            nombreNuevo = input("Ingrese nombre: ")
            categoriaNueva = input("Ingrese categoría: ")
            subcategoriaNueva = input("Ingrese subcategoría: ")
            marcaNueva = input("Ingrese marca: ")
            paisNuevo = input("Ingrese país de origen: ")
            electricaTexto = input("¿Es eléctrica? (s/n): ")
            precioTexto = input("Ingrese precio: ")
            unidadesTexto = input("Ingrese unidades: ")

            try:
                precioNuevo = int(precioTexto)
                unidadesNuevas = int(unidadesTexto)
            except ValueError:
                print("Debe ingresar valores enteros para precio y unidades")
                opcionActual = 0
                continue

            validacionesOk = (
                validar_codigo(codigoNuevo)
                and validar_nombre(nombreNuevo)
                and validar_categoria(categoriaNueva)
                and validar_subcategoria(subcategoriaNueva)
                and validar_marca(marcaNueva)
                and validar_pais_origen(paisNuevo)
                and validar_es_electrica(electricaTexto)
                and validar_precio(precioNuevo)
                and validar_unidades(unidadesNuevas)
            )

            if not validacionesOk:
                print("Datos inválidos, no se registró la herramienta")
            else:
                esElectricaBool = electricaTexto.strip().lower() == "s"
                agregada = agregar_herramienta(
                    herramientas,
                    bodega,
                    codigoNuevo,
                    nombreNuevo,
                    categoriaNueva,
                    subcategoriaNueva,
                    marcaNueva,
                    paisNuevo,
                    esElectricaBool,
                    precioNuevo,
                    unidadesNuevas,
                )
                if agregada:
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")

        elif opcionActual == 5:
            codigoEliminar = input("Ingrese código de la herramienta: ").strip().upper()
            eliminada = eliminar_herramienta(herramientas, bodega, codigoEliminar)
            if eliminada:
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        elif opcionActual == 6:
            print("Programa finalizado.")


if __name__ == "__main__":
    main()