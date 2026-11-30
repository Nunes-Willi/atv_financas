from abc import ABC, abstractmethod

from financeiro.dominio.lancamento import Lancamento


class ObsLancamento(ABC):

    @abstractmethod
    def atualizar(self, lancamento: Lancamento) -> None:
        ...