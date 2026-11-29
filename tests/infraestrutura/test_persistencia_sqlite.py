import sqlite3
from datetime import date

from financeiro.dominio.categoria import Categoria
from financeiro.infraestrutura.sqlite import criar_esquema
from financeiro.dominio.lancamento import Lancamento
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite


def test_dados_sobrevivem_ao_reinicio(tmp_path):
    arquivo = tmp_path / "financeiro.db"

    conexao = sqlite3.connect(arquivo)
    criar_esquema(conexao)

    repositorio = RepositorioLancamentoSQLite(conexao)

    lancamento = Lancamento(
        "Salário",
        3000.0,
        date(2026, 11, 1),
        Categoria("Receita"),
    )

    repositorio.adicionar(lancamento)

    id_lancamento = lancamento.id

    conexao.close()

    conexao_nova = sqlite3.connect(arquivo)
    criar_esquema(conexao_nova)

    repositorio_novo = RepositorioLancamentoSQLite(conexao_nova)

    resultado = repositorio_novo.obter(id_lancamento)

    assert resultado.id == id_lancamento
    assert resultado.descricao == "Salário"
    assert resultado.valor == 3000.0
    assert resultado.data == date(2026, 11, 1)
    assert resultado.categoria.nome == "Receita"

    conexao_nova.close()
    
def test_mudanca_sem_atualizar_nao_e_persistida(tmp_path):
    arquivo = tmp_path / "financeiro.db"

    conexao = sqlite3.connect(arquivo)
    criar_esquema(conexao)

    repositorio = RepositorioLancamentoSQLite(conexao)

    lancamento = Lancamento(
        "Salário",
        3000.0,
        date(2026, 11, 1),
        Categoria("Receita"),
    )

    repositorio.adicionar(lancamento)

    lancamento.valor = 5000.0

    resultado = repositorio.obter(lancamento.id)

    assert resultado.valor == 3000.0

    conexao.close()
    
def test_obter_devolve_um_novo_objeto(tmp_path):
    arquivo = tmp_path / "financeiro.db"

    conexao = sqlite3.connect(arquivo)
    criar_esquema(conexao)

    repositorio = RepositorioLancamentoSQLite(conexao)

    lancamento = Lancamento(
        "Salário",
        3000.0,
        date(2026, 11, 1),
        Categoria("Receita"),
    )

    repositorio.adicionar(lancamento)

    resultado = repositorio.obter(lancamento.id)

    assert resultado.id == lancamento.id
    assert resultado.descricao == lancamento.descricao
    assert resultado.valor == lancamento.valor
    assert resultado.data == lancamento.data
    assert resultado.categoria.nome == lancamento.categoria.nome

    assert resultado is not lancamento

    conexao.close()