from financeiro.composicao import montar_aplicacao


def test_monta_aplicacao():
    app = montar_aplicacao()

    assert app.importar_extrato is not None