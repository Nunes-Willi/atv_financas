from datetime import date

from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.categoria import Categoria

class ImportadorFake:

    def importar(self, caminho):
        return [
                Lancamento(
                "Lançamento de teste",
                100.0,
                date(2026, 11, 28),
                Categoria("Teste"),
            )]


class CriadorImportadorFake:

    def criar(self, banco):
        return ImportadorFake()


class TestImportarExtrato:

    def test_importar(self):
        criador = CriadorImportadorFake()
        repositorio = RepositorioLancamentoMemoria()
        servico = ImportarExtrato(criador, repositorio)

        resultado = servico.executar("BANCO_X","arquivo.csv")

        assert resultado[0].descricao == "Lançamento de teste"

        assert len(repositorio.listar()) == 1
        assert repositorio.listar()[0].descricao == "Lançamento de teste"

    def test_recebe_criador_importador(self):
        criador = CriadorImportadorFake()
        repositorio = RepositorioLancamentoMemoria()
        servico = ImportarExtrato(criador, repositorio)

        assert servico.criador_importador is criador