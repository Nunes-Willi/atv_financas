from financeiro.aplicacao.manipuladores.registrar_notificacao import RegistrarNotificacao
from financeiro.dominio.eventos import LancamentoRegistrado


class LancamentoFake:
    def __init__(self, id):
        self.id = id


def test_registrar_notificacao():
    notificacao = RegistrarNotificacao()
    lancamento = LancamentoFake(1)
    evento = LancamentoRegistrado(lancamento)

    notificacao(evento)

    assert notificacao.notificacoes == [
        "Novo lançamento registrado: 1"
    ]