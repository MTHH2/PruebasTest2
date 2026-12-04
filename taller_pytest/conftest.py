
import pytest

from carrito import Carrito


@pytest.fixture
def carrito_vacio():
    # Retornar un carrito nuevo
    return Carrito()


@pytest.fixture
def carrito_con_dos_productos():
    # Crear un carrito con dos productos
    carrito = Carrito()
    carrito.agregar("Concentrado", 100000, 2)
    carrito.agregar("Pelota", 15000, 1)

    # Retornar el carrito preparado
    return carrito

@pytest.fixture
def carrito_con_descuento_pendiente():
    # Crear un carrito con un producto de 80000
    carrito = Carrito()
    carrito.agregar("Producto", 80000, 1)

    # Retornar el carrito preparado
    return carrito