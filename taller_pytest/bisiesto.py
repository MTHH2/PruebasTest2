def es_bisiesto(anio):
    # Comprobar si el año es divisible entre 400
    if anio % 400 == 0:
        return True

    # Comprobar si el año es divisible entre 100
    if anio % 100 == 0:
        return False

    # Comprobar si el año es divisible entre 4
    return anio % 4 == 0