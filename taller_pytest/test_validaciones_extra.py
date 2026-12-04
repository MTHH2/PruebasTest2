import pytest

from taller_pytest.validaciones import es_celular_colombiano


# Probar otros números de celular.
@pytest.mark.parametrize(
    "celular, esperado",
    [
        ("3999999999", True),
        ("3000000000", True),
        ("", False),
        ("300 123 4567", False),
        ("+573001234567", False),
    ],
)
def test_celulares_adicionales(celular, esperado):
    # Comprobar si el número es válido o no.
    assert es_celular_colombiano(celular) == esperado