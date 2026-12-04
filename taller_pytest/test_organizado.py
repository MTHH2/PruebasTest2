import pytest


@pytest.mark.skip(reason="Esta prueba se deja omitida como ejemplo")
def test_prueba_omitida():
    # Esta prueba no se va a ejecutar
    assert 100 == 100


@pytest.mark.xfail(reason="Esta prueba tiene un fallo esperado")
def test_prueba_con_fallo_esperado():
    # Comprobar un resultado que sabemos que falla
    assert 100 == 200


@pytest.mark.lento
def test_prueba_marcada_como_lenta():
    # Comprobar una operación sencilla
    assert 100 + 100 == 200