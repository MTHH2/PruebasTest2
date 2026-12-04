def es_correo_valido(texto):
    # Validar que tenga una sola arroba
    if texto.count("@") != 1:
        return False

    usuario, dominio = texto.split("@")

    # Validar el usuario y el dominio
    return bool(usuario) and "." in dominio and not dominio.startswith(".") and not dominio.endswith(".")


def es_celular_colombiano(texto):
    # Validar que tenga 10 números y empiece por 3
    return len(texto) == 10 and texto.isdigit() and texto.startswith("3")