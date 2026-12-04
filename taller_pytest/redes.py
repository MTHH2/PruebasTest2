def mascara_decimal(prefijo):
    # Revisar que el prefijo esté entre 0 y 32.
    if prefijo < 0 or prefijo > 32:
        raise ValueError("El prefijo debe estar entre 0 y 32.")

    # Crear los bits de la máscara.
    bits = "1" * prefijo + "0" * (32 - prefijo)

    # Separar los bits en grupos de 8.
    partes = []

    for i in range(0, 32, 8):
        numero = int(bits[i:i + 8], 2)
        partes.append(str(numero))

    # Unir los números con puntos.
    mascara = ".".join(partes)

    # Retornar la máscara.
    return mascara


def hosts_utiles(prefijo):
    # Revisar que el prefijo esté entre 8 y 30.
    if prefijo < 8 or prefijo > 30:
        raise ValueError("Para esta calculadora el prefijo debe estar entre 8 y 30.")

    # Calcular los equipos que se pueden conectar.
    cantidad = 2 ** (32 - prefijo) - 2

    # Retornar la cantidad.
    return cantidad