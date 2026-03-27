from calculadora import calcular_total, validar_pedido



def test_calcular_total():
    assert calcular_total(5, 4) == 20

def test_calcular_total_outro():
    assert calcular_total(2, 3) == 6

def test_validar_pedido_valido():
    assert validar_pedido("lanche", 2, 10) == "Pedido válido"

def test_validar_pedido_item_vazio():
    assert validar_pedido("", 2, 10) == "Pedido inválido"

def test_validar_pedido_quantidade_zero():
    assert validar_pedido("suco", 0, 5) == "Pedido inválido"


# TESTE ERRADO (PROPOSITAL)
def test_calcular_total_errado():
    assert calcular_total(2, 2) == 5 

