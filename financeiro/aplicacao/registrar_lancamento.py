class RegistrarLancamento:

    def __init__(self, repositorio):
        self._repositorio = repositorio
        self._observadores = []

    def adicionar_observador(self, observador):
        self._observadores.append(observador)

    def remover_observador(self, observador):
        self._observadores.remove(observador)

    def executar(self, lancamento):
        self._repositorio.adicionar(lancamento)
        self._avisar_observadores(lancamento)

    def _avisar_observadores(self, lancamento):
        for observador in self._observadores:
            observador.atualizar(lancamento)