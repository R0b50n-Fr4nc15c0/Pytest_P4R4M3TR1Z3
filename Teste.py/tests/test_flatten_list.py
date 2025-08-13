from Functions.flatten_list import flatten_list
import pytest

@pytest.mark.parametrize("nested_list, esperado", [
    (([1 ,2 ,3], [4 ,5 ,6 ,7], [8 ,9 ,10 ,11 ,12]), [1 ,2 ,3 ,4 ,5 ,6 ,7 ,8 ,9 ,10 ,11 ,12]),
    (([2 ,4 ,6 ,8 ,10], [12 ,14 ,16 ,18, 20]), [2 ,4 ,6 ,8 ,10 ,12 ,14 ,16 ,18 ,20]),
    (([10 ,9 ,8], [7 ,6 ,5 ,4 ,3], [2 ,1 ,0]), [10 ,9 ,8 ,7 ,6 ,5 ,4 ,3 ,2 ,1 ,0]),
    (([7 ,6 ,5 ,4 ,3], [2 ,1 ,0], [10 ,9 ,8]), [7 ,6 ,5 ,4 ,3 ,2 ,1 ,0 ,10 ,9 ,8])
])#Todos os tests parametrizados

def test_flatten(nested_list, esperado):
    resultado = flatten_list(nested_list)
    assert esperado == resultado
