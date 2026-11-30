from financeiro.aplicacao.registrar_auditoria import RegistrarAuditoria


class LancamentoFake:

    def __init__(self, id):
        self.id = id


def test_registrar_auditoria_registra_lancamento():
    auditoria = RegistrarAuditoria()
    lancamento = LancamentoFake(1)

    auditoria.atualizar(lancamento)

    assert auditoria.registros == [
        "Lançamento 1 registrado"
    ]


def test_registrar_auditoria_registra_varios_lancamentos():
    auditoria = RegistrarAuditoria()

    lancamento1 = LancamentoFake(1)
    lancamento2 = LancamentoFake(2)

    auditoria.atualizar(lancamento1)
    auditoria.atualizar(lancamento2)

    assert auditoria.registros == [
        "Lançamento 1 registrado",
        "Lançamento 2 registrado"
    ]