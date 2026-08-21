"""Viscosidad dinamica. Unidad base: Pa*s (clave "Pa.s")."""

from .base import convertir_por_factores

FACTORES_VISCOSIDAD_DINAMICA = {
    "Pa.s": 1,
    "cP": 0.001,
}


def convertir_viscosidad(valor, unidad_origen, unidad_destino):
    """Convierte una viscosidad dinamica entre Pa.s y cP (centipoise)."""
    return convertir_por_factores(
        valor,
        unidad_origen,
        unidad_destino,
        FACTORES_VISCOSIDAD_DINAMICA,
        "viscosidad",
    )
