import pytest

from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento


class RepositorioFake:

    def __init__(self):
        self.lancamentos = []

    def adicionar(self, lancamento):
        self.lancamentos.append(lancamento)


class ObservadorFake:

    def __init__(self):
        self.lancamentos = []

    def atualizar(self, lancamento):
        self.lancamentos.append(lancamento)


def test_registrar_lancamento_adiciona_no_repositorio():
    repositorio = RepositorioFake()
    registrar = RegistrarLancamento(repositorio)

    lancamento = object()

    registrar.executar(lancamento)

    assert repositorio.lancamentos == [lancamento]


def test_registrar_lancamento_notifica_observador():
    repositorio = RepositorioFake()
    observador = ObservadorFake()

    registrar = RegistrarLancamento(repositorio)
    registrar.adicionar_observador(observador)

    lancamento = object()

    registrar.executar(lancamento)

    assert observador.lancamentos == [lancamento]


def test_registrar_lancamento_notifica_varios_observadores():
    repositorio = RepositorioFake()
    observador1 = ObservadorFake()
    observador2 = ObservadorFake()

    registrar = RegistrarLancamento(repositorio)

    registrar.adicionar_observador(observador1)
    registrar.adicionar_observador(observador2)

    lancamento = object()

    registrar.executar(lancamento)

    assert observador1.lancamentos == [lancamento]
    assert observador2.lancamentos == [lancamento]


def test_registrar_lancamento_remove_observador():
    repositorio = RepositorioFake()
    observador = ObservadorFake()

    registrar = RegistrarLancamento(repositorio)

    registrar.adicionar_observador(observador)
    registrar.remover_observador(observador)

    lancamento = object()

    registrar.executar(lancamento)

    assert observador.lancamentos == []


def test_registrar_lancamento_funciona_sem_observadores():
    repositorio = RepositorioFake()
    registrar = RegistrarLancamento(repositorio)

    lancamento = object()

    registrar.executar(lancamento)

    assert repositorio.lancamentos == [lancamento]
    
class ObservadorQueFalha:

    def atualizar(self, lancamento):
        raise RuntimeError("falhei")


def test_observador_que_falha_impede_os_seguintes():
    repositorio = RepositorioFake()
    registrar = RegistrarLancamento(repositorio)

    observador_depois = ObservadorFake()

    registrar.adicionar_observador(ObservadorQueFalha())
    registrar.adicionar_observador(observador_depois)

    lancamento = object()

    with pytest.raises(RuntimeError, match="falhei"):
        registrar.executar(lancamento)

    assert observador_depois.lancamentos == []
    assert repositorio.lancamentos == [lancamento]