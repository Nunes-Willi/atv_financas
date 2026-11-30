from financeiro.dominio.eventos import LancamentoRegistrado


class RegistrarNotificacao:
    def __init__(self):
        self.notificacoes = []

    def __call__(self, evento: LancamentoRegistrado) -> None:
        self.notificacoes.append(
            f"Novo lançamento registrado: {evento.lancamento.id}"
        )