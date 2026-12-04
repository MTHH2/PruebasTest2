
class Carrito:
    """Carrito de compras que guarda productos, precios y cantidades."""

    def __init__(self):
        # Crear la lista de productos
        self.items = {}

    def agregar(self, nombre, precio, cantidad=1):
        # Validar que la cantidad sea mayor que cero
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")

        # Sumar la cantidad si el producto ya existe
        _, actual = self.items.get(nombre, (precio, 0))
        self.items[nombre] = (precio, actual + cantidad)

    def quitar(self, nombre):
        # Quitar el producto si existe
        self.items.pop(nombre, None)

    def total(self):
        # Calcular el precio de todos los productos
        return sum(precio * cantidad for precio, cantidad in self.items.values())

    def unidades(self):
        # Contar las unidades del carrito
        return sum(cantidad for _, cantidad in self.items.values())
