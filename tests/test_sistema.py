"""Pruebas básicas del sistema integrado (pytest o python)."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from planta_solar.control_baterias import (  # noqa: E402
    clasificar_voltaje, simular_monitoreo)
from planta_solar.mapa_registros import (  # noqa: E402
    buscar_por_nombre, buscar_por_nombre_lineal, dentro_de_limite,
    normalizar_direccion)
from planta_solar.seguridad import validar_seguridad  # noqa: E402


def test_seguridad():
    assert validar_seguridad(True, True)
    assert not validar_seguridad(True, False)


def test_clasificacion_umbrales():
    assert clasificar_voltaje(20.9) == "BAJO"
    assert clasificar_voltaje(21.0) == "FLOTACION"
    assert clasificar_voltaje(27.5) == "FLOTACION"
    assert clasificar_voltaje(27.6) == "SATURADO"
    assert clasificar_voltaje(30.1) == "CRITICO"


def test_monitoreo_limitado():
    historial = simular_monitoreo(20.0, mostrar=False)
    assert len(historial) == 20


def test_registros():
    assert normalizar_direccion("15h") == "0x15"
    assert normalizar_direccion("zz") is None
    for nombre in ("BATTERY", "PV_ARRAY_VOLTAGE", "LOAD_RELAY"):
        assert buscar_por_nombre(nombre) == buscar_por_nombre_lineal(nombre)
    assert dentro_de_limite("0x11", 59.9)
    assert not dentro_de_limite("0x11", 60.1)


if __name__ == "__main__":
    for nombre, prueba in list(globals().items()):
        if nombre.startswith("test_"):
            prueba()
            print(f"OK {nombre}")
