"""Registro central de categorias.

Sirve para que la CLI (y cualquier otro consumidor) no tenga que importar
los 14 modulos ni saber como se llama la funcion de cada uno: pregunta al
registro y listo. Agregar una categoria nueva es agregar una entrada aqui.
"""

from .area import FACTORES_AREA, convertir_area
from .concentracion import UNIDADES_CONCENTRACION, convertir_concentracion
from .densidad import FACTORES_DENSIDAD, convertir_densidad
from .energia import FACTORES_ENERGIA, convertir_energia
from .errores import CategoriaDesconocida
from .flujo_masico import FACTORES_FLUJO_MASICO, convertir_flujo_masico
from .flujo_molar import FACTORES_FLUJO_MOLAR, convertir_flujo_molar
from .humedad import FACTORES_HUMEDAD, convertir_humedad
from .longitud import FACTORES_LONGITUD, convertir_longitud
from .masa import FACTORES_MASA, convertir_masa
from .potencia import FACTORES_POTENCIA, convertir_potencia
from .presion import FACTORES_PRESION, convertir_presion
from .temperatura import A_KELVIN, convertir_temperatura
from .viscosidad import FACTORES_VISCOSIDAD_DINAMICA, convertir_viscosidad
from .volumen import FACTORES_VOLUMEN, convertir_volumen


class Categoria:
    """Describe una categoria de unidades: como convertir y que unidades tiene."""

    def __init__(self, nombre, funcion, unidades, base, descripcion, extras=()):
        self.nombre = nombre
        self.funcion = funcion
        self.unidades = tuple(unidades)
        self.base = base
        self.descripcion = descripcion
        # Nombres de parametros opcionales extra que acepta la funcion
        # (solo concentracion los usa por ahora).
        self.extras = tuple(extras)

    def convertir(self, valor, unidad_origen, unidad_destino, **extras):
        # Se le pasan a la funcion solo los extras que esa categoria entiende,
        # e ignorando los que vengan en None (no especificados).
        aceptados = {
            k: v for k, v in extras.items() if k in self.extras and v is not None
        }
        return self.funcion(valor, unidad_origen, unidad_destino, **aceptados)


CATEGORIAS = {
    "longitud": Categoria(
        "longitud", convertir_longitud, FACTORES_LONGITUD, "m",
        "Longitud (diametros de tuberia, espesores de torta, alturas de columna)",
    ),
    "masa": Categoria(
        "masa", convertir_masa, FACTORES_MASA, "kg",
        "Masa (cargas de solido, cristales obtenidos)",
    ),
    "temperatura": Categoria(
        "temperatura", convertir_temperatura, A_KELVIN, "K",
        "Temperatura (no lineal: pivota por Kelvin)",
    ),
    "presion": Categoria(
        "presion", convertir_presion, FACTORES_PRESION, "Pa",
        "Presion (caida de presion en filtros, vacio en evaporadores)",
    ),
    "densidad": Categoria(
        "densidad", convertir_densidad, FACTORES_DENSIDAD, "kg/m3",
        "Densidad (licores madre, suspensiones)",
    ),
    "flujo_masico": Categoria(
        "flujo_masico", convertir_flujo_masico, FACTORES_FLUJO_MASICO, "kg/s",
        "Flujo masico (alimentacion a evaporadores y secadores)",
    ),
    "flujo_molar": Categoria(
        "flujo_molar", convertir_flujo_molar, FACTORES_FLUJO_MOLAR, "mol/s",
        "Flujo molar (balances en membranas y absorcion)",
    ),
    "energia": Categoria(
        "energia", convertir_energia, FACTORES_ENERGIA, "J",
        "Energia (calores latentes, entalpias)",
    ),
    "potencia": Categoria(
        "potencia", convertir_potencia, FACTORES_POTENCIA, "W",
        "Potencia (bombas, agitadores, sopladores)",
    ),
    "viscosidad": Categoria(
        "viscosidad", convertir_viscosidad, FACTORES_VISCOSIDAD_DINAMICA, "Pa.s",
        "Viscosidad dinamica (filtracion, sedimentacion)",
    ),
    "area": Categoria(
        "area", convertir_area, FACTORES_AREA, "m2",
        "Area (superficie de transferencia, area de membrana o de filtro)",
    ),
    "volumen": Categoria(
        "volumen", convertir_volumen, FACTORES_VOLUMEN, "m3",
        "Volumen (tanques, permeado, filtrado recogido)",
    ),
    "concentracion": Categoria(
        "concentracion", convertir_concentracion, UNIDADES_CONCENTRACION, "kg/m3",
        "Concentracion (mol/L y mol/m3 requieren --masa-molar; ppm usa la "
        "densidad de la solucion)",
        extras=("masa_molar", "densidad_solucion"),
    ),
    "humedad": Categoria(
        "humedad", convertir_humedad, FACTORES_HUMEDAD, "kg/kg",
        "Humedad absoluta, kg de agua por kg de aire seco (secado)",
    ),
}


def obtener_categoria(nombre):
    """Devuelve la Categoria con ese nombre o lanza CategoriaDesconocida."""
    clave = nombre.strip().lower().replace("-", "_")
    if clave not in CATEGORIAS:
        raise CategoriaDesconocida(nombre, CATEGORIAS)
    return CATEGORIAS[clave]


def convertir(categoria, valor, unidad_origen, unidad_destino, **extras):
    """Punto de entrada unico: convierte sin importar la categoria.

    >>> round(convertir("presion", 1, "atm", "psi"), 3)
    14.696
    """
    return obtener_categoria(categoria).convertir(
        valor, unidad_origen, unidad_destino, **extras
    )


def listar_categorias():
    """Devuelve las categorias ordenadas alfabeticamente."""
    return [CATEGORIAS[nombre] for nombre in sorted(CATEGORIAS)]
