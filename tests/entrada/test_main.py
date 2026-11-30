import builtins

from financeiro.entrada import main


def test_main_executa_cenario(monkeypatch):
    saida = []

    monkeypatch.setattr(builtins, "input", lambda _: "1")
    monkeypatch.setattr(builtins, "print", saida.append)

    main.main()

    assert any("Sistema Financeiro" in linha for linha in saida)
    assert any("Cenario" in linha for linha in saida)
    
def test_main_opcao_invalida(monkeypatch):
    saida = []

    monkeypatch.setattr(builtins, "input", lambda _: "9")
    monkeypatch.setattr(builtins, "print", saida.append)

    main.main()

    assert "Opção inválida." in saida