"""Flujo masico. Unidad base: kg/s."""

from .base import convertir_por_factores

FACTORES_FLUJO_MASICO = {
    "kg/s": 1,
    "kg/h": 0.000277778,
    "lb/h": 0.000125998,
}


def convertir_flujo_masico(valor, unidad_origen, unidad_destino):
    """Convierte un flujo masico entre kg/s, kg/h y lb/h."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_FLUJO_MASICO, "flujo_masico"
    )
