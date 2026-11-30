from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.dominio.eventos import LancamentoRegistrado


class RepositorioFake:

    def __init__(self):
        self.lancamentos = []

    def adicionar(self, lancamento):
        self.lancamentos.append(lancamento)


class BarramentoFake:

    def __init__(self):
        self.eventos = []

    def publicar(self, evento):
        self.eventos.append(evento)


def test_registrar_lancamento_adiciona_no_repositorio():
    repositorio = RepositorioFake()
    barramento = BarramentoFake()

    registrar = RegistrarLancamento(
        repositorio,
        barramento,
    )

    lancamento = object()

    registrar.executar(lancamento)

    assert repositorio.lancamentos == [lancamento]


def test_registrar_lancamento_publica_evento():
    repositorio = RepositorioFake()
    barramento = BarramentoFake()

    registrar = RegistrarLancamento(
        repositorio,
        barramento,
    )

    lancamento = object()

    registrar.executar(lancamento)

    assert barramento.eventos == [
        LancamentoRegistrado(lancamento)
    ]


def test_registrar_lancamento_salva_antes_de_publicar():
    ordem = []

    class Repositorio:
        def adicionar(self, lancamento):
            ordem.append("repositorio")

    class Barramento:
        def publicar(self, evento):
            ordem.append("barramento")

    registrar = RegistrarLancamento(
        Repositorio(),
        Barramento(),
    )

    registrar.executar(object())

    assert ordem == [
        "repositorio",
        "barramento",
    ]