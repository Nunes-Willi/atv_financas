import sqlite3
from dataclasses import dataclass

from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.infraestrutura.importador_banco import CriadorImportador
from financeiro.infraestrutura.repositorio_lancamento_sqlite import (
    RepositorioLancamentoSQLite,
)
from financeiro.infraestrutura.sqlite import criar_esquema


@dataclass
class Aplicacao:
    importar_extrato: ImportarExtrato


def montar_aplicacao(caminho_banco: str = ":memory:") -> Aplicacao:
    conexao = sqlite3.connect(caminho_banco)

    criar_esquema(conexao)

    repositorio = RepositorioLancamentoSQLite(conexao)
    criador_importador = CriadorImportador()

    return Aplicacao(
        importar_extrato=ImportarExtrato(
            criador_importador,
            repositorio,
        )
    )