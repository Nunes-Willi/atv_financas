from financeiro.composicao import montar_aplicacao


def test_monta_aplicacao():
    app = montar_aplicacao()

    assert app.importar_extrato is not None
    assert app.registrar_lancamento is not None
    assert app.listar_lancamentos is not None