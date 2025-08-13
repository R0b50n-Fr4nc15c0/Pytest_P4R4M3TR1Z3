from Functions.count_word_occurrences import count_word_occurrences
import pytest

@pytest.mark.parametrize("text, word, esperado", [
    ("Bom dia, boa tarde ou boa noite", "boa", 2),
    ("Bom dia, boa tarde ou boa noite", "ou", 1),
    ("mey day! mey day!\nPiloto Falcão na escuta, aqui quem fala e o Piloto Pombo.", "mey", 2),
    ("mey day! mey day!\nPiloto Falcão na escuta, aqui quem fala e o Piloto Pombo.", "day!", 2),
    ("mey day! mey day!\nPiloto Falcão na escuta, aqui quem fala e o Piloto Pombo.", "Piloto", 2),
    ("ei ei ei parado ai!", "ei", 3)
])#Todos os tests parametrizados

#---------contagem de palavras---------

def test_count_word(text, word, esperado):
    resultado = count_word_occurrences(text, word)
    assert esperado == resultado

