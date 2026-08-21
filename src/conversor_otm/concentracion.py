"""Concentracion. Caso especial: el factor NO es universal.

Aqui no basta un diccionario fijo, porque el "factor" depende de la
sustancia:

  * mol/L y mol/m3 dependen de la MASA MOLAR M [g/mol]:
        C [kg/m3] = C [mol/L] * M [g/mol]
    (porque mol/L * g/mol = g/L, y 1 g/L = 1 kg/m3)

  * ppm depende de la DENSIDAD de la solucion. Aqui se usa ppm en base
    masa/masa (mg de soluto por kg de solucion), que es la convencion mas
    comun en ingenieria quimica:
        C [kg/m3] = ppm * 1e-6 * densidad_solucion [kg/m3]
    Por defecto se asume agua a 1000 kg/m3, que es la suposicion habitual
    en soluciones acuosas diluidas.

Unidad base interna: kg/m3.

Las unidades que SI son lineales entre si (kg/m3, g/L, mg/L, g/cm3) se
pueden convertir sin dar ningun dato extra.
"""

from .base import validar_valor, validar_unidad
from .errores import DatoFaltante, ValorInvalido

# Densidad supuesta de la solucion cuando el usuario no da una (agua).
DENSIDAD_AGUA_KG_M3 = 1000.0

# Unidades cuyo factor a kg/m3 es fijo, no dependen de la sustancia.
FACTORES_CONCENTRACION = {
    "kg/m3": 1,
    "g/L": 1,  # 1 g/L = 1 kg/m3 exactamente
    "mg/L": 0.001,
    "g/cm3": 1000,
}

# Unidades que necesitan la masa molar para llegar a kg/m3.
UNIDADES_MOLARES = ("mol/L", "mol/m3")

# Unidades que necesitan la densidad de la solucion.
UNIDADES_PPM = ("ppm",)

UNIDADES_CONCENTRACION = (
    tuple(FACTORES_CONCENTRACION) + UNIDADES_MOLARES + UNIDADES_PPM
)


def _factor_a_kg_m3(unidad, masa_molar, densidad_solucion):
    """Devuelve cuantos kg/m3 vale 1 unidad de `unidad`, para esta sustancia."""
    if unidad in FACTORES_CONCENTRACION:
        return FACTORES_CONCENTRACION[unidad]

    if unidad in UNIDADES_MOLARES:
        if masa_molar is None:
            raise DatoFaltante(
                f"Convertir desde/hacia '{unidad}' necesita la masa molar de "
                f"la sustancia (en g/mol). Pasala con masa_molar=... "
                f"(en la linea de comandos: --masa-molar)."
            )
        if masa_molar <= 0:
            raise ValorInvalido(
                f"La masa molar debe ser mayor que cero (se recibio {masa_molar})."
            )
        # mol/L * g/mol = g/L = kg/m3 ; mol/m3 da g/m3, mil veces menor.
        return masa_molar if unidad == "mol/L" else masa_molar / 1000.0

    if unidad in UNIDADES_PPM:
        if densidad_solucion <= 0:
            raise ValorInvalido(
                f"La densidad de la solucion debe ser mayor que cero "
                f"(se recibio {densidad_solucion})."
            )
        return densidad_solucion * 1e-6

    # No deberia llegar aqui: validar_unidad ya filtro las unidades invalidas.
    raise ValorInvalido(f"Unidad de concentracion no soportada: '{unidad}'.")


def convertir_concentracion(
    valor,
    unidad_origen,
    unidad_destino,
    masa_molar=None,
    densidad_solucion=DENSIDAD_AGUA_KG_M3,
):
    """Convierte una concentracion pivotando por kg/m3.

    Parametros
    ----------
    masa_molar : float, opcional
        Masa molar de la sustancia en g/mol. Obligatoria si el origen o el
        destino es mol/L o mol/m3.
    densidad_solucion : float, opcional
        Densidad de la solucion en kg/m3, usada solo por ppm.
        Por defecto 1000 (agua).
    """
    valor = validar_valor(valor, "concentracion")
    validar_unidad(unidad_origen, "concentracion", UNIDADES_CONCENTRACION)
    validar_unidad(unidad_destino, "concentracion", UNIDADES_CONCENTRACION)

    if valor < 0:
        raise ValorInvalido(
            f"Una concentracion no puede ser negativa (se recibio {valor})."
        )

    factor_origen = _factor_a_kg_m3(unidad_origen, masa_molar, densidad_solucion)
    factor_destino = _factor_a_kg_m3(unidad_destino, masa_molar, densidad_solucion)

    valor_en_kg_m3 = valor * factor_origen
    return valor_en_kg_m3 / factor_destino
