from financeiro.composicao import montar_aplicacao
from financeiro.entrada.cenario import cenario_lancamentos


def test_cenario_lancamentos():
    app = montar_aplicacao(armazenamento="memoria")
    saida = []

    cenario_lancamentos(app, saida.append)

    assert saida[0] == "== Cenario: registro de lancamentos =="
    assert "Lancamentos registrados:" in saida
    assert "Auditoria:" in saida

    assert any("Mercado" in linha for linha in saida)
    assert any("Combustivel" in linha for linha in saida)