import pytest

from notas import clasificar_nota


@pytest.mark.parametrize("nota, esperado", [
    (5.0, "Aprobado"),
    (4.0, "Aprobado"),
    (3.5, "Aprobado"),
    (3.0, "Aprobado"),
    (2.9, "No aprobado"),
    (1.0, "No aprobado"),
    (0.0, "No aprobado"),
])
def test_clasificar_nota(nota, esperado):
    # Comprobar la clasificación de cada nota
    assert clasificar_nota(nota) == esperado


def test_nota_fuera_del_rango():
    # Comprobar que una nota inválida sea rechazada
    with pytest.raises(ValueError):
        clasificar_nota(6.0)