"""Masa. Unidad base: kilogramo (kg)."""

from .base import convertir_por_factores

FACTORES_MASA = {
    "kg": 1,
    "g": 0.001,
    "lb": 0.453592,
    "ton": 1000,
}


def convertir_masa(valor, unidad_origen, unidad_destino):
    """Convierte una masa entre kg, g, lb y ton (tonelada metrica)."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_MASA, "masa"
    )
