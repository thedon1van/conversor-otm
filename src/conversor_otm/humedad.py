"""Humedad absoluta. Unidad base: kg de agua / kg de aire seco (clave "kg/kg").

Ojo: es humedad ABSOLUTA (razon de masas), no humedad relativa en %. La
humedad relativa depende de la temperatura y de la presion de saturacion,
asi que no es una conversion de unidades y queda fuera de este conversor.
"""

from .base import convertir_por_factores

FACTORES_HUMEDAD = {
    "kg/kg": 1,
    "g/kg": 0.001,
}


def convertir_humedad(valor, unidad_origen, unidad_destino):
    """Convierte una humedad absoluta entre kg/kg y g/kg."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_HUMEDAD, "humedad"
    )
