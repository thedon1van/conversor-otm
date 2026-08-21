"""Pruebas de concentracion: la categoria que depende de la sustancia."""

import pytest

from conversor_otm import convertir_concentracion
from conversor_otm.errores import DatoFaltante, UnidadDesconocida, ValorInvalido

# Masa molar del cloruro de sodio, g/mol.
M_NACL = 58.44


class TestUnidadesLineales:
    """Estas no necesitan ningun dato extra de la sustancia."""

    def test_g_por_litro_es_igual_a_kg_por_m3(self):
        assert convertir_concentracion(1, "g/L", "kg/m3") == pytest.approx(1)

    def test_mg_por_litro_a_kg_por_m3(self):
        assert convertir_concentracion(1000, "mg/L", "kg/m3") == pytest.approx(1)

    def test_g_por_cm3_a_kg_por_m3(self):
        assert convertir_concentracion(1, "g/cm3", "kg/m3") == pytest.approx(1000)


class TestUnidadesMolares:
    def test_molar_a_kg_por_m3_con_masa_molar(self):
        """0.5 mol/L de NaCl = 0.5 * 58.44 = 29.22 g/L = 29.22 kg/m3"""
        resultado = convertir_concentracion(
            0.5, "mol/L", "kg/m3", masa_molar=M_NACL
        )
        assert resultado == pytest.approx(29.22)

    def test_kg_por_m3_a_molar(self):
        resultado = convertir_concentracion(
            29.22, "kg/m3", "mol/L", masa_molar=M_NACL
        )
        assert resultado == pytest.approx(0.5)

    def test_mol_por_m3_es_mil_veces_menor_que_mol_por_litro(self):
        resultado = convertir_concentracion(
            1, "mol/L", "mol/m3", masa_molar=M_NACL
        )
        assert resultado == pytest.approx(1000)

    def test_falta_masa_molar_lanza_error(self):
        with pytest.raises(DatoFaltante, match="masa molar"):
            convertir_concentracion(0.5, "mol/L", "kg/m3")

    def test_masa_molar_cero_lanza_error(self):
        with pytest.raises(ValorInvalido, match="masa molar"):
            convertir_concentracion(0.5, "mol/L", "kg/m3", masa_molar=0)


class TestPpm:
    def test_ppm_en_agua_equivale_a_mg_por_litro(self):
        """En agua (1000 kg/m3), 1 ppm masa/masa = 1 mg/L."""
        assert convertir_concentracion(1, "ppm", "mg/L") == pytest.approx(1)

    def test_ppm_con_densidad_distinta(self):
        """En una solucion de 1200 kg/m3, 1 ppm = 1.2 mg/L."""
        resultado = convertir_concentracion(
            1, "ppm", "mg/L", densidad_solucion=1200
        )
        assert resultado == pytest.approx(1.2)

    def test_kg_por_m3_a_ppm(self):
        assert convertir_concentracion(1, "kg/m3", "ppm") == pytest.approx(1000)


class TestErrores:
    def test_rechaza_concentracion_negativa(self):
        with pytest.raises(ValorInvalido, match="no puede ser negativa"):
            convertir_concentracion(-1, "kg/m3", "g/L")

    def test_unidad_invalida(self):
        with pytest.raises(UnidadDesconocida):
            convertir_concentracion(1, "molal", "kg/m3")
