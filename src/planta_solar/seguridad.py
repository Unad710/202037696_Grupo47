"""Módulo de seguridad para mantenimiento (Tarea 1, caso 5)."""


def validar_seguridad(compuerta_cerrada, motor_detenido):
    """Autoriza el mantenimiento solo si ambas condiciones se cumplen.

    Retorna True o False en lugar de imprimir, para que otros módulos
    puedan usar la decisión.
    """
    return bool(compuerta_cerrada and motor_detenido)


def mensaje_seguridad(autorizado):
    """Devuelve el mensaje para el operario según la autorización."""
    if autorizado:
        return "Condición segura: sistema autorizado para mantenimiento."
    return "Condición insegura: sistema NO autorizado para mantenimiento."
