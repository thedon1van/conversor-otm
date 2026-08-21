"""Pruebas de temperatura: la categoria no lineal."""

import pytest

from conversor_otm import convertir_temperatura
from conversor_otm.errores import UnidadDesconocida, ValorInvalido


class TestPuntosConocidos:
    def test_congelacion_del_agua_c_a_f(self):
        assert convertir_temperatura(0, "C", "F") == pytest.approx(32)

    def test_ebullicion_del_agua_c_a_f(self):
        assert convertir_temperatura(100, "C", "F") == pytest.approx(212)

    def test_congelacion_del_agua_c_a_k(self):
        assert convertir_temperatura(0, "C", "K") == pytest.approx(273.15)

    def test_ebullicion_del_agua_c_a_k(self):
        assert convertir_temperatura(100, "C", "K") == pytest.approx(373.15)

    def test_cero_absoluto_k_a_c(self):
        assert convertir_temperatura(0, "K", "C") == pytest.approx(-273.15)

    def test_cero_absoluto_k_a_f(self):
        assert convertir_temperatura(0, "K", "F") == pytest.approx(-459.67)

    def test_menos_cuarenta_es_igual_en_ambas_escalas(self):
        """-40 C = -40 F es el unico punto donde las dos escalas coinciden."""
        assert convertir_temperatura(-40, "C", "F") == pytest.approx(-40)

    def test_fahrenheit_a_celsius(self):
        assert convertir_temperatura(212, "F", "C") == pytest.approx(100)


class TestMismaEscala:
    @pytest.mark.parametrize("escala", ["C", "F", "K"])
    def test_convertir_a_si_misma_no_cambia(self, escala):
        assert convertir_temperatura(25, escala, escala) == pytest.approx(25)


class TestIdaYVuelta:
    @pytest.mark.parametrize(
        "origen, destino", [("C", "F"), ("C", "K"), ("F", "K"), ("K", "C")]
    )
    def test_ida_y_vuelta(self, origen, destino):
        ida = convertir_temperatura(37.5, origen, destino)
        vuelta = convertir_temperatura(ida, destino, origen)
        assert vuelta == pytest.approx(37.5)


class TestErrores:
    def test_rechaza_bajo_cero_absoluto_en_celsius(self):
        with pytest.raises(ValorInvalido, match="cero absoluto"):
            convertir_temperatura(-300, "C", "K")

    def test_rechaza_kelvin_negativo(self):
        with pytest.raises(ValorInvalido, match="cero absoluto"):
            convertir_temperatura(-1, "K", "C")

    def test_rechaza_bajo_cero_absoluto_en_fahrenheit(self):
        with pytest.raises(ValorInvalido, match="cero absoluto"):
            convertir_temperatura(-500, "F", "C")

    def test_acepta_negativos_validos(self):
        """A diferencia de la masa, una temperatura negativa si es valida."""
        assert convertir_temperatura(-10, "C", "K") == pytest.approx(263.15)

    def test_unidad_invalida(self):
        with pytest.raises(UnidadDesconocida):
            convertir_temperatura(25, "Rankine", "C")
