from financeiro.aplicacao.obs_lancamento import ObsLancamento


class RegistrarAuditoria(ObsLancamento):

    def __init__(self):
        self.registros = []

    def atualizar(self, lancamento) -> None:
        self.registros.append(
            f"Lançamento {lancamento.id} registrado"
        )