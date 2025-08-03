import datetime

# Variables globales
horaActual = datetime.datetime.now().strftime("%H:%M")
espaciosDisponibles = 10
estacionamiento = []
historial = []

# Para ingresar un vehículo
def ingresarVehiculo():
    if espaciosDisponibles > 0:
        ingresarInfoVehiculo()
    else:
        print("PARQUEADERO LLENO. No se pueden ingresar más vehículos, debe retirar uno primero.")

# Para añadirlo a la lista de estacionamiento
def ingresarVehiculoEstacionamiento(vehiculo):
    estacionamiento.append(vehiculo)

# Para tomar la información del vehículo
def ingresarInfoVehiculo():
    global espaciosDisponibles
    placa = input("Ingrese la placa del vehículo: ").strip().upper() # Convertimos a mayus y eliminamos espacios
    # Validacimos la cantidad de caracteres en la placa
    if len(placa) != 6:
        print("La placa debe tener 6 carácteres")
        return

    # Validación de la placa
    for vehiculo in estacionamiento:
        if vehiculo['placa'] == placa:
            print("El vehículo ya está ingresado en el parqueadero.")
            return

    # Verificar si el tipo de vehículo es válido
    tipoVehiculo = input("Ingrese el tipo de vehículo (carro/moto): ").strip()
    if tipoVehiculo.lower() != 'carro' and tipoVehiculo.lower() != 'moto':
        print("Tipo de vehículo no válido. Debe ser 'carro' o 'moto'.")
        return
    horaEntrada = horaActual
    horaSalida = "No ha salido"

    vehiculo = {
        'placa': (placa),
        'tipo': (tipoVehiculo),
        'horaEntrada': horaEntrada,
        'horaSalida': horaSalida
    }

    ingresarVehiculoEstacionamiento(vehiculo)
    espaciosDisponibles -= 1
    print(f"Vehículo ingresado. Espacios disponibles restantes: {espaciosDisponibles}")


# Para retirar un vehículo del estacionamiento
def retirarVehiculo():
    global espaciosDisponibles
    placa = input("Ingrese la placa del vehículo que sale: ").strip().upper()
    for vehiculo in estacionamiento:
        if vehiculo['placa'] == placa:
            vehiculo['horaSalida'] = horaActual
            historial.append(vehiculo.copy())
            estacionamiento.remove(vehiculo)
            espaciosDisponibles += 1
            print(f"Tarifa a pagar por el vehículo {placa}: {calcularTarifa(vehiculo)}")
            print(f"Vehículo {placa} retirado exitosamente. Espacios disponibles restantes: {espaciosDisponibles}")
            return
    else:
        print("El vehiculo con la placa proporcionada no se encuentra en el parqueadero.")

# Para mostrar los vehículos estacionados
def mostrarVehiculosEstacionados():
    if len(estacionamiento) > 0:
        print("Vehículos estacionados:", len(estacionamiento))
        for vehiculo in estacionamiento:
            print(f"Placa: {vehiculo['placa']}, Tipo: {vehiculo['tipo']}, Hora de entrada: {vehiculo['horaEntrada']}, Hora de salida: {vehiculo['horaSalida']}")
    else:
        print("No hay vehículos estacionados en este momento.")

# Para calcular la tarifa de un vehículo dependiendo de su tipo y tiempo de estacionamiento
def calcularTarifa(vehiculo):
    horaEntrada = vehiculo['horaEntrada']
    horaSalida = vehiculo['horaSalida']
    tipoVehiculo = vehiculo['tipo']
    formato = "%H:%M"
    # Calcular la diferencia en horas (mínimo 1)
    entrada = datetime.datetime.strptime(horaEntrada, formato)
    salida = datetime.datetime.strptime(horaSalida, formato)
    horas = (salida - entrada).seconds // 3600
    if (salida - entrada).seconds % 3600 > 0:
        horas += 1
    if horas < 1:
        horas = 1
    if tipoVehiculo.lower() == 'carro':
        valorTarifa = 2000 * horas
    elif tipoVehiculo.lower() == 'moto':
        valorTarifa = 500 * horas
    else:
        valorTarifa = 0
    return valorTarifa

def generarInforme():
    print("\n--- INFORME DE ACTIVIDADES DEL PARQUEADERO ---")
    if len(estacionamiento) == 0 and len(historial) == 0:
        print("No hay vehículos registrados.")
        return
    print("Vehículos actualmente estacionados:")
    for vehiculo in estacionamiento:
        placa = vehiculo['placa']
        tipo = vehiculo['tipo']
        horaEntrada = vehiculo['horaEntrada']
        horaSalida = vehiculo['horaSalida']
        print(f"Placa: {placa}, Tipo: {tipo}, Entrada: {horaEntrada}, Salida: {horaSalida}, Horas: --, Tarifa: --")
    print("\nVehículos retirados:")
    for vehiculo in historial:
        placa = vehiculo['placa']
        tipo = vehiculo['tipo']
        horaEntrada = vehiculo['horaEntrada']
        horaSalida = vehiculo['horaSalida']
        tarifa = calcularTarifa(vehiculo)
        print(f"Placa: {placa}, Tipo: {tipo}, Entrada: {horaEntrada}, Salida: {horaSalida}, Tarifa: ${tarifa}")
    print("--- FIN DEL INFORME ---\n")

# Funcion para mostrar el menu
def mostrarMenu():
    while True:
        print("\n--- MENÚ DEL PARQUEADERO ---")
        print("Bienvenido al Parqueadero del CESDE")
        print("1. Ingresar vehículo")
        print("2. Retirar vehículo")
        print("3. Consultar vehículos estacionados")
        print("4. Generar informe de vehículos")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            print("Ingresar vehículo")
            ingresarVehiculo()
        elif opcion == '2':
            print("Retirar vehículo")
            retirarVehiculo()
        elif opcion == '3':
            print("Consultar vehículos")
            mostrarVehiculosEstacionados()
        elif opcion == '4':
            generarInforme()
        elif opcion == '5':
            generarInforme()
        elif opcion == '6':
            print("Saliendo del parqueadero. ¡Hasta luego!\n")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

# LLamamos a la funcion para empezar el programa
mostrarMenu()
