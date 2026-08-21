"""Presion. Unidad base: pascal (Pa)."""

from .base import convertir_por_factores

FACTORES_PRESION = {
    "Pa": 1,
    "kPa": 1000,
    "atm": 101325,
    "mmHg": 133.322,
    "psi": 6894.76,
    "bar": 100000,
}


def convertir_presion(valor, unidad_origen, unidad_destino):
    """Convierte una presion entre Pa, kPa, atm, mmHg, psi y bar."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_PRESION, "presion"
    )
