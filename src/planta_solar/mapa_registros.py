"""Mapa de registros del controlador Phocos MPPT (Tarea 3, escenario 5)."""

MAPA_MPPT = {
    "0x10": {
        "register_name": "PV_ARRAY_VOLTAGE",
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "unit": "V",
        "system_flag": True,
    },
    "0x11": {
        "register_name": "BATTERY_CHARGE_CURRENT",
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "unit": "A",
        "system_flag": True,
    },
    "0x15": {
        "register_name": "LOAD_RELAY_STATE",
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "unit": "A",
        "system_flag": False,
    },
}

CAMPOS_REGISTRO = (
    "register_name",
    "hardware_source",
    "max_safe_value",
    "unit",
    "system_flag",
)
MAX_BUSQUEDA = 16  # límite de iteraciones de la búsqueda lineal

# Índice inverso nombre -> dirección: búsqueda O(1) (optimización CPU)
INDICE_NOMBRES = {}
for _direccion, _registro in MAPA_MPPT.items():
    INDICE_NOMBRES[_registro["register_name"]] = _direccion
    INDICE_NOMBRES[_registro["hardware_source"]] = _direccion


def normalizar_direccion(texto):
    """Convierte 0x10, 0X10 o 10h al formato de clave '0x10'."""
    limpio = texto.strip().upper().replace("H", "")
    if limpio.startswith("0X"):
        limpio = limpio[2:]
    try:
        return f"0x{int(limpio, 16):02X}"
    except ValueError:
        return None


def buscar_por_nombre_lineal(nombre):
    """Búsqueda original de la Tarea 3: recorre el mapa con tope."""
    for indice, (direccion, registro) in enumerate(MAPA_MPPT.items()):
        if indice >= MAX_BUSQUEDA:
            break
        nombres = (registro.get("register_name"),
                   registro.get("hardware_source"))
        if nombre in nombres:
            return direccion
    return None


def buscar_por_nombre(nombre):
    """Búsqueda optimizada con el índice inverso."""
    return INDICE_NOMBRES.get(nombre.strip().upper())


def resolver_registro(entrada):
    """Acepta dirección hexadecimal o nombre y devuelve la dirección."""
    direccion = normalizar_direccion(entrada)
    if direccion in MAPA_MPPT:
        return direccion
    return buscar_por_nombre(entrada)


def leer_registro(entrada):
    """Devuelve el sub-diccionario del registro o None si no existe."""
    direccion = resolver_registro(entrada)
    if direccion is None:
        return None
    return MAPA_MPPT.get(direccion)


def dentro_de_limite(entrada, valor):
    """Indica si un valor medido respeta el límite seguro del registro."""
    registro = leer_registro(entrada)
    if registro is None:
        raise KeyError(f"Registro inexistente: {entrada}")
    return valor <= registro["max_safe_value"]
