from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.infraestrutura.barramento_memoria import BarramentoMemoria


class LancamentoFake:
    id = 1


class TestBarramentoMemoria:

    def test_publicar_entrega_evento_ao_manipulador(self):
        barramento = BarramentoMemoria()
        eventos = []

        def manipulador(evento):
            eventos.append(evento)

        barramento.inscrever(
            LancamentoRegistrado,
            manipulador,
        )

        evento = LancamentoRegistrado(LancamentoFake())

        barramento.publicar(evento)

        assert eventos == [evento]

    def test_nao_entrega_evento_de_outro_tipo(self):
        barramento = BarramentoMemoria()
        eventos = []

        def manipulador(evento):
            eventos.append(evento)

        barramento.inscrever(
            LancamentoRegistrado,
            manipulador,
        )

        barramento.publicar("outro evento")

        assert eventos == []

    def test_entrega_para_multiplos_manipuladores(self):
        barramento = BarramentoMemoria()
        eventos_1 = []
        eventos_2 = []

        barramento.inscrever(
            LancamentoRegistrado,
            lambda evento: eventos_1.append(evento),
        )

        barramento.inscrever(
            LancamentoRegistrado,
            lambda evento: eventos_2.append(evento),
        )

        evento = LancamentoRegistrado(LancamentoFake())

        barramento.publicar(evento)

        assert eventos_1 == [evento]
        assert eventos_2 == [evento]

    def test_sem_manipuladores_nao_falha(self):
        barramento = BarramentoMemoria()

        evento = LancamentoRegistrado(LancamentoFake())

        barramento.publicar(evento)