import pytest

from taller_pytest.redes import mascara_decimal, hosts_utiles


# Probar diferentes prefijos para comprobar las máscaras.
@pytest.mark.parametrize(
    "prefijo, esperada",
    [
        (8, "255.0.0.0"),
        (16, "255.255.0.0"),
        (24, "255.255.255.0"),
        (26, "255.255.255.192"),
        (30, "255.255.255.252"),
    ],
)
def test_mascara_decimal(prefijo, esperada):
    # Comprobar que la máscara sea la esperada.
    assert mascara_decimal(prefijo) == esperada


# Probar cuántos equipos permite cada prefijo.
@pytest.mark.parametrize(
    "prefijo, esperados",   
    [
        (24, 254),
        (26, 62),
        (27, 30),
        (29, 6),
        (30, 2),
        
    ],
    ids=["red /24", "red /26", "red /27", "red /29", "enlace /30"],
)
def test_hosts_utiles(prefijo, esperados):
    # Comprobar la cantidad de equipos.
    assert hosts_utiles(prefijo) == esperados


# Probar prefijos que no están permitidos.
@pytest.mark.parametrize("prefijo", [7, 31, 32, -1])
def test_hosts_utiles_fuera_de_rango(prefijo):
    # Comprobar que se genere un error.
    with pytest.raises(ValueError):
        hosts_utiles(prefijo)


# Probar los valores extremos de las máscaras.
@pytest.mark.parametrize(
    "prefijo, esperada",
    [
        (0, "0.0.0.0"),
        (32, "255.255.255.255"),
    ],
    ids=["prefijo cero", "prefijo treinta y dos"],
)
def test_mascara_decimal_extremos(prefijo, esperada):
    # Comprobar el resultado de cada extremo.
    assert mascara_decimal(prefijo) == esperada