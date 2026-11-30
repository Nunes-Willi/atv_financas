from abc import ABC, abstractmethod
from typing import Callable


Manipulador = Callable[[object], None]


class BarramentoEventos(ABC):

    @abstractmethod
    def inscrever(
        self,
        tipo_evento: type,
        manipulador: Manipulador
    ) -> None:
        ...

    @abstractmethod
    def publicar(self, evento: object) -> None:
        ...