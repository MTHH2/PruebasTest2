def calcular_propina(cuenta, porcentaje):
    """Devuelve el valor de la propina para una cuenta, según un porcentaje."""
    if cuenta < 0:
        raise ValueError("La cuenta no puede ser negativa.")
    if not 0 <= porcentaje <= 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100.")
    return round(cuenta * porcentaje / 100, 2)


