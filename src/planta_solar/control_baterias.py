"""Lógica de control del banco de baterías de 24 V (Tarea 2, escenario 5).

Sensor de referencia: INA219 (Texas Instruments). Los umbrales de 27,5 V
y 30 V son los de la lógica académica del escenario; el rango físico de
medición del INA219 es de 0 V a 26 V.
"""

# Parámetros configurables en un solo lugar (diseño flexible, DUA)
CONFIGURACION = {
    "v_corte_bajo": 21.0,
    "v_flotacion_max": 27.5,
    "v_critico": 30.0,
    "max_lecturas": 20,
}

# Ajustes de la simulación en cada estado
PASO_RECUPERACION = 1.0
PASO_FLOTACION = 0.2
PASO_DISIPACION = -1.5

# Mensajes en dos niveles: corto (con código) y detallado
MENSAJES = {
    "CRITICO": ("[E3] PELIGRO: abrir circuito",
                "Sobretensión crítica: se abre el circuito y se detiene "
                "el monitoreo."),
    "BAJO": ("[E1] Bajo voltaje: cortar carga",
             "Bajo voltaje: se desconecta la carga no prioritaria."),
    "FLOTACION": ("[OK] Flotación segura",
                  "Operación segura: el banco permanece en flotación."),
    "SATURADO": ("[E2] Banco saturado: disipador",
                 "Banco saturado: se activa el disipador térmico."),
}


def clasificar_voltaje(voltios, config=None):
    """Devuelve el estado del banco según los umbrales configurados."""
    cfg = config or CONFIGURACION
    if voltios > cfg["v_critico"]:
        return "CRITICO"
    if voltios < cfg["v_corte_bajo"]:
        return "BAJO"
    if voltios <= cfg["v_flotacion_max"]:
        return "FLOTACION"
    return "SATURADO"


def simular_monitoreo(voltaje_inicial=20.0, config=None,
                      modo_detallado=False, mostrar=True):
    """Ejecuta el ciclo de monitoreo con un número máximo de lecturas.

    Retorna una lista de tuplas (lectura, voltios, estado).
    """
    cfg = config or CONFIGURACION
    pasos = {
        "BAJO": PASO_RECUPERACION,
        "FLOTACION": PASO_FLOTACION,
        "SATURADO": PASO_DISIPACION,
    }
    voltios = voltaje_inicial
    historial = []
    for lectura in range(1, cfg["max_lecturas"] + 1):
        estado = clasificar_voltaje(voltios, cfg)
        historial.append((lectura, round(voltios, 2), estado))
        if mostrar:
            texto = MENSAJES[estado][1 if modo_detallado else 0]
            print(f"Lectura {lectura:02d} | {voltios:5.1f} V | {texto}")
        if estado == "CRITICO":
            break
        voltios += pasos[estado]
    return historial
