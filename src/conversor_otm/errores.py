"""Excepciones propias del conversor.

Todas heredan de `ErrorConversion`, asi que quien use la libreria puede
capturar solo esa y atrapar cualquier problema del conversor, o capturar
una especifica si quiere un mensaje distinto para cada caso.
"""


class ErrorConversion(Exception):
    """Clase base de todos los errores del conversor."""


class CategoriaDesconocida(ErrorConversion):
    """Se pidio una categoria que no existe (p. ej. 'velocidad')."""

    def __init__(self, categoria, disponibles):
        self.categoria = categoria
        self.disponibles = sorted(disponibles)
        super().__init__(
            f"La categoria '{categoria}' no existe. "
            f"Categorias disponibles: {', '.join(self.disponibles)}."
        )


class UnidadDesconocida(ErrorConversion):
    """La unidad no pertenece a la categoria pedida."""

    def __init__(self, unidad, categoria, disponibles):
        self.unidad = unidad
        self.categoria = categoria
        self.disponibles = list(disponibles)
        super().__init__(
            f"La unidad '{unidad}' no existe en la categoria '{categoria}'. "
            f"Unidades validas: {', '.join(self.disponibles)}."
        )


class ValorInvalido(ErrorConversion):
    """El valor numerico no sirve: no es numero, o es fisicamente imposible."""


class DatoFaltante(ErrorConversion):
    """Falta un dato extra que esa conversion necesita (p. ej. la masa molar)."""
