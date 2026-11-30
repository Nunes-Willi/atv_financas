from datetime import date
from decimal import Decimal

from financeiro.aplicacao.listar_lancamentos import ListarLancamentos
from financeiro.dominio.lancamento import Lancamento


class RepositorioFake:
    def __init__(self, lancamentos):
        self._lancamentos = lancamentos

    def listar(self):
        return self._lancamentos


def test_listar_lancamentos():
    lancamento = Lancamento(
        categoria="Alimentação",
        descricao="Mercado",
        valor=Decimal("100.00"),
        data=date(2026, 1, 1),
    )

    repositorio = RepositorioFake([lancamento])
    caso_de_uso = ListarLancamentos(repositorio)

    resultado = caso_de_uso.executar()

    assert resultado == [lancamento]