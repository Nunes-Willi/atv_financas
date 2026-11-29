from typing import Protocol

from financeiro.dominio.lancamento import Lancamento


class Importador(Protocol):

    def importar(self, caminho: str) -> list[Lancamento]:
        ...


class FabricaImportador(Protocol):

    def criar(self, banco: str) -> Importador:
        ...
        