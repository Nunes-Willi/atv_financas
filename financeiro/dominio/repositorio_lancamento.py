from abc import ABC, abstractmethod

from financeiro.dominio.lancamento import Lancamento


class RepositorioLancamento(ABC):

    @abstractmethod
    def adicionar(self, lancamento: Lancamento) -> None:
        pass

    @abstractmethod
    def obter(self, id: int) -> Lancamento:
        pass

    @abstractmethod
    def listar(self) -> list[Lancamento]:
        pass

    @abstractmethod
    def atualizar(self, lancamento: Lancamento) -> None:
        pass