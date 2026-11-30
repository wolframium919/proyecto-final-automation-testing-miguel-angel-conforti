# Pruebas de las operaciones del carrito con una sesión iniciada.
from pages.cart_page import CartPage


def test_agregar_producto_al_carrito(inventario):
    """Agrega un producto y verifica que en el carrito aparezca con el mismo nombre y precio."""
    # Conservar nombre y precio para verificar que el carrito muestre el producto correcto.
    nombre = inventario.nombre_primer_producto()
    precio = inventario.precio_primer_producto()

    inventario.agregar_primer_producto()
    assert inventario.cantidad_en_carrito() == "1"

    inventario.ir_al_carrito()
    carrito = CartPage(inventario.driver)
    carrito.esta_cargada()
    assert carrito.nombre_item() == nombre
    assert carrito.precio_item() == precio


def test_remover_producto_del_carrito(inventario):
    """Agrega un producto, lo quita desde el carrito y verifica que quede vacío."""
    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()

    carrito = CartPage(inventario.driver)
    carrito.esta_cargada()
    carrito.remover_item()
    assert carrito.cantidad_items() == 0
