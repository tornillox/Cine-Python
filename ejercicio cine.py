clientes = []
reservas = []
def crearCliente():

    print("ingrese nombre")
    nombre = input()

    print("ingrese rut")
    rut = input()
    existe = False

    for cliente in clientes:
        if cliente["rut"] == rut:
            existe = True

    if existe == True:
        print("el rut ya existe")
    else:

        print("ingrese telefono")
        telefono = input()

        print("ingrese gmail")
        gmail = input()

        print("ingrese vigencia S/N")
        vigencia = input()

        cliente = {
            "nombre": nombre,
            "rut": rut,
            "telefono": telefono,
            "gmail": gmail,
            "vigencia": vigencia
        }

        clientes.append(cliente)

        print("cliente agregado correctamente")
def listarClientes():

    if len(clientes) == 0:
        print("no existen clientes")

    else:

        for cliente in clientes:

            print("Nombre:", cliente["nombre"])
            print("Rut:", cliente["rut"])
            print("Telefono:", cliente["telefono"])
            print("gmail:", cliente["gmail"])
            print("Vigencia:", cliente["vigencia"])
def modificarCliente():

    print("ingrese rut a buscar")
    rutBuscar = input()

    encontrado = False

    for cliente in clientes:

        if cliente["rut"] == rutBuscar:

            encontrado = True

            print("ingrese nuevo nombre")
            cliente["nombre"] = input()

            print("ingrese nuevo telefono")
            cliente["telefono"] = input()

            print("ingrese nuevo gmail")
            cliente["gmail"] = input()

            print("ingrese nueva vigencia")
            cliente["vigencia"] = input()

            print("Cliente modificado")

    if encontrado == False:
        print("cliente no encontrado")
def eliminarCliente():

    print("ingrese rut")
    rutEliminar = input()

    encontrado = False

    for cliente in clientes:

        if cliente["rut"] == rutEliminar:

            clientes.remove(cliente)
            encontrado = True

            for reserva in reservas:
                if reserva["rut"] == rutEliminar:
                    reservas.remove(reserva)

            print("cliente eliminado")

    if encontrado == False:
        print("cliente no encontrado")
def dibujarCine():

    cine = []

    numero = 1

    for i in range(5):

        fila = []

        for j in range(8):

            ocupado = False

            for reserva in reservas:

                if numero in reserva["asientos"]:
                    ocupado = True

            if ocupado == True:
                fila.append("XX")
            else:
                fila.append(numero)

            numero = numero + 1

        cine.append(fila)

    print("pantalla")

    for fila in cine:
        print(fila)
def reservarAsiento():

    print("ingrese rut")
    rut = input()

    clienteExiste = False
    clienteVigente = False

    for cliente in clientes:

        if cliente["rut"] == rut:

            clienteExiste = True

            if cliente["vigencia"] == "S":
                clienteVigente = True

    if clienteExiste == False:
        print("cliente no existe")

    else:

        if clienteVigente == False:
            print("cliente no vigente")

        else:

            print("ingrese cantidad de asientos")
            cantidad = int(input())

            asientos = []

            for i in range(cantidad):

                print("ingrese asiento")
                asiento = int(input())

                ocupado = False
                for reserva in reservas:

                    if asiento in reserva["asientos"]:
                        ocupado = True
                if asiento < 1 or asiento > 40:
                    print("asiento no existe")

                else:

                    if ocupado == True:
                        print("asiento ocupado")

                    else:
                        asientos.append(asiento)

            reserva = {
                "rut": rut,
                "asientos": asientos
            }

            reservas.append(reserva)

            print("reserva realizada")
def modificarReserva():

    print("ingrese rut")
    rut = input()

    encontrada = False

    for reserva in reservas:

        if reserva["rut"] == rut:

            encontrada = True

            print("reserva actual")
            print(reserva["asientos"])

            print("ingrese nueva cantidad de asientos")
            cantidad = int(input())

            nuevosAsientos = []

            for i in range(cantidad):

                print("ingrese asiento")
                asiento = int(input())

                ocupado = False

                for otraReserva in reservas:

                    if otraReserva["rut"] != rut:

                        if asiento in otraReserva["asientos"]:
                            ocupado = True

                if asiento < 1 or asiento > 40:
                    print("asiento no existe")

                else:

                    if ocupado == True:
                        print("asiento ocupado")

                    else:
                        nuevosAsientos.append(asiento)

            reserva["asientos"] = nuevosAsientos

            print("reserva modificada")

    if encontrada == False:
        print("reserva no encotrada")
def eliminarReserva():

    print("ingrese rut")
    rut = input()

    encontrada = False

    for reserva in reservas:

        if reserva["rut"] == rut:

            reservas.remove(reserva)

            encontrada = True

            print("reserva eliminada")

    if encontrada == False:
        print("reserva no encontrada")
def listarReservas():

    if len(reservas) == 0:
        print("no existen reservas")

    else:

        for reserva in reservas:

            nombreCliente = ""

            for cliente in clientes:

                if cliente["rut"] == reserva["rut"]:
                    nombreCliente = cliente["nombre"]
            print("Rut:", reserva["rut"])
            print("Nombre:", nombreCliente)
            print("Asientos:", reserva["asientos"])
opcion = 0

while opcion != 10:

    print(" sistema reserva de cine")
    print("1 crear cliente")
    print("2 listar clientes")
    print("3 modificar cliente")
    print("4 eliminar cliente")
    print("5 reservar asientos")
    print("6 modificar reserva")
    print("7 eliminar reserva")
    print("8 listar reservas")
    print("9 imprimir sala")
    print("10 salir")

    opcion = int(input())

    if opcion == 1:
        crearCliente()

    elif opcion == 2:
        listarClientes()

    elif opcion == 3:
        modificarCliente()

    elif opcion == 4:
        eliminarCliente()

    elif opcion == 5:
        reservarAsiento()

    elif opcion == 6:
        modificarReserva()

    elif opcion == 7:
        eliminarReserva()

    elif opcion == 8:
        listarReservas()

    elif opcion == 9:
        dibujarCine()

    elif opcion == 10:
        print("programa terminado")

    else:
        print("opcion incorrecta")