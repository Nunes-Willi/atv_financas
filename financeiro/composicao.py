import sqlite3
from dataclasses import dataclass

from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.infraestrutura.importador_banco import CriadorImportador
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite
from financeiro.infraestrutura.sqlite import criar_esquema
from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.infraestrutura.barramento_memoria import BarramentoMemoria
from financeiro.aplicacao.manipuladores.registrar_notificacao import  RegistrarNotificacao



@dataclass
class Aplicacao:
    importar_extrato: ImportarExtrato
    registrar_lancamento: RegistrarLancamento
    barramento: BarramentoMemoria
    auditoria: RegistrarAuditoria
    notificacao: RegistrarNotificacao


def montar_aplicacao(
    armazenamento: str = "sqlite",
    caminho_banco: str = ":memory:"
) -> Aplicacao:

    if armazenamento == "memoria":
        repositorio = RepositorioLancamentoMemoria()

    elif armazenamento == "sqlite":
        conexao = sqlite3.connect(caminho_banco)
        criar_esquema(conexao)
        repositorio = RepositorioLancamentoSQLite(conexao)

    else:
        raise ValueError(
            f"Armazenamento desconhecido: {armazenamento}"
        )

    criador_importador = CriadorImportador()
    barramento = BarramentoMemoria()
    
    registrar_lancamento = RegistrarLancamento(repositorio, barramento)

    auditoria = RegistrarAuditoria()
    notificacao = RegistrarNotificacao()

    barramento.inscrever(LancamentoRegistrado, auditoria)
    barramento.inscrever(LancamentoRegistrado, notificacao)

    return Aplicacao(
        importar_extrato=ImportarExtrato(
            criador_importador,
            repositorio,
        ),
        registrar_lancamento=registrar_lancamento,
        barramento=barramento,
        auditoria=auditoria,
        notificacao=notificacao,
    )