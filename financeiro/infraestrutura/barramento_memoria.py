from typing import Callable

from financeiro.aplicacao.barramento_eventos import (
    BarramentoEventos,
    Manipulador,
)


AoFalhar = Callable[[object, Manipulador, Exception], None]


class BarramentoMemoria(BarramentoEventos):

    def __init__(self, ao_falhar: AoFalhar | None = None):
        self._manipuladores: dict[type, list[Manipulador]] = {}
        self._ao_falhar = ao_falhar

    def inscrever(
        self,
        tipo_evento: type,
        manipulador: Manipulador,
    ) -> None:
        if tipo_evento not in self._manipuladores:
            self._manipuladores[tipo_evento] = []

        self._manipuladores[tipo_evento].append(manipulador)

    def publicar(self, evento: object) -> None:
        manipuladores = list(
            self._manipuladores.get(type(evento), [])
        )

        for manipulador in manipuladores:
            try:
                manipulador(evento)
            except Exception as erro:
                if self._ao_falhar is None:
                    raise

                self._ao_falhar(evento, manipulador, erro)