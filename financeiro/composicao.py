
import sqlite3
from dataclasses import dataclass
import logging
from typing import Callable

from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.aplicacao.listar_lancamentos import ListarLancamentos
from financeiro.aplicacao.barramento_eventos import Manipulador
from financeiro.aplicacao.decoradores.com_log import ComLog

from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria
from financeiro.aplicacao.manipuladores.registrar_notificacao import RegistrarNotificacao
from financeiro.aplicacao.manipuladores.alerta_meta import AlertaMetaEstourada

from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.meta import Meta

from financeiro.infraestrutura.importador_banco import CriadorImportador
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite
from financeiro.infraestrutura.sqlite import criar_esquema
from financeiro.infraestrutura.barramento_memoria import BarramentoMemoria


@dataclass
class Aplicacao:
    importar_extrato: ComLog
    registrar_lancamento: RegistrarLancamento
    barramento: BarramentoMemoria
    listar_lancamentos: ListarLancamentos
    auditoria: RegistrarAuditoria
    notificacao: RegistrarNotificacao
    alerta_meta: AlertaMetaEstourada


def montar_aplicacao(
    armazenamento: str = "sqlite",
    caminho_banco: str = ":memory:",
    registrar: Callable[[str], None] | None = None,
) -> Aplicacao:

    if registrar is None:
        registrar = logging.getLogger("financeiro").warning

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

    auditoria = RegistrarAuditoria()
    notificacao = RegistrarNotificacao()

    meta_alimentacao = Meta(
        categoria=Categoria("Alimentacao"),
        limite=500.00,
    )

    alerta_meta = AlertaMetaEstourada(meta_alimentacao)

    def registrar_falha(evento, manipulador, erro):
        mensagem = (
            f"FALHA: {_nome_de(manipulador)} "
            f"não tratou {type(evento).__name__} "
            f"({type(erro).__name__}: {erro})"
        )

        auditoria.registros.append(mensagem)
        registrar(mensagem)

    barramento = BarramentoMemoria(ao_falhar=registrar_falha)

    registrar_lancamento = RegistrarLancamento(repositorio, barramento)

    barramento.inscrever(LancamentoRegistrado, auditoria)
    barramento.inscrever(LancamentoRegistrado, notificacao)
    barramento.inscrever(LancamentoRegistrado, alerta_meta)

    listar_lancamentos = ListarLancamentos(repositorio)

    importar_extrato = ComLog(
        caso_de_uso=ImportarExtrato(
            criador_importador,
            repositorio,
        ),
        registrar=registrar,
    )

    return Aplicacao(
        importar_extrato=importar_extrato,
        registrar_lancamento=registrar_lancamento,
        listar_lancamentos=listar_lancamentos,
        barramento=barramento,
        auditoria=auditoria,
        notificacao=notificacao,
        alerta_meta=alerta_meta,
    )


def _nome_de(manipulador: Manipulador) -> str:
    return getattr(
        manipulador,
        "__name__",
        type(manipulador).__name__,
    )
