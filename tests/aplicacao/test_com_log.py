
import pytest

from financeiro.aplicacao.decoradores.com_log import ComLog


class CasoDeUsoFake:

    def executar(self, banco, caminho):
        return ["Lancamento 1", "Lancamento 2"]


class CasoDeUsoComFalha:

    def executar(self, banco, caminho):
        raise ValueError("Erro na importação")


def test_com_log_registra_inicio_e_conclusao():
    mensagens = []
    caso_de_uso = CasoDeUsoFake()

    decorado = ComLog(caso_de_uso, mensagens.append)

    resultado = decorado.executar("BANCO_X", "extrato.csv")

    assert resultado == ["Lancamento 1", "Lancamento 2"]
    assert mensagens == [
        "Iniciando importação de extrato.",
        "Importação concluída: 2 lançamento(s) importado(s).",
    ]


def test_com_log_registra_falha_e_propaga_excecao():
    mensagens = []
    caso_de_uso = CasoDeUsoComFalha()

    decorado = ComLog(caso_de_uso, mensagens.append)

    with pytest.raises(ValueError, match="Erro na importação"):
        decorado.executar("BANCO_X", "extrato.csv")

    assert mensagens[0] == "Iniciando importação de extrato."
    assert "Falha na importação: ValueError" in mensagens[1]
