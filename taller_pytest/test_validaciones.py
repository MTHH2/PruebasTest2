import pytest
#importamos las funciones a testear desde el archivo validaciones.py
from validaciones import es_celular_colombiano, es_correo_valido

#Este test verifica la función es_correo_valido con diferentes casos de prueba.
@pytest.mark.parametrize(
    "correo, esperado",
    [
        ("laura@correo.com", True),
        ("laura.gomez@sena.edu.co", True),
        ("laura@correo", False),
        ("laura@@correo.com", False),
        ("@correo.com", False),
        ("laura.correo.com", False),
        ("", False),
    ],
)
def test_es_correo_valido(correo, esperado):
    assert es_correo_valido(correo) == esperado

#Este test verifica la función es_celular_colombiano con diferentes casos de prueba.
@pytest.mark.parametrize(
    "telefono, esperado",
    [
        ("3001234567", True),
        ("3201234567", True),
        ("300123456", False),
        ("30012345678", False),
        ("2001234567", False),
        ("30012345ab", False),
    ],
)
def test_es_celular_colombiano(telefono, esperado):
    assert es_celular_colombiano(telefono) == esperado
    #assert hace una comparación entre el resultado de la función y el valor esperado, y si no son iguales, el test falla.