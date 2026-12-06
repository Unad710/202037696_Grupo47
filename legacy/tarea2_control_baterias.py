# ESCENARIO 5: Gestión de Voltaje en Banco de Baterías
# Sensor INA219

# Inicialización de variables
voltios = 20.0
chequeo_baterias = True

# Control del número máximo de lecturas
lecturas = 0
max_lecturas = 20

# Ciclo de monitoreo
while chequeo_baterias and lecturas < max_lecturas:

    lecturas += 1

    print(f"\nLectura #{lecturas}")
    print(f"Voltaje actual: {voltios:.1f} V")

    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0

    elif voltios >= 21 and voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2

    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5

print("\nMonitoreo finalizado.")
