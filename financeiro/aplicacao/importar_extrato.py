from financeiro.infraestrutura.importador_banco import CriadorImportador
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria


class ImportarExtrato:

    def __init__(self, criador_importador, repositorio):
        self.criador_importador = criador_importador
        self.repositorio = repositorio

    def importar(self, banco, caminho):
        importador = self.criador_importador.criar(banco)
        
        lancamentos = importador.importar(caminho)
        
        for lancamento in lancamentos:
            self.repositorio.adicionar(lancamento)

        return lancamentos


def montar_aplicacao():

    criador_importador = CriadorImportador()
    repositorio = RepositorioLancamentoMemoria()

    servico = ImportarExtrato(
        criador_importador,
        repositorio
    )

    return servico