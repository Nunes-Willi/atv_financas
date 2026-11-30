from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class ListarLancamentos:
    def __init__(self, repositorio: RepositorioLancamento):
        self._repositorio = repositorio

    def executar(self):
        return self._repositorio.listar()