from Functions.soma import soma
import pytest

@pytest.mark.parametrize("a, b, resultadoEsperado", [
    (4, 4, 8),
    (0.5, 0.25, 0),
    (0.8, 0.76, 2),
    ("1", "2", 3),
    ("1", 2, 3),
    (1, "2", 3),
    ("1.4", "2.75", 4),
    ("1.4", 2.75, 4),
    (1, 2.75, 4),
    (1.4, "2.75", 4),
    (2.51, "0.51", 4)
])#Todos os tests parametrizados

def test_soma_int(a, b, resultadoEsperado):
    resultado = soma(a,b)
    assert resultado == resultadoEsperado

