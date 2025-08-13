from Functions.is_prime import is_prime
import pytest

@pytest.mark.parametrize("n, esperado", [
    (5, True),
    (9, True),
    (-4, False),
    (0, False),
    (27, False)
])#Todos os tests parametrizados
#--------Numero primo--------

def test_N_Primo(n, esperado):
    resultado = is_prime(n)
    assert esperado == resultado