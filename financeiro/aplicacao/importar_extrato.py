from financeiro.aplicacao.fabrica_importador import FabricaImportador
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class ImportarExtrato:

    def __init__(
        self,
        criador_importador: FabricaImportador,
        repositorio: RepositorioLancamento
    ):
        self.criador_importador = criador_importador
        self.repositorio = repositorio

    def executar(self, banco, caminho):
        importador = self.criador_importador.criar(banco)

        lancamentos = importador.importar(caminho)

        for lancamento in lancamentos:
            self.repositorio.adicionar(lancamento)

        return lancamentos