# Pruebas de la página de productos. Usan el fixture "inventario" (ya logueado).


def test_catalogo_muestra_productos(inventario):
    """Verifica que el catálogo tenga productos con nombre y precio."""
    assert inventario.cantidad_productos() > 0
    assert inventario.nombre_primer_producto() != ""
    assert inventario.precio_primer_producto().startswith("$")


def test_ordenar_precio_menor_a_mayor(inventario):
    """Ordena por precio ascendente y compara contra la misma lista ordenada en Python."""
    inventario.ordenar_por("lohi")
    precios = inventario.obtener_precios()
    assert precios == sorted(precios)
