from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria
from financeiro.aplicacao.manipuladores.registrar_notificacao import RegistrarNotificacao
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.infraestrutura.barramento_memoria import BarramentoMemoria


class LancamentoFake:
    def __init__(self, id):
        self.id = id


class RepositorioFake:
    def __init__(self):
        self.lancamentos = []

    def adicionar(self, lancamento):
        self.lancamentos.append(lancamento)


def test_evento_notifica_multiplos_handlers():
    repositorio = RepositorioFake()
    barramento = BarramentoMemoria()

    auditoria = RegistrarAuditoria()
    notificacao = RegistrarNotificacao()

    barramento.inscrever(LancamentoRegistrado, auditoria)
    barramento.inscrever(LancamentoRegistrado, notificacao)

    registrar = RegistrarLancamento(
        repositorio,
        barramento,
    )

    lancamento = LancamentoFake(1)

    registrar.executar(lancamento)

    assert auditoria.registros == [
        "Lançamento 1 registrado"
    ]

    assert notificacao.notificacoes == [
        "Novo lançamento registrado: 1"
    ]