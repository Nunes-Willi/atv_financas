
from datetime import date

from financeiro.composicao import montar_aplicacao
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.lancamento import Lancamento


class ManipuladorComFalha:

    def __call__(self, evento):
        raise ValueError("Erro simulado no manipulador")


class ManipuladorSucesso:

    def __init__(self):
        self.eventos = []

    def __call__(self, evento):
        self.eventos.append(evento)


def test_falha_em_manipulador_nao_interrompe_registro():
    mensagens = []

    app = montar_aplicacao(
        armazenamento="memoria",
        registrar=mensagens.append,
    )

    manipulador_sucesso = ManipuladorSucesso()

    app.barramento.inscrever(
        LancamentoRegistrado,
        ManipuladorComFalha(),
    )
    app.barramento.inscrever(
        LancamentoRegistrado,
        manipulador_sucesso,
    )

    lancamento = Lancamento(
        categoria=Categoria("Alimentacao"),
        descricao="Mercado",
        valor=100.00,
        data=date(2026, 1, 10),
    )

    app.registrar_lancamento.executar(lancamento)

    lancamentos = app.listar_lancamentos.executar()

    assert lancamento in lancamentos
    assert len(manipulador_sucesso.eventos) == 1
    assert manipulador_sucesso.eventos[0].lancamento == lancamento
    assert len(mensagens) == 1
    assert "Erro simulado no manipulador" in mensagens[0]

    assert any(
        registro.startswith("FALHA:")
        for registro in app.auditoria.registros
    )