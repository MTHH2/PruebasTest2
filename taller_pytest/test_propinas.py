
import pytest

from propinas import calcular_propina


def test_propina_del_15_por_ciento():  # Probar la propina del 15%
    cuenta = 40000
    porcentaje = 15

    resultado = calcular_propina(cuenta, porcentaje)

    assert resultado == 6000


def test_propina_del_20_por_ciento():  # Probar la propina del 20%
    cuenta = 90000
    porcentaje = 20

    resultado = calcular_propina(cuenta, porcentaje)

    assert resultado == 18000


def test_sin_propina_deja_el_valor_en_cero():  # Caso limite: 0%
    assert calcular_propina(50000, 0) == 0


def test_propina_del_100_por_ciento_es_igual_a_la_cuenta():  # Caso limite: 100%
    assert calcular_propina(50000, 100) == 50000


def test_cuenta_negativa_es_rechazada():  # Debe lanzar ValueError
    with pytest.raises(ValueError):
        calcular_propina(-1, 10)


def test_porcentaje_mayor_a_100_es_rechazado():  # Comprobar el mensaje del error
    with pytest.raises(ValueError, match="entre 0 y 100"):
        calcular_propina(50000, 150)


def test_cuenta_cero_da_propina_cero():  # Comprobar una cuenta con valor cero
    assert calcular_propina(0, 15) == 0


def test_mensaje_de_cuenta_negativa():  # Comprobar el mensaje de cuenta negativa
    with pytest.raises(ValueError, match="negativa"):
        calcular_propina(-500, 10)


# APUNTES:
# pytest.raises permite comprobar si una funcion genera un error.
# ValueError indica que se ingreso un valor no permitido.
# match permite comprobar que el mensaje del error contiene un texto especifico.
# Los casos limite permiten comprobar valores como cero y cien por ciento.
