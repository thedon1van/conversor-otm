"""Temperatura. Caso especial: NO es una conversion por factor fijo.

Las escalas de temperatura no solo se multiplican, tambien se desplazan
(0 C no es 0 F). Por eso, en vez de un diccionario de factores, se usan dos
diccionarios de FUNCIONES: uno para entrar a Kelvin y otro para salir de
Kelvin. Kelvin hace de "unidad base", igual que el metro en longitud, pero
el pivote se hace con formulas en lugar de multiplicaciones.

Asi solo hacen falta 2 funciones por escala en vez de una para cada par.
"""

from .base import validar_valor, validar_unidad
from .errores import ValorInvalido

CERO_ABSOLUTO_K = 0.0


def celsius_a_kelvin(valor):
    return valor + 273.15


def fahrenheit_a_kelvin(valor):
    return (valor - 32) * (5 / 9) + 273.15


def kelvin_a_celsius(valor):
    return valor - 273.15


def kelvin_a_fahrenheit(valor):
    return (valor - 273.15) * (9 / 5) + 32


def kelvin_a_kelvin(valor):
    """Identidad: hace falta para que K funcione igual que las demas escalas."""
    return valor


A_KELVIN = {
    "C": celsius_a_kelvin,
    "F": fahrenheit_a_kelvin,
    "K": kelvin_a_kelvin,
}

DE_KELVIN = {
    "C": kelvin_a_celsius,
    "F": kelvin_a_fahrenheit,
    "K": kelvin_a_kelvin,
}


def convertir_temperatura(valor, unidad_origen, unidad_destino):
    """Convierte una temperatura entre C, F y K pivotando por Kelvin.

    Rechaza temperaturas por debajo del cero absoluto (0 K), que no existen
    fisicamente.
    """
    valor = validar_valor(valor, "temperatura")
    validar_unidad(unidad_origen, "temperatura", A_KELVIN)
    validar_unidad(unidad_destino, "temperatura", DE_KELVIN)

    # Paso 1: de la escala de origen a Kelvin.
    valor_en_kelvin = A_KELVIN[unidad_origen](valor)

    if valor_en_kelvin < CERO_ABSOLUTO_K:
        raise ValorInvalido(
            f"{valor} {unidad_origen} equivale a {valor_en_kelvin:.2f} K, que "
            f"esta por debajo del cero absoluto (0 K)."
        )

    # Paso 2: de Kelvin a la escala de destino.
    return DE_KELVIN[unidad_destino](valor_en_kelvin)
