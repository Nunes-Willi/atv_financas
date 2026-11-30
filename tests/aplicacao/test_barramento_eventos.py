from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.infraestrutura.barramento_memoria import BarramentoMemoria
import pytest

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
        
class EventoTeste:
    pass


def test_sem_ao_falhar_propaga_excecao():
    barramento = BarramentoMemoria()

    def manipulador_com_erro(evento):
        raise ValueError("Falha no manipulador")

    executados = []

    def segundo_manipulador(evento):
        executados.append(evento)

    barramento.inscrever(EventoTeste, manipulador_com_erro)
    barramento.inscrever(EventoTeste, segundo_manipulador)

    with pytest.raises(ValueError, match="Falha no manipulador"):
        barramento.publicar(EventoTeste())

    assert executados == []


def test_com_ao_falhar_continua_executando_manipuladores():
    falhas = []
    executados = []

    def registrar_falha(evento, manipulador, erro):
        falhas.append((evento, manipulador, erro))

    barramento = BarramentoMemoria(ao_falhar=registrar_falha)

    def manipulador_com_erro(evento):
        raise ValueError("Falha no manipulador")

    def segundo_manipulador(evento):
        executados.append(evento)

    barramento.inscrever(EventoTeste, manipulador_com_erro)
    barramento.inscrever(EventoTeste, segundo_manipulador)

    evento = EventoTeste()
    barramento.publicar(evento)

    assert len(falhas) == 1
    assert falhas[0][0] is evento
    assert isinstance(falhas[0][2], ValueError)
    assert executados == [evento]