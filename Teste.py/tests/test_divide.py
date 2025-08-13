from Functions.divide import divide
import pytest

@pytest.mark.parametrize("a, b, esperado", [
    (8, 4, 2),
    (16, 2, 8),
    (121, 11, 11),
    (500, 20, 25)
])#Todos os tests parametrizados

#--------------divisão----------------

def test_divisao(a, b, esperado):
    resultado = divide(a, b)
    assert esperado == resultado
