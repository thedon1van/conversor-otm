"""Potencia. Unidad base: watt (W)."""

from .base import convertir_por_factores

# HP = caballo de fuerza mecanico/imperial (hay otras variantes de HP con
# valores ligeramente distintos; esta es la mas comun en ingenieria).
FACTORES_POTENCIA = {
    "W": 1,
    "kW": 1000,
    "HP": 745.7,
}


def convertir_potencia(valor, unidad_origen, unidad_destino):
    """Convierte una potencia entre W, kW y HP."""
    return convertir_por_factores(
        valor, unidad_origen, unidad_destino, FACTORES_POTENCIA, "potencia"
    )
