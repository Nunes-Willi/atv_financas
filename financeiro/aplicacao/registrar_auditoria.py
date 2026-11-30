from financeiro.dominio.eventos import LancamentoRegistrado


class RegistrarAuditoria:

    def __init__(self):
        self.registros = []

    def __call__(self, evento: LancamentoRegistrado) -> None:
        self.registros.append(
            f"Lançamento {evento.lancamento.id} registrado"
        )