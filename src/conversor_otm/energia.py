"""Energia. Unidad base: joule (J)."""

from .base import convertir_por_factores

FACTORES_ENERGIA = {
    "J": 1,
    "kJ": 1000,
    "cal": 4.184,
    "kcal": 4184,
    "BTU": 1055.06,
}


def convertir_energia(valor, unidad_origen, unidad_destino):
    """Convierte una energia entre J, kJ, cal, kcal y BTU."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_ENERGIA, "energia"
    )
