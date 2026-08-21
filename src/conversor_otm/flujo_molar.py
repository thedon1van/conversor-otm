"""Flujo molar. Unidad base: mol/s."""

from .base import convertir_por_factores

FACTORES_FLUJO_MOLAR = {
    "mol/s": 1,
    "kmol/h": 0.277778,
    "lbmol/h": 0.125998,
}


def convertir_flujo_molar(valor, unidad_origen, unidad_destino):
    """Convierte un flujo molar entre mol/s, kmol/h y lbmol/h."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_FLUJO_MOLAR, "flujo_molar"
    )
