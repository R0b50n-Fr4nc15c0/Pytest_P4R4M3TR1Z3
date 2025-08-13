from Functions.authenticate_user import authenticate_user
import pytest

@pytest.mark.parametrize("username, password, esperado", [
    ("admin", "1234" ,True),
    ("Admin", "1234" ,False),
    ("admin", "1224" ,False)
])#Todos os tests parametrizados

def test_Autenticar(username, password, esperado):
    resultado = authenticate_user(username, password)
    assert esperado == resultado