"""Longitud. Unidad base: metro (m)."""

from .base import convertir_por_factores

FACTORES_LONGITUD = {
    "m": 1,
    "cm": 0.01,
    "mm": 0.001,
    "ft": 0.3048,
    "in": 0.0254,
}


def convertir_longitud(valor, unidad_origen, unidad_destino):
    """Convierte una longitud entre m, cm, mm, ft e in."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_LONGITUD, "longitud"
    )
