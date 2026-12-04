import pytest

from propinas import calcular_propina


def test_propina_del_15_por_ciento(): #Probar la propina del 15%

    # 1. PREPARAR
    cuenta = 40000
    porcentaje = 15

    # 2. ACTUAR
    resultado = calcular_propina(cuenta, porcentaje)

    # 3. AFIRMAR
    assert resultado == 6000


def test_propina_del_20_por_ciento(): #Agregar el 20% de propina

    # 1. PREPARAR
    cuenta = 90000
    porcentaje = 20

    # 2. ACTUAR
    resultado = calcular_propina(cuenta, porcentaje)

    # 3. AFIRMAR
    assert resultado == 18000


def test_sin_propina_deja_el_valor_en_cero(): #Caso límite: 0%
    assert calcular_propina(50000, 0) == 0


def test_propina_del_100_por_ciento_es_igual_a_la_cuenta(): #Caso límite: 100%
    assert calcular_propina(50000, 100) == 50000


def test_cuenta_negativa_es_rechazada(): #Debe lanzar ValueError
    with pytest.raises(ValueError):
        calcular_propina(-1, 10)


def test_porcentaje_mayor_a_100_es_rechazado(): #Debe lanzar ValueError con el mensaje correcto
    with pytest.raises(ValueError, match="entre 0 y 100"):
        calcular_propina(50000, 150)
        

#APUNTES:
#import pytest: es necesario para usar pytest.raises.
#with pytest.raises(ValueError):se  espera que dentro del bloque ocurra un ValueError. Si no ocurre, la prueba falla.
#match="entre 0 y 100" exige además que el mensaje contenga ese texto, para comprobar que es el error correcto.
#Hay casos normales (15 %, 20 %), límites (0 % y 100 %) e inválidos (negativo y mayor a 100).