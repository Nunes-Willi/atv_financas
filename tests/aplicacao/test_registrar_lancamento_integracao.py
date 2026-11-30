from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria

from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.infraestrutura.barramento_memoria import BarramentoMemoria



class RepositorioFake:

    def __init__(self):
        self.lancamentos = []

    def adicionar(self, lancamento):
        self.lancamentos.append(lancamento)


class LancamentoFake:

    id = 1


def test_registrar_lancamento_notifica_registrar_auditoria():
    repositorio = RepositorioFake()
    barramento = BarramentoMemoria()
    auditoria = RegistrarAuditoria()

    barramento.inscrever(
        LancamentoRegistrado,
        auditoria,
    )

    registrar = RegistrarLancamento(
        repositorio,
        barramento,
    )

    lancamento = LancamentoFake()

    registrar.executar(lancamento)

    assert auditoria.registros == [
        "Lançamento 1 registrado"
    ]