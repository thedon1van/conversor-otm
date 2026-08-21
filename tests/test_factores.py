"""Pruebas de las 12 categorias que convierten por factor fijo."""

import pytest

from conversor_otm import (
    convertir_area,
    convertir_densidad,
    convertir_energia,
    convertir_flujo_masico,
    convertir_flujo_molar,
    convertir_humedad,
    convertir_longitud,
    convertir_masa,
    convertir_potencia,
    convertir_presion,
    convertir_viscosidad,
    convertir_volumen,
)


class TestLongitud:
    def test_metros_a_centimetros(self):
        assert convertir_longitud(1, "m", "cm") == pytest.approx(100)

    def test_pulgadas_a_milimetros(self):
        assert convertir_longitud(1, "in", "mm") == pytest.approx(25.4)

    def test_pies_a_metros(self):
        assert convertir_longitud(10, "ft", "m") == pytest.approx(3.048)

    def test_misma_unidad_no_cambia(self):
        assert convertir_longitud(7.5, "mm", "mm") == pytest.approx(7.5)


class TestMasa:
    def test_kilogramos_a_gramos(self):
        assert convertir_masa(2, "kg", "g") == pytest.approx(2000)

    def test_libras_a_kilogramos(self):
        assert convertir_masa(1, "lb", "kg") == pytest.approx(0.453592)

    def test_tonelada_a_kilogramos(self):
        assert convertir_masa(1, "ton", "kg") == pytest.approx(1000)


class TestPresion:
    def test_atmosfera_a_pascales(self):
        assert convertir_presion(1, "atm", "Pa") == pytest.approx(101325)

    def test_atmosfera_a_psi(self):
        assert convertir_presion(1, "atm", "psi") == pytest.approx(14.696, rel=1e-3)

    def test_bar_a_kilopascales(self):
        assert convertir_presion(1, "bar", "kPa") == pytest.approx(100)

    def test_atmosfera_a_mmhg(self):
        assert convertir_presion(1, "atm", "mmHg") == pytest.approx(760, rel=1e-3)


class TestDensidad:
    def test_agua_g_cm3_a_kg_m3(self):
        assert convertir_densidad(1, "g/cm3", "kg/m3") == pytest.approx(1000)

    def test_agua_kg_m3_a_lb_ft3(self):
        assert convertir_densidad(1000, "kg/m3", "lb/ft3") == pytest.approx(
            62.43, rel=1e-3
        )


class TestFlujoMasico:
    def test_kg_por_hora_a_kg_por_segundo(self):
        assert convertir_flujo_masico(3600, "kg/h", "kg/s") == pytest.approx(
            1, rel=1e-4
        )

    def test_lb_por_hora_a_kg_por_hora(self):
        assert convertir_flujo_masico(1, "lb/h", "kg/h") == pytest.approx(
            0.453592, rel=1e-4
        )


class TestFlujoMolar:
    def test_kmol_por_hora_a_mol_por_segundo(self):
        assert convertir_flujo_molar(3.6, "kmol/h", "mol/s") == pytest.approx(
            1, rel=1e-4
        )

    def test_lbmol_por_hora_a_kmol_por_hora(self):
        assert convertir_flujo_molar(1, "lbmol/h", "kmol/h") == pytest.approx(
            0.453592, rel=1e-4
        )


class TestEnergia:
    def test_kilojoule_a_joule(self):
        assert convertir_energia(1, "kJ", "J") == pytest.approx(1000)

    def test_kilocaloria_a_kilojoule(self):
        assert convertir_energia(1, "kcal", "kJ") == pytest.approx(4.184)

    def test_btu_a_joule(self):
        assert convertir_energia(1, "BTU", "J") == pytest.approx(1055.06)


class TestPotencia:
    def test_kilowatt_a_watt(self):
        assert convertir_potencia(1, "kW", "W") == pytest.approx(1000)

    def test_hp_a_kilowatt(self):
        assert convertir_potencia(1, "HP", "kW") == pytest.approx(0.7457)


class TestViscosidad:
    def test_centipoise_a_pascal_segundo(self):
        """El agua a 20 C: 1 cP = 0.001 Pa.s"""
        assert convertir_viscosidad(1, "cP", "Pa.s") == pytest.approx(0.001)

    def test_pascal_segundo_a_centipoise(self):
        assert convertir_viscosidad(0.5, "Pa.s", "cP") == pytest.approx(500)


class TestArea:
    def test_metro_cuadrado_a_centimetro_cuadrado(self):
        assert convertir_area(1, "m2", "cm2") == pytest.approx(10000)

    def test_pie_cuadrado_a_metro_cuadrado(self):
        assert convertir_area(1, "ft2", "m2") == pytest.approx(0.092903)


class TestVolumen:
    def test_metro_cubico_a_litros(self):
        assert convertir_volumen(1, "m3", "L") == pytest.approx(1000)

    def test_galon_a_litros(self):
        assert convertir_volumen(1, "gal", "L") == pytest.approx(3.78541)

    def test_pie_cubico_a_litros(self):
        assert convertir_volumen(1, "ft3", "L") == pytest.approx(28.3168)


class TestHumedad:
    def test_g_por_kg_a_kg_por_kg(self):
        assert convertir_humedad(10, "g/kg", "kg/kg") == pytest.approx(0.01)


@pytest.mark.parametrize(
    "funcion, unidades",
    [
        (convertir_longitud, ("m", "ft")),
        (convertir_masa, ("kg", "lb")),
        (convertir_presion, ("Pa", "psi")),
        (convertir_densidad, ("kg/m3", "lb/ft3")),
        (convertir_energia, ("J", "BTU")),
        (convertir_potencia, ("W", "HP")),
        (convertir_volumen, ("m3", "gal")),
        (convertir_area, ("m2", "ft2")),
    ],
)
def test_ida_y_vuelta_devuelve_el_valor_original(funcion, unidades):
    """Convertir A -> B -> A debe regresar al numero de partida."""
    origen, destino = unidades
    ida = funcion(123.456, origen, destino)
    vuelta = funcion(ida, destino, origen)
    assert vuelta == pytest.approx(123.456, rel=1e-6)
