from financeiro.aplicacao.barramento_eventos import BarramentoEventos, Manipulador


class BarramentoMemoria(BarramentoEventos):

    def __init__(self) -> None:
        self._manipuladores: dict[type, list[Manipulador]] = {}

    def inscrever(
        self,
        tipo_evento: type,
        manipulador: Manipulador
    ) -> None:
        self._manipuladores.setdefault(tipo_evento, []).append(
            manipulador
        )

    def publicar(self, evento: object) -> None:
        for manipulador in list(
            self._manipuladores.get(type(evento), [])
        ):
            manipulador(evento)