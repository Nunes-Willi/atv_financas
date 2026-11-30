from financeiro.aplicacao.manipuladores.registrar_auditoria import (
    RegistrarAuditoria,
)
from financeiro.dominio.eventos import LancamentoRegistrado


class LancamentoFake:

    id = 1


def test_registrar_auditoria_registra_evento():

    auditoria = RegistrarAuditoria()
    lancamento = LancamentoFake()

    evento = LancamentoRegistrado(lancamento)

    auditoria(evento)

    assert auditoria.registros == [
        "Lançamento 1 registrado"
    ]