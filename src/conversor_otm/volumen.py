"""Volumen. Unidad base: m3."""

from .base import convertir_por_factores

# gal = galon estadounidense (el imperial britanico vale 0.00454609 m3).
FACTORES_VOLUMEN = {
    "m3": 1,
    "L": 0.001,
    "ft3": 0.0283168,
    "gal": 0.00378541,
}


def convertir_volumen(valor, unidad_origen, unidad_destino):
    """Convierte un volumen entre m3, L, ft3 y gal (US)."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_VOLUMEN, "volumen"
    )
