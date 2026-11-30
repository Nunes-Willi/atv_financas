from financeiro.composicao import montar_aplicacao
from financeiro.entrada.menu import Menu


def test_menu_registra_lancamento_e_lista():
    app = montar_aplicacao(armazenamento="memoria")

    entradas = iter([
        "1",
        "Alimentacao",
        "Mercado",
        "100.00",
        "2026-01-10",
        "2",
        "0",
    ])

    saida = []

    menu = Menu(
        app,
        entrada=lambda _: next(entradas),
        saida=saida.append,
    )

    menu.executar()

    assert any("Lancamento registrado" in linha for linha in saida)
    assert any("Mercado" in linha for linha in saida)
    assert any("R$ 100.00" in linha for linha in saida)


def test_menu_opcao_invalida():
    app = montar_aplicacao(armazenamento="memoria")

    entradas = iter([
        "99",
        "0",
    ])

    saida = []

    menu = Menu(
        app,
        entrada=lambda _: next(entradas),
        saida=saida.append,
    )

    menu.executar()

    assert "Opcao invalida." in saida
    assert "Ate logo." in saida
    
def test_menu_trata_valor_invalido():
    app = montar_aplicacao(armazenamento="memoria")

    entradas = iter([
        "1",
        "Alimentacao",
        "Mercado",
        "abc",
        "0",
    ])

    saida = []

    menu = Menu(
        app,
        entrada=lambda _: next(entradas),
        saida=saida.append,
    )

    menu.executar()

    assert "Erro: valor invalido." in saida