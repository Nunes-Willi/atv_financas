from financeiro.aplicacao.barramento_eventos import BarramentoEventos
from financeiro.dominio.eventos import LancamentoRegistrado

class RegistrarLancamento:

    def __init__(
        self,
        repositorio,
        barramento: BarramentoEventos,
    ):
        self._repositorio = repositorio
        self._barramento = barramento

    def executar(self, lancamento):
        self._repositorio.adicionar(lancamento)

        self._barramento.publicar(
            LancamentoRegistrado(lancamento)
        )