def test_catalogo_muestra_productos(inventario):
    assert inventario.cantidad_productos() > 0
    assert inventario.nombre_primer_producto() != ""
    assert inventario.precio_primer_producto().startswith("$")


def test_ordenar_precio_menor_a_mayor(inventario):
    inventario.ordenar_por("lohi")
    precios = inventario.obtener_precios()
    assert precios == sorted(precios)
