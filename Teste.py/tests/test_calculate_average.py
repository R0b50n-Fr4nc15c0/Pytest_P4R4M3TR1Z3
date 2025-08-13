from Functions.calculate_average import calculate_average
import pytest

@pytest.mark.parametrize("numbers, esperado", [
    ((6 ,8 ,7), 7),
    ((4, 7, 9, 9), 7.25),
    ((6, 9.5, 8.5), 8),
    ((6, 6, 8, 8), 7)
])#Todos os tests parametrizados

#---------Calcular a media-----------

def test_Media(numbers, esperado):
    resultado = calculate_average(numbers)
    assert esperado == resultado