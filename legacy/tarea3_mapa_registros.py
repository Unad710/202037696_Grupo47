# Tarea 3 - Lenguajes Interpretados (202037696) - Escenario 5
# Consulta segura del mapa de registros del controlador Phocos MPPT
mppt_phocos = {
    "0x10": {"register_name": "PV_ARRAY_VOLTAGE", "hardware_source": "PV_ARRAY",
             "max_safe_value": 150.0, "unit": "V", "system_flag": True},
    "0x11": {"register_name": "BATTERY_CHARGE_CURRENT", "hardware_source": "BATTERY",
             "max_safe_value": 60.0, "unit": "A", "system_flag": True},
    "0x15": {"register_name": "LOAD_RELAY_STATE", "hardware_source": "LOAD_RELAY",
             "max_safe_value": 20.0, "unit": "A", "system_flag": False},
}
ORDEN = ("register_name", "hardware_source", "max_safe_value", "unit", "system_flag")
MAX_CONSULTAS = 5 # control numérico del ciclo principal
MAX_BUSQUEDA = 16 # límite de iteraciones al buscar por nombre


def normalizar(texto): # acepta 0x10, 0X10 o 10h
    t = texto.strip().upper().replace("H", "")
    t = t[2:] if t.startswith("0X") else t
    try:
        return f"0x{int(t, 16):02X}"
    except ValueError:
        return None


def buscar_por_nombre(nombre): # búsqueda con tope de iteraciones
    for i, (direccion, reg) in enumerate(mppt_phocos.items()):
        if i >= MAX_BUSQUEDA:
            break
        if nombre in (reg.get("register_name"), reg.get("hardware_source")):
            return direccion
    return None


def mostrar(direccion):
    registro = mppt_phocos.get(direccion) # acceso seguro
    print(f"\n Registro {direccion}")
    for campo in ORDEN:
        print(f" {campo:<16}: {registro.get(campo, 'N/D')}")
