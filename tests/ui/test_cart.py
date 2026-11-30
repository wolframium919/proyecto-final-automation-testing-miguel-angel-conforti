from pages.cart_page import CartPage


def test_agregar_producto_al_carrito(inventario):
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
    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()

    carrito = CartPage(inventario.driver)
    carrito.esta_cargada()
    carrito.remover_item()
    assert carrito.cantidad_items() == 0
