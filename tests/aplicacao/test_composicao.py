
from financeiro.composicao import montar_aplicacao
from financeiro.aplicacao.decoradores.com_log import ComLog


def test_monta_aplicacao():
    app = montar_aplicacao()

    assert app.importar_extrato is not None
    assert app.registrar_lancamento is not None
    assert app.listar_lancamentos is not None


def test_monta_aplicacao_utiliza_decorador_com_log():
    app = montar_aplicacao()

    assert isinstance(app.importar_extrato, ComLog)
