def test_validar_pedido_valor_negativo():
    assert validar_pedido("bolo", 2, -5) == "Pedido inválido"