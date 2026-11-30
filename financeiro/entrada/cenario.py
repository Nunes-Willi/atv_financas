from typing import Callable
from datetime import date

from financeiro.composicao import Aplicacao
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento


Saida = Callable[[str], None]


def cenario_lancamentos(
    app: Aplicacao,
    saida: Saida = print,
) -> None:
    saida("== Cenario: registro de lancamentos ==")

    alimentacao = Categoria("Alimentacao")
    transporte = Categoria("Transporte")

    lancamento1 = Lancamento(
        categoria=alimentacao,
        descricao="Mercado",
        valor=100.00,
        data=date(2026, 1, 10),
    )

    lancamento2 = Lancamento(
        categoria=transporte,
        descricao="Combustivel",
        valor=80.00,
        data=date(2026, 1, 11),
    )
    
    lancamento3 = Lancamento(
    categoria=alimentacao,
    descricao="Compras do mês",
    valor=450.00,
    data=date(2026, 1, 12),
)

    app.registrar_lancamento.executar(lancamento1)
    app.registrar_lancamento.executar(lancamento2)
    app.registrar_lancamento.executar(lancamento3)

    saida("Lancamentos registrados:")

    for lancamento in app.listar_lancamentos.executar():
        saida(
            f"  {lancamento.id}. "
            f"{lancamento.descricao} - "
            f"R$ {lancamento.valor:.2f}"
        )

    saida("Auditoria:")

    for registro in app.auditoria.registros:
        saida(f"  {registro}")