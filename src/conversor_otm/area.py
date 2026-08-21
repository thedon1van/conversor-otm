"""Area. Unidad base: m2."""

from .base import convertir_por_factores

FACTORES_AREA = {
    "m2": 1,
    "cm2": 0.0001,
    "ft2": 0.092903,
}


def convertir_area(valor, unidad_origen, unidad_destino):
    """Convierte un area entre m2, cm2 y ft2."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_AREA, "area"
    )
