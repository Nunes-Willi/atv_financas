
import pytest

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.meta import Meta


def test_criar_meta():
    categoria = Categoria("Alimentacao")

    meta = Meta(categoria, 500.00)

    assert meta.categoria == categoria
    assert meta.limite == 500.00


def test_meta_estourada():
    meta = Meta(Categoria("Alimentacao"), 500.00)

    assert meta.verificar(600.00) is True


def test_meta_nao_estourada():
    meta = Meta(Categoria("Alimentacao"), 500.00)

    assert meta.verificar(400.00) is False


def test_meta_no_limite_nao_esta_estourada():
    meta = Meta(Categoria("Alimentacao"), 500.00)

    assert meta.verificar(500.00) is False


def test_limite_deve_ser_positivo():
    with pytest.raises(ValueError):
        Meta(Categoria("Alimentacao"), 0)
