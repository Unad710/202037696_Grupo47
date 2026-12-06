"""Programa principal del sistema integrado de la planta solar.

Uso:
    python src/main.py
    python src/main.py --detallado
"""

import sys

from planta_solar.control_baterias import simular_monitoreo
from planta_solar.mapa_registros import (CAMPOS_REGISTRO, MAPA_MPPT,
                                         dentro_de_limite, leer_registro)
from planta_solar.seguridad import mensaje_seguridad, validar_seguridad


def mostrar_registro(entrada):
    """Imprime los campos de un registro del controlador MPPT."""
    registro = leer_registro(entrada)
    if registro is None:
        print(f"  [ERROR] '{entrada}' no existe. Válidos: {list(MAPA_MPPT)}")
        return
    for campo in CAMPOS_REGISTRO:
        print(f"  {campo:<16}: {registro.get(campo, 'N/D')}")


def main(modo_detallado=False):
    """Ejecuta la secuencia integrada de supervisión."""
    print("=== 1. Seguridad para mantenimiento ===")
    autorizado = validar_seguridad(compuerta_cerrada=True,
                                   motor_detenido=True)
    print(mensaje_seguridad(autorizado))

    print("\n=== 2. Registros del controlador Phocos MPPT ===")
    for entrada in ("0x10", "battery", "15h"):
        print(f"Consulta: {entrada}")
        mostrar_registro(entrada)

    print("\n=== 3. Monitoreo del banco de baterías (INA219) ===")
    historial = simular_monitoreo(20.0, modo_detallado=modo_detallado)

    print("\n=== 4. Verificación cruzada con el MPPT ===")
    corriente_carga = 42.5  # A, lectura simulada del controlador
    ok = dentro_de_limite("BATTERY_CHARGE_CURRENT", corriente_carga)
    print(f"Corriente de carga {corriente_carga} A dentro del límite: {ok}")
    print(f"\nLecturas procesadas: {len(historial)}. Fin del programa.")


if __name__ == "__main__":
    main(modo_detallado="--detallado" in sys.argv)
