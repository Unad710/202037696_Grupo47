"""Comparación del tiempo de CPU antes y después de optimizar.

Procesa N lecturas simuladas del banco de baterías. En cada lectura se
clasifica el voltaje, se genera el mensaje para el operario y se consulta
el límite de corriente del registro BATTERY del controlador MPPT.

- Versión base: integra el código tal como venía de las Tareas 2 y 3
  (print en cada lectura y búsqueda lineal del registro por nombre).
- Versión optimizada: mensajes acumulados en una lista y escritos una sola
  vez, índice inverso O(1) para el registro y variables locales.

Uso:
    python src/benchmark_cpu.py
"""

import io
import platform
import random
import statistics
import sys
import time

from planta_solar.control_baterias import clasificar_voltaje, MENSAJES
from planta_solar.mapa_registros import (MAPA_MPPT, buscar_por_nombre,
                                         buscar_por_nombre_lineal)

N_LECTURAS = 100_000
REPETICIONES = 5
SEMILLA = 2026


def generar_lecturas(cantidad, semilla=SEMILLA):
    """Genera voltajes y corrientes simuladas reproducibles."""
    rng = random.Random(semilla)
    return [(rng.uniform(18.0, 31.0), rng.uniform(0.0, 65.0))
            for _ in range(cantidad)]


def version_base(lecturas, salida):
    """Procesamiento original: print por lectura y búsqueda lineal."""
    alertas = 0
    for voltios, corriente in lecturas:
        if voltios > 30:
            estado = "CRITICO"
        elif voltios < 21:
            estado = "BAJO"
        elif voltios >= 21 and voltios <= 27.5:
            estado = "FLOTACION"
        else:
            estado = "SATURADO"
        direccion = buscar_por_nombre_lineal("BATTERY")
        limite = MAPA_MPPT.get(direccion).get("max_safe_value")
        if corriente > limite:
            alertas += 1
        print(f"Voltaje: {voltios:.1f} V | {MENSAJES[estado][0]}",
              file=salida)
    return alertas


def version_optimizada(lecturas, salida):
    """Procesamiento optimizado: buffer de salida e índice O(1)."""
    limite = MAPA_MPPT[buscar_por_nombre("BATTERY")]["max_safe_value"]
    clasificar = clasificar_voltaje
    cortos = {estado: textos[0] for estado, textos in MENSAJES.items()}
    lineas = []
    agregar = lineas.append
    alertas = 0
    for voltios, corriente in lecturas:
        if corriente > limite:
            alertas += 1
        agregar(f"Voltaje: {voltios:.1f} V | {cortos[clasificar(voltios)]}")
    salida.write("\n".join(lineas))
    return alertas


def medir(funcion, lecturas):
    """Mide el tiempo de CPU y el tiempo real de una función."""
    cpu, real = [], []
    resultado = None
    for _ in range(REPETICIONES):
        salida = io.StringIO()
        t_cpu, t_real = time.process_time(), time.perf_counter()
        resultado = funcion(lecturas, salida)
        cpu.append(time.process_time() - t_cpu)
        real.append(time.perf_counter() - t_real)
    return statistics.median(cpu), statistics.median(real), resultado


def main():
    """Ejecuta la comparación e imprime la tabla de resultados."""
    lecturas = generar_lecturas(N_LECTURAS)
    print(f"Python {platform.python_version()} | {platform.system()} | "
          f"{N_LECTURAS:,} lecturas | mediana de {REPETICIONES} corridas")
    cpu_b, real_b, alertas_b = medir(version_base, lecturas)
    cpu_o, real_o, alertas_o = medir(version_optimizada, lecturas)
    assert alertas_b == alertas_o, "Las versiones no coinciden"
    print(f"{'Versión':<12}{'CPU (s)':>10}{'Real (s)':>10}"
          f"{'µs/lectura':>12}")
    for nombre, cpu, real in (("Base", cpu_b, real_b),
                              ("Optimizada", cpu_o, real_o)):
        print(f"{nombre:<12}{cpu:>10.4f}{real:>10.4f}"
              f"{cpu / N_LECTURAS * 1e6:>12.3f}")
    print(f"Reducción de CPU: {(1 - cpu_o / cpu_b) * 100:.1f} % | "
          f"aceleración: {cpu_b / cpu_o:.2f}x | alertas: {alertas_o}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
