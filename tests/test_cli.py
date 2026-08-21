"""Pruebas de la interfaz de linea de comandos (Etapa 3)."""

import pytest

from conversor_otm.cli import main


class TestConversionesBasicas:
    def test_presion(self, capsys):
        assert main(["presion", "1", "atm", "psi"]) == 0
        salida = capsys.readouterr().out
        assert "14.69" in salida
        assert "psi" in salida

    def test_temperatura(self, capsys):
        assert main(["temperatura", "100", "C", "F"]) == 0
        assert "212" in capsys.readouterr().out

    def test_decimales_personalizados(self, capsys):
        main(["-d", "2", "presion", "1", "atm", "psi"])
        assert "14.70 psi" in capsys.readouterr().out

    def test_modo_crudo_solo_imprime_el_numero(self, capsys):
        main(["--crudo", "-d", "3", "longitud", "1", "m", "cm"])
        assert capsys.readouterr().out.strip() == "100.000"

    def test_concentracion_con_masa_molar(self, capsys):
        codigo = main(
            ["concentracion", "0.5", "mol/L", "kg/m3", "--masa-molar", "58.44"]
        )
        assert codigo == 0
        assert "29.22" in capsys.readouterr().out


class TestListados:
    def test_listar_muestra_las_categorias(self, capsys):
        assert main(["--listar"]) == 0
        salida = capsys.readouterr().out
        assert "presion" in salida
        assert "concentracion" in salida
        assert "14 categorias" in salida

    def test_unidades_de_una_categoria(self, capsys):
        assert main(["unidades", "presion"]) == 0
        salida = capsys.readouterr().out
        assert "mmHg" in salida

    def test_unidades_de_categoria_invalida(self, capsys):
        assert main(["unidades", "velocidad"]) == 1
        assert "Error" in capsys.readouterr().err


class TestManejoDeErrores:
    def test_valor_no_numerico(self, capsys):
        assert main(["masa", "mucho", "kg", "g"]) == 1
        assert "no es un numero valido" in capsys.readouterr().err

    def test_unidad_invalida_devuelve_codigo_1(self, capsys):
        assert main(["masa", "1", "arroba", "kg"]) == 1
        assert "arroba" in capsys.readouterr().err

    def test_categoria_invalida_devuelve_codigo_1(self, capsys):
        assert main(["velocidad", "1", "m/s", "km/h"]) == 1
        assert "Error" in capsys.readouterr().err

    def test_temperatura_bajo_cero_absoluto(self, capsys):
        assert main(["temperatura", "-300", "C", "K"]) == 1
        assert "cero absoluto" in capsys.readouterr().err

    def test_concentracion_sin_masa_molar(self, capsys):
        assert main(["concentracion", "0.5", "mol/L", "kg/m3"]) == 1
        assert "masa molar" in capsys.readouterr().err

    def test_faltan_argumentos_termina_con_error(self):
        """argparse.error() levanta SystemExit con codigo 2."""
        with pytest.raises(SystemExit) as excinfo:
            main(["presion", "1"])
        assert excinfo.value.code == 2


class TestAyuda:
    def test_help_termina_con_codigo_cero(self, capsys):
        with pytest.raises(SystemExit) as excinfo:
            main(["--help"])
        assert excinfo.value.code == 0
        assert "conversor-otm" in capsys.readouterr().out

    def test_version(self, capsys):
        with pytest.raises(SystemExit) as excinfo:
            main(["--version"])
        assert excinfo.value.code == 0
        assert "1.0.0" in capsys.readouterr().out
