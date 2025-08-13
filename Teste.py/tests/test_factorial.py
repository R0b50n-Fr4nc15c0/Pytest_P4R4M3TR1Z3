from Functions.factorial import factorial
import pytest

@pytest.mark.parametrize("n, esperado", [
    (0, 1),
    (1, 1),
    (2, 2),
    (3, 6),
    (4, 24)
])#Todos os tests parametrizados

def test_factorial(n, esperado):
    resultado = factorial(n)
    assert esperado == resultado

