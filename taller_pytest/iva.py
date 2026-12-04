def calcular_iva(valor, tarifa=0.19):
    # Validar que el valor no sea negativo
    if valor < 0:
        raise ValueError("El valor no puede ser negativo.")

    # Calcular el impuesto
    return round(valor * tarifa, 2)