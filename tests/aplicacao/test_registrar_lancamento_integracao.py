from financeiro.aplicacao.registrar_auditoria import RegistrarAuditoria
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento


class RepositorioFake:

    def __init__(self):
        self.lancamentos = []

    def adicionar(self, lancamento):
        self.lancamentos.append(lancamento)


class LancamentoFake:

    def __init__(self, id):
        self.id = id


def test_registrar_lancamento_notifica_registrar_auditoria():
    repositorio = RepositorioFake()
    auditoria = RegistrarAuditoria()

    registrar = RegistrarLancamento(repositorio)
    registrar.adicionar_observador(auditoria)

    lancamento = LancamentoFake(1)

    registrar.executar(lancamento)

    assert repositorio.lancamentos == [lancamento]
    assert auditoria.registros == [
        "Lançamento 1 registrado"
    ]