"""Densidad. Unidad base: kg/m3."""

from .base import convertir_por_factores

FACTORES_DENSIDAD = {
    "kg/m3": 1,
    "g/cm3": 1000,
    "lb/ft3": 16.0185,
}


def convertir_densidad(valor, unidad_origen, unidad_destino):
    """Convierte una densidad entre kg/m3, g/cm3 y lb/ft3."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_DENSIDAD, "densidad"
    )
