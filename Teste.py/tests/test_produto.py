from Functions.produto import produto
import pytest

@pytest.mark.parametrize("a, b, resultadoEsperado", [
    (3, 5, 15),
    (6, 2, 12),
    ("4", 3, 12),
    (5, "8", 40),
    ("6", "10", 60),
    (5, 2.4, 12),
    (4, "3.5", 14),
    ("4", 3.5, 14),
    ("4", "3.5", 14)
])#Todos os tests parametrizados

# --------Produto(multiplicação)--------
def test_produto(a, b, resultadoEsperado):
    resultado = produto(a, b)
    assert resultado == resultadoEsperado
