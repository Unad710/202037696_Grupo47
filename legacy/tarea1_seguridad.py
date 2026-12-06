# Caso 5: Operadores lógicos y palabras reservadas
def validar_seguridad(compuerta_cerrada, motor_detenido):
    # Las dos condiciones deben cumplirse para autorizar el mantenimiento
    if compuerta_cerrada and motor_detenido:
        print("Condición segura: Sistema autorizado para mantenimiento.")
    else:
        print("Condición insegura: Sistema no autorizado para mantenimiento.")


# Prueba de funcionamiento
validar_seguridad(True, True)
