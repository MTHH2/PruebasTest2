
import pytest


def test_carrito_nuevo_esta_vacio(carrito_vacio):
    # Comprobar que el carrito inicia vacío
    assert carrito_vacio.total() == 0
    assert carrito_vacio.unidades() == 0


def test_agregar_suma_unidades(carrito_vacio):
    # Agregar tres unidades de un producto
    carrito_vacio.agregar("Pelota", 15000, 3)

    # Comprobar las unidades y el total
    assert carrito_vacio.unidades() == 3
    assert carrito_vacio.total() == 45000


def test_agregar_el_mismo_producto_acumula(carrito_con_dos_productos):
    # Agregar más unidades de un producto existente
    carrito_con_dos_productos.agregar("Pelota", 15000, 2)

    # Comprobar la cantidad acumulada
    assert carrito_con_dos_productos.unidades() == 5


def test_total_con_dos_productos(carrito_con_dos_productos):
    # Comprobar el total de los productos
    assert carrito_con_dos_productos.total() == 215000


def test_quitar_producto(carrito_con_dos_productos):
    # Quitar el concentrado del carrito
    carrito_con_dos_productos.quitar("Concentrado")

    # Comprobar el nuevo total
    assert carrito_con_dos_productos.total() == 15000


def test_quitar_producto_inexistente_no_falla(carrito_vacio):
    # Intentar quitar un producto que no existe
    carrito_vacio.quitar("Nada")

    # Comprobar que el carrito sigue vacío
    assert carrito_vacio.unidades() == 0


@pytest.mark.parametrize("cantidad", [0, -1, -10])
def test_cantidad_invalida(carrito_vacio, cantidad):
    # Comprobar que no se acepten cantidades inválidas
    with pytest.raises(ValueError):
        carrito_vacio.agregar("Pelota", 15000, cantidad)
def test_carrito_grande_tiene_el_total_esperado(carrito_vacio):
    # Agregar diez productos con precios diferentes
    for precio in range(1000, 10001, 1000):
        carrito_vacio.agregar(f"Producto {precio}", precio)

    # Comprobar las unidades y el total
    assert carrito_vacio.unidades() == 10
    assert carrito_vacio.total() == 55000

def test_carrito_con_descuento_pendiente(carrito_con_descuento_pendiente):
    # Comprobar el total del carrito
    assert carrito_con_descuento_pendiente.total() == 80000
