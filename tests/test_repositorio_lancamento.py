from datetime import date

from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento
from financeiro.repositorio_lancamento_memoria import (
    RepositorioLancamentoMemoria,
)


def criar_lancamento():
    return Lancamento(
        "Salário",
        3000.0,
        date(2026, 11, 1),
        Categoria("Receita"),
    )


def test_adicionar_atribui_id():
    repositorio = RepositorioLancamentoMemoria()

    lancamento = criar_lancamento()

    repositorio.adicionar(lancamento)

    assert lancamento.id == 1


def test_adicionar_dois_lancamentos_atribui_ids_diferentes():
    repositorio = RepositorioLancamentoMemoria()

    lancamento1 = criar_lancamento()
    lancamento2 = criar_lancamento()

    repositorio.adicionar(lancamento1)
    repositorio.adicionar(lancamento2)

    assert lancamento1.id == 1
    assert lancamento2.id == 2


def test_obter_lancamento():
    repositorio = RepositorioLancamentoMemoria()

    lancamento = criar_lancamento()

    repositorio.adicionar(lancamento)

    resultado = repositorio.obter(lancamento.id)

    assert resultado == lancamento


def test_listar_lancamentos():
    repositorio = RepositorioLancamentoMemoria()

    lancamento1 = criar_lancamento()
    lancamento2 = criar_lancamento()

    repositorio.adicionar(lancamento1)
    repositorio.adicionar(lancamento2)

    resultado = repositorio.listar()

    assert len(resultado) == 2
    assert lancamento1 in resultado
    assert lancamento2 in resultado
    
def test_atualizar_lancamento():
    repositorio = RepositorioLancamentoMemoria()

    lancamento = criar_lancamento()

    repositorio.adicionar(lancamento)

    lancamento.descricao = "Salário atualizado"
    lancamento.valor = 3500.0

    repositorio.atualizar(lancamento)

    resultado = repositorio.obter(lancamento.id)

    assert resultado.descricao == "Salário atualizado"
    assert resultado.valor == 3500.0