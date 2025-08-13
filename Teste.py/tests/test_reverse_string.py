from Functions.reverse_string import reverse_string
import pytest

@pytest.mark.parametrize("s, esperado", [
    ("anotaram adatada maratona", "anotaram adatada maratona"),
    ("luzazul", "luzazul"),
    ("arvore genealogica", "acigolaeneg erovra")
    ])#Todos os tests parametrizados
        
def test_string_reversa(s, esperado):
    resultado = reverse_string(s)
    assert esperado == resultado
