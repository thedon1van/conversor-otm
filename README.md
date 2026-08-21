# Conversor OTM

Conversor de unidades de línea de comandos para **Operaciones de Transferencia
de Masa** (OTM), escrito en Python sin dependencias externas.

A diferencia de un conversor genérico, las 14 categorías están elegidas según
los temas del curso: cristalización, evaporación, filtración, membranas,
secado y sedimentación.

```console
$ conversor-otm presion 1 atm psi
1 atm = 14.695943 psi

$ conversor-otm concentracion 0.5 mol/L kg/m3 --masa-molar 58.44
0.5 mol/L = 29.220000 kg/m3
```

---

## Instalación

Requiere Python 3.9 o superior.

```powershell
git clone https://github.com/thedon1van/conversor-otm.git
cd conversor-otm

python -m venv venv
venv\Scripts\activate

pip install -e .
```

`pip install -e .` instala el proyecto en modo *editable*: crea el comando
`conversor-otm` en la terminal y lo enlaza al código fuente, de modo que los
cambios que hagas en `src/` se reflejan sin reinstalar.

Para poder correr las pruebas:

```powershell
pip install -e ".[dev]"
```

---

## Uso

La forma general es:

```
conversor-otm <categoria> <valor> <unidad_origen> <unidad_destino>
```

### Ejemplos

```powershell
conversor-otm longitud 10 ft m
conversor-otm temperatura 100 C F
conversor-otm presion 1 atm mmHg
conversor-otm flujo_masico 1000 kg/h kg/s
conversor-otm viscosidad 1 cP Pa.s
conversor-otm volumen 55 gal L
```

### Opciones

| Opción | Qué hace |
|---|---|
| `--listar` | Muestra las 14 categorías con su unidad base y sus unidades |
| `unidades <categoria>` | Muestra las unidades de una sola categoría |
| `-d N`, `--decimales N` | Decimales del resultado (por defecto 6) |
| `--crudo` | Imprime solo el número, sin unidades (útil para scripts) |
| `--masa-molar M` | Masa molar en g/mol (solo concentración) |
| `--densidad-solucion RHO` | Densidad de la solución en kg/m³ para ppm |
| `--version` | Versión del programa |
| `--help` | Ayuda completa con ejemplos |

### Uso como librería

```python
from conversor_otm import convertir, convertir_presion

convertir_presion(1, "atm", "psi")        # 14.695943...
convertir("temperatura", 100, "C", "F")   # 212.0
```

---

## Categorías y unidades

| # | Categoría | Base | Unidades |
|---|---|---|---|
| 1 | `longitud` | m | m, cm, mm, ft, in |
| 2 | `masa` | kg | kg, g, lb, ton |
| 3 | `temperatura` | K | C, F, K |
| 4 | `presion` | Pa | Pa, kPa, atm, mmHg, psi, bar |
| 5 | `densidad` | kg/m³ | kg/m3, g/cm3, lb/ft3 |
| 6 | `flujo_masico` | kg/s | kg/s, kg/h, lb/h |
| 7 | `flujo_molar` | mol/s | mol/s, kmol/h, lbmol/h |
| 8 | `energia` | J | J, kJ, cal, kcal, BTU |
| 9 | `potencia` | W | W, kW, HP |
| 10 | `viscosidad` | Pa·s | Pa.s, cP |
| 11 | `area` | m² | m2, cm2, ft2 |
| 12 | `volumen` | m³ | m3, L, ft3, gal |
| 13 | `concentracion` | kg/m³ | kg/m3, g/L, mg/L, g/cm3, mol/L, mol/m3, ppm |
| 14 | `humedad` | kg/kg | kg/kg, g/kg |

Las unidades se escriben en ASCII (`m2`, `kg/m3`, `Pa.s`) para poder teclearlas
sin problemas en PowerShell y cmd.

---

## Cómo funciona

### El patrón general: pivotar por una unidad base

Doce de las catorce categorías usan el mismo truco. En vez de escribir una
fórmula para cada par de unidades (que serían *n×(n−1)* fórmulas), se elige una
**unidad base** y el diccionario guarda cuántas unidades base vale 1 unidad de
cada clave:

```python
FACTORES_LONGITUD = {
    "m": 1,        # la base
    "cm": 0.01,    # 1 cm = 0.01 m
    "ft": 0.3048,  # 1 ft = 0.3048 m
}
```

Convertir es entonces siempre dos pasos: multiplicar para llegar a la base,
dividir para salir de ella. Agregar una unidad nueva es agregar **una línea**,
no *n* fórmulas. Ese motor común vive en `base.py`.

### Los dos casos especiales

**Temperatura** no es lineal: las escalas no solo se multiplican, también se
desplazan (0 °C no es 0 °F). Por eso usa dos diccionarios de **funciones** —
`A_KELVIN` y `DE_KELVIN` — en lugar de factores. Kelvin sigue haciendo de
pivote, pero se llega a él con fórmulas.

**Concentración** no tiene un factor universal, porque depende de la sustancia:

- `mol/L` y `mol/m3` requieren la **masa molar**:
  `C [kg/m³] = C [mol/L] · M [g/mol]`, porque mol/L · g/mol = g/L = kg/m³.
- `ppm` (base masa/masa) requiere la **densidad de la solución**:
  `C [kg/m³] = ppm · 10⁻⁶ · ρ`. Por defecto se asume agua, 1000 kg/m³.

Por eso esas conversiones piden datos extra y el resto no.

### Errores

Todas las excepciones heredan de `ErrorConversion`, así que quien use la
librería puede capturar solo esa:

| Excepción | Cuándo |
|---|---|
| `CategoriaDesconocida` | La categoría no existe |
| `UnidadDesconocida` | La unidad no pertenece a esa categoría |
| `ValorInvalido` | No es número, es NaN/infinito, o es físicamente imposible |
| `DatoFaltante` | Falta la masa molar en una conversión molar |

Las validaciones incluyen reglas de física, no solo de tipos: se rechaza una
masa negativa y una temperatura por debajo del cero absoluto.

```console
$ conversor-otm temperatura -300 C K
Error: -300.0 C equivale a -26.85 K, que esta por debajo del cero absoluto (0 K).
```

La CLI muestra estos errores limpios y devuelve código de salida `1`, sin
volcar un *traceback* de Python.

---

## Pruebas

```powershell
pytest
```

110 pruebas que cubren:

- valores conocidos de cada categoría (1 atm = 14.696 psi, −40 °C = −40 °F,
  1 cP = 0.001 Pa·s);
- pruebas de **ida y vuelta**: convertir A→B→A debe devolver el número original;
- los dos casos especiales (temperatura y concentración) con sus reglas propias;
- cada tipo de error, incluyendo el detalle de que `True` no cuenta como número
  aunque en Python `True == 1`;
- la CLI completa, con sus códigos de salida.

---

## Estructura del proyecto

```
conversor-otm/
├── pyproject.toml          # metadatos, dependencias y el comando conversor-otm
├── README.md
├── src/conversor_otm/
│   ├── __init__.py         # API pública de la librería
│   ├── base.py             # motor común de conversión por factores
│   ├── errores.py          # excepciones propias
│   ├── registro.py         # registro central de las 14 categorías
│   ├── cli.py              # interfaz de línea de comandos (argparse)
│   ├── temperatura.py      # caso especial: no lineal
│   ├── concentracion.py    # caso especial: depende de la sustancia
│   └── ...                 # las otras 12 categorías
└── tests/
    ├── test_factores.py
    ├── test_temperatura.py
    ├── test_concentracion.py
    ├── test_errores.py
    └── test_cli.py
```

---

## Fuentes de los factores

Los factores de conversión provienen de tablas estándar de ingeniería química
(*Perry's Chemical Engineers' Handbook*, factores SI de NIST). Dos advertencias
sobre unidades ambiguas:

- **HP** es el caballo de fuerza mecánico/imperial (745.7 W); existen otras
  variantes con valores ligeramente distintos.
- **gal** es el galón estadounidense (0.00378541 m³), no el imperial británico.

---

## Autoría

Proyecto de equipo — Ingeniería Química, UMSNH.

| | |
|---|---|
| **Idea original** | Claret Fernández D. |
| **Implementación** | Iván Raya |

La propuesta del proyecto —un conversor especializado en Operaciones de
Transferencia de Masa, en vez de un conversor genérico— es de Claret
Fernández D. El desarrollo en Python lo realizó Iván Raya.

Parte del código de la versión 1.0.0 se generó con asistencia de Claude
(Anthropic).

## Licencia

MIT
