import pytest
from dataclasses import FrozenInstanceError

from financeiro.dominio.eventos import LancamentoRegistrado


class LancamentoFake:

    id = 1


class TestLancamentoRegistrado:

    def test_criar_evento(self):
        lancamento = LancamentoFake()

        evento = LancamentoRegistrado(lancamento)

        assert evento.lancamento == lancamento

    def test_evento_e_imutavel(self):
        evento = LancamentoRegistrado(LancamentoFake())

        with pytest.raises(FrozenInstanceError):
            evento.lancamento = LancamentoFake()