from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria
from financeiro.dominio.eventos import LancamentoRegistrado


class LancamentoFake:
    def __init__(self, id):
        self.id = id


def test_registrar_auditoria_registra_lancamento():
    auditoria = RegistrarAuditoria()
    lancamento = LancamentoFake(1)
    evento = LancamentoRegistrado(lancamento)

    auditoria(evento)

    assert auditoria.registros == [
        "Lançamento 1 registrado"
    ]


def test_registrar_auditoria_registra_varios_lancamentos():
    auditoria = RegistrarAuditoria()

    lancamento1 = LancamentoFake(1)
    lancamento2 = LancamentoFake(2)

    auditoria(LancamentoRegistrado(lancamento1))
    auditoria(LancamentoRegistrado(lancamento2))

    assert auditoria.registros == [
        "Lançamento 1 registrado",
        "Lançamento 2 registrado",
    ]