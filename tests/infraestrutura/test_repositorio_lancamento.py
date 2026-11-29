from datetime import date
import sqlite3

import pytest

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite
from financeiro.infraestrutura.sqlite import criar_esquema


def criar_lancamento():
    return Lancamento(
        "Salário",
        3000.0,
        date(2026, 11, 1),
        Categoria("Receita"),
    )


@pytest.fixture(params=["memoria", "sqlite"])
def repositorio(request):
    if request.param == "memoria":
        return RepositorioLancamentoMemoria()

    conexao = sqlite3.connect(":memory:")
    criar_esquema(conexao)

    return RepositorioLancamentoSQLite(conexao)


def test_adicionar_atribui_id(repositorio):
    lancamento = criar_lancamento()

    repositorio.adicionar(lancamento)

    assert lancamento.id == 1


def test_adicionar_dois_lancamentos_atribui_ids_diferentes(repositorio):
    lancamento1 = criar_lancamento()
    lancamento2 = criar_lancamento()

    repositorio.adicionar(lancamento1)
    repositorio.adicionar(lancamento2)

    assert lancamento1.id == 1
    assert lancamento2.id == 2


def test_obter_lancamento(repositorio):
    lancamento = criar_lancamento()

    repositorio.adicionar(lancamento)

    resultado = repositorio.obter(lancamento.id)

    assert resultado.id == lancamento.id
    assert resultado.descricao == lancamento.descricao
    assert resultado.valor == lancamento.valor
    assert resultado.data == lancamento.data
    assert resultado.categoria.nome == lancamento.categoria.nome


def test_listar_lancamentos(repositorio):
    lancamento1 = criar_lancamento()
    lancamento2 = Lancamento(
        "Aluguel",
        1200.0,
        date(2026, 11, 5),
        Categoria("Despesa"),
    )

    repositorio.adicionar(lancamento1)
    repositorio.adicionar(lancamento2)

    resultado = repositorio.listar()

    assert len(resultado) == 2
    assert resultado[0].id == 1
    assert resultado[1].id == 2


def test_atualizar_lancamento(repositorio):
    lancamento = criar_lancamento()

    repositorio.adicionar(lancamento)

    lancamento.descricao = "Salário atualizado"
    lancamento.valor = 3500.0

    repositorio.atualizar(lancamento)

    resultado = repositorio.obter(lancamento.id)

    assert resultado.descricao == "Salário atualizado"
    assert resultado.valor == 3500.0