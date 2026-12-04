def clasificar_nota(nota):
    # Validar que la nota esté entre 0 y 5
    if not 0 <= nota <= 5:
        raise ValueError("La nota debe estar entre 0.0 y 5.0.")

    # Aprobar las notas desde 3.0
    if nota >= 3.0:
        return "Aprobado"

    return "No aprobado"