"""Conversor de unidades para Operaciones de Transferencia de Masa (OTM).

Uso rapido como libreria:

    >>> from conversor_otm import convertir
    >>> round(convertir("temperatura", 100, "C", "F"), 1)
    212.0

Tambien se puede importar la funcion de una categoria concreta:

    >>> from conversor_otm import convertir_presion
    >>> round(convertir_presion(1, "atm", "kPa"), 3)
    101.325
"""

from .area import convertir_area
from .concentracion import convertir_concentracion
from .densidad import convertir_densidad
from .energia import convertir_energia
from .errores import (
    CategoriaDesconocida,
    DatoFaltante,
    ErrorConversion,
    UnidadDesconocida,
    ValorInvalido,
)
from .flujo_masico import convertir_flujo_masico
from .flujo_molar import convertir_flujo_molar
from .humedad import convertir_humedad
from .longitud import convertir_longitud
from .masa import convertir_masa
from .potencia import convertir_potencia
from .presion import convertir_presion
from .registro import CATEGORIAS, convertir, listar_categorias, obtener_categoria
from .temperatura import convertir_temperatura
from .viscosidad import convertir_viscosidad
from .volumen import convertir_volumen

__version__ = "1.0.0"

__all__ = [
    "__version__",
    # punto de entrada general
    "convertir",
    "CATEGORIAS",
    "listar_categorias",
    "obtener_categoria",
    # errores
    "ErrorConversion",
    "CategoriaDesconocida",
    "UnidadDesconocida",
    "ValorInvalido",
    "DatoFaltante",
    # una funcion por categoria
    "convertir_longitud",
    "convertir_masa",
    "convertir_temperatura",
    "convertir_presion",
    "convertir_densidad",
    "convertir_flujo_masico",
    "convertir_flujo_molar",
    "convertir_energia",
    "convertir_potencia",
    "convertir_viscosidad",
    "convertir_area",
    "convertir_volumen",
    "convertir_concentracion",
    "convertir_humedad",
]
