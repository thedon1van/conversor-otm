"""Motor comun de conversion por factores.

Casi todas las categorias funcionan igual: se elige una unidad BASE y el
diccionario guarda cuantas unidades base vale 1 unidad de cada clave.
Convertir es entonces siempre el mismo par de pasos:

    1. pasar el valor a la unidad base   -> valor * factor[origen]
    2. pasar de la base al destino       -> resultado / factor[destino]

Este modulo concentra ese patron (y la validacion) para que los 12 modulos
de factores no lo repitan.
"""

from .errores import UnidadDesconocida, ValorInvalido

# Categorias donde un valor negativo no tiene sentido fisico: no existe una
# masa de -3 kg ni un area negativa. La temperatura y la concentracion se
# validan aparte, con sus propias reglas.
_MAGNITUDES_NO_NEGATIVAS = frozenset(
    {
        "longitud",
        "masa",
        "densidad",
        "flujo_masico",
        "flujo_molar",
        "potencia",
        "viscosidad",
        "area",
        "volumen",
        "humedad",
    }
)


def validar_valor(valor, categoria):
    """Comprueba que `valor` sea un numero real utilizable y lo devuelve como float.

    Rechaza texto, booleanos (en Python `True` es un int y se colaria como 1),
    infinitos y NaN. Tambien rechaza negativos en las magnitudes donde no
    tienen sentido fisico.
    """
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValorInvalido(
            f"El valor a convertir debe ser un numero, se recibio "
            f"{type(valor).__name__} ({valor!r})."
        )

    valor = float(valor)

    if valor != valor:  # NaN es el unico valor distinto de si mismo
        raise ValorInvalido("El valor a convertir no puede ser NaN.")
    if valor in (float("inf"), float("-inf")):
        raise ValorInvalido("El valor a convertir no puede ser infinito.")

    if categoria in _MAGNITUDES_NO_NEGATIVAS and valor < 0:
        raise ValorInvalido(
            f"Un valor de {categoria} no puede ser negativo (se recibio {valor})."
        )

    return valor


def validar_unidad(unidad, categoria, factores):
    """Comprueba que `unidad` exista en el diccionario de esa categoria."""
    if unidad not in factores:
        raise UnidadDesconocida(unidad, categoria, factores)
    return unidad


def convertir_por_factores(valor, unidad_origen, unidad_destino, factores, categoria):
    """Convierte pivotando por la unidad base de la categoria."""
    valor = validar_valor(valor, categoria)
    validar_unidad(unidad_origen, categoria, factores)
    validar_unidad(unidad_destino, categoria, factores)

    valor_en_base = valor * factores[unidad_origen]
    return valor_en_base / factores[unidad_destino]
