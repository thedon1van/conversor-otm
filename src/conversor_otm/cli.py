"""Interfaz de linea de comandos del conversor (PowerShell / cmd).

Ejemplos:

    conversor-otm --listar
    conversor-otm presion 1 atm psi
    conversor-otm temperatura 100 C F
    conversor-otm concentracion 0.5 mol/L kg/m3 --masa-molar 58.44
    conversor-otm unidades concentracion
"""

import argparse
import sys

from . import __version__
from .errores import ErrorConversion
from .registro import CATEGORIAS, listar_categorias, obtener_categoria

EPILOGO = """\
ejemplos:
  conversor-otm presion 1 atm psi
  conversor-otm temperatura 100 C F
  conversor-otm flujo_masico 1000 kg/h kg/s
  conversor-otm concentracion 0.5 mol/L kg/m3 --masa-molar 58.44
  conversor-otm --listar
  conversor-otm unidades presion
"""


def construir_parser():
    """Arma el parser de argumentos con toda la ayuda de --help."""
    parser = argparse.ArgumentParser(
        prog="conversor-otm",
        description=(
            "Conversor de unidades para Operaciones de Transferencia de Masa. "
            "14 categorias: cristalizacion, evaporacion, filtracion, membranas, "
            "secado y sedimentacion."
        ),
        epilog=EPILOGO,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--version", action="version", version=f"conversor-otm {__version__}"
    )
    parser.add_argument(
        "--listar",
        action="store_true",
        help="muestra las 14 categorias con sus unidades y termina",
    )
    parser.add_argument(
        "-d",
        "--decimales",
        type=int,
        default=6,
        metavar="N",
        help="cuantos decimales mostrar en el resultado (por defecto: 6)",
    )
    parser.add_argument(
        "--crudo",
        action="store_true",
        help="imprime solo el numero, sin unidades (util para scripts)",
    )

    # Argumentos de la conversion. Son opcionales a nivel de argparse porque
    # --listar se usa sin ellos; la comprobacion real se hace en main().
    parser.add_argument(
        "categoria",
        nargs="?",
        help="categoria a convertir, o 'unidades' para listar las de una categoria",
    )
    parser.add_argument("valor", nargs="?", help="valor numerico a convertir")
    parser.add_argument("origen", nargs="?", help="unidad de origen")
    parser.add_argument("destino", nargs="?", help="unidad de destino")

    grupo = parser.add_argument_group("datos extra (solo concentracion)")
    grupo.add_argument(
        "--masa-molar",
        type=float,
        default=None,
        metavar="M",
        help="masa molar en g/mol; obligatoria si usas mol/L o mol/m3",
    )
    grupo.add_argument(
        "--densidad-solucion",
        type=float,
        default=None,
        metavar="RHO",
        help="densidad de la solucion en kg/m3 para ppm (por defecto 1000, agua)",
    )

    return parser


def imprimir_listado():
    """Muestra las 14 categorias con su unidad base y sus unidades."""
    print(f"conversor-otm {__version__} - {len(CATEGORIAS)} categorias\n")
    for categoria in listar_categorias():
        print(f"  {categoria.nombre}")
        print(f"      {categoria.descripcion}")
        print(f"      base: {categoria.base}")
        print(f"      unidades: {', '.join(categoria.unidades)}")
        print()
    print("Uso: conversor-otm <categoria> <valor> <origen> <destino>")


def imprimir_unidades(nombre_categoria):
    """Muestra las unidades de una sola categoria."""
    categoria = obtener_categoria(nombre_categoria)
    print(f"{categoria.nombre} (base: {categoria.base})")
    print(f"  {categoria.descripcion}")
    print(f"  unidades: {', '.join(categoria.unidades)}")


def main(argv=None):
    """Punto de entrada de la CLI. Devuelve el codigo de salida del proceso."""
    parser = construir_parser()
    args = parser.parse_args(argv)

    if args.listar:
        imprimir_listado()
        return 0

    # Modo "conversor-otm unidades presion"
    if args.categoria == "unidades":
        if not args.valor:
            parser.error("falta la categoria: conversor-otm unidades <categoria>")
        try:
            imprimir_unidades(args.valor)
        except ErrorConversion as error:
            print(f"Error: {error}", file=sys.stderr)
            return 1
        return 0

    faltantes = [
        nombre
        for nombre, valor in (
            ("categoria", args.categoria),
            ("valor", args.valor),
            ("origen", args.origen),
            ("destino", args.destino),
        )
        if valor is None
    ]
    if faltantes:
        parser.error(
            "faltan argumentos: " + ", ".join(faltantes) +
            ". Usa --listar para ver las categorias disponibles."
        )

    # El valor llega como texto desde la terminal; hay que volverlo numero.
    try:
        valor = float(args.valor)
    except ValueError:
        print(
            f"Error: '{args.valor}' no es un numero valido.",
            file=sys.stderr,
        )
        return 1

    if args.decimales < 0:
        print("Error: --decimales no puede ser negativo.", file=sys.stderr)
        return 1

    try:
        resultado = obtener_categoria(args.categoria).convertir(
            valor,
            args.origen,
            args.destino,
            masa_molar=args.masa_molar,
            densidad_solucion=args.densidad_solucion,
        )
    except ErrorConversion as error:
        # Los errores esperados se muestran limpios, sin traceback de Python.
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if args.crudo:
        print(f"{resultado:.{args.decimales}f}")
    else:
        print(
            f"{valor:g} {args.origen} = "
            f"{resultado:.{args.decimales}f} {args.destino}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
