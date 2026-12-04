from propinas import calcular_propina


def test_propina_del_15_por_ciento(): #Probar la propina del 15%

    # 1. PREPARAR
    cuenta = 40000
    porcentaje = 15

    # 2. ACTUAR
    resultado = calcular_propina(cuenta, porcentaje)

    # 3. AFIRMAR
    assert resultado == 6000
    
    