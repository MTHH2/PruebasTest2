def clasificar_nota(nota):
    # Validar que la nota esté entre 0 y 5
    if not 0 <= nota <= 5:
        raise ValueError("La nota debe estar entre 0.0 y 5.0.")

    # Revisar si la nota es mayor a 3
    if nota > 3.0:
        return "Aprobado"

    return "No aprobado"