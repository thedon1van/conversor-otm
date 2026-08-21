"""Pruebas del manejo de errores (Etapa 2) y del registro de categorias."""

import pytest

from conversor_otm import CATEGORIAS, convertir, convertir_masa, listar_categorias
from conversor_otm.errores import (
    CategoriaDesconocida,
    ErrorConversion,
    UnidadDesconocida,
    ValorInvalido,
)


class TestValorInvalido:
    def test_texto_en_vez_de_numero(self):
        with pytest.raises(ValorInvalido, match="debe ser un numero"):
            convertir_masa("mucho", "kg", "g")

    def test_none_en_vez_de_numero(self):
        with pytest.raises(ValorInvalido):
            convertir_masa(None, "kg", "g")

    def test_booleano_no_cuenta_como_numero(self):
        """En Python True == 1, pero no es un valor a convertir valido."""
        with pytest.raises(ValorInvalido):
            convertir_masa(True, "kg", "g")

    def test_masa_negativa(self):
        with pytest.raises(ValorInvalido, match="no puede ser negativo"):
            convertir_masa(-5, "kg", "g")

    def test_infinito(self):
        with pytest.raises(ValorInvalido, match="infinito"):
            convertir_masa(float("inf"), "kg", "g")

    def test_nan(self):
        with pytest.raises(ValorInvalido, match="NaN"):
            convertir_masa(float("nan"), "kg", "g")

    def test_cero_es_valido(self):
        assert convertir_masa(0, "kg", "g") == 0

    def test_entero_es_valido(self):
        assert convertir_masa(1, "kg", "g") == pytest.approx(1000)


class TestUnidadDesconocida:
    def test_unidad_origen_invalida(self):
        with pytest.raises(UnidadDesconocida) as excinfo:
            convertir_masa(1, "arroba", "kg")
        assert "arroba" in str(excinfo.value)

    def test_unidad_destino_invalida(self):
        with pytest.raises(UnidadDesconocida):
            convertir_masa(1, "kg", "quintal")

    def test_el_mensaje_lista_las_unidades_validas(self):
        with pytest.raises(UnidadDesconocida) as excinfo:
            convertir_masa(1, "arroba", "kg")
        assert "kg" in str(excinfo.value)

    def test_distingue_mayusculas(self):
        """'KG' no es 'kg': las claves son sensibles a mayusculas."""
        with pytest.raises(UnidadDesconocida):
            convertir_masa(1, "KG", "g")


class TestCategoriaDesconocida:
    def test_categoria_inexistente(self):
        with pytest.raises(CategoriaDesconocida) as excinfo:
            convertir("velocidad", 1, "m/s", "km/h")
        assert "velocidad" in str(excinfo.value)

    def test_el_mensaje_lista_las_categorias(self):
        with pytest.raises(CategoriaDesconocida) as excinfo:
            convertir("velocidad", 1, "m/s", "km/h")
        assert "presion" in str(excinfo.value)


class TestJerarquiaDeErrores:
    @pytest.mark.parametrize(
        "llamada",
        [
            lambda: convertir_masa("x", "kg", "g"),
            lambda: convertir_masa(1, "arroba", "g"),
            lambda: convertir("velocidad", 1, "a", "b"),
        ],
    )
    def test_todos_heredan_de_error_conversion(self, llamada):
        """Capturar ErrorConversion basta para atrapar cualquier error propio."""
        with pytest.raises(ErrorConversion):
            llamada()


class TestRegistro:
    def test_hay_catorce_categorias(self):
        assert len(CATEGORIAS) == 14

    def test_convertir_generico_funciona(self):
        assert convertir("presion", 1, "atm", "Pa") == pytest.approx(101325)

    def test_convertir_generico_pasa_extras(self):
        resultado = convertir(
            "concentracion", 1, "mol/L", "kg/m3", masa_molar=58.44
        )
        assert resultado == pytest.approx(58.44)

    def test_acepta_nombre_con_mayusculas_y_guiones(self):
        assert convertir("Flujo-Masico", 3600, "kg/h", "kg/s") == pytest.approx(
            1, rel=1e-4
        )

    def test_todas_las_categorias_tienen_al_menos_dos_unidades(self):
        for categoria in listar_categorias():
            assert len(categoria.unidades) >= 2, categoria.nombre

    def test_la_unidad_base_esta_entre_las_unidades(self):
        for categoria in listar_categorias():
            if categoria.nombre == "temperatura":
                continue  # su "base" es K, que si esta, pero via funciones
            assert categoria.base in categoria.unidades, categoria.nombre
