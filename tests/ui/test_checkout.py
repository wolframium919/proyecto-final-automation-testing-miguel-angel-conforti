# Prueba del proceso de compra hasta la confirmación.
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout_completo(inventario):
    """Flujo completo: agregar producto, carrito, checkout y confirmación."""
    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()

    carrito = CartPage(inventario.driver)
    carrito.esta_cargada()
    carrito.ir_a_checkout()

    checkout = CheckoutPage(inventario.driver)
    checkout.completar_datos("Miguel", "Conforti", "1000")
    checkout.finalizar_compra()
    # Verificar el mensaje que muestra el sitio al finalizar la compra.
    assert checkout.obtener_mensaje_exito() == "Thank you for your order!"
