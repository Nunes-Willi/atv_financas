
from datetime import date

import pytest

from financeiro.aplicacao.manipuladores.alerta_meta import AlertaMetaEstourada
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.meta import Meta


def criar_evento(categoria, valor):
    lancamento = Lancamento(
        categoria=categoria,
        descricao="Despesa de teste",
        valor=valor,
        data=date(2026, 1, 10),
    )
    return LancamentoRegistrado(lancamento)


def test_alerta_nao_dispara_antes_de_ultrapassar_meta():
    categoria = Categoria("Alimentacao")
    alerta = AlertaMetaEstourada(Meta(categoria, 500.00))

    alerta(criar_evento(categoria, 200.00))
    alerta(criar_evento(categoria, 200.00))


def test_alerta_dispara_ao_ultrapassar_meta():
    categoria = Categoria("Alimentacao")
    alerta = AlertaMetaEstourada(Meta(categoria, 500.00))

    alerta(criar_evento(categoria, 300.00))

    with pytest.raises(RuntimeError, match="Meta de Alimentacao ultrapassada"):
        alerta(criar_evento(categoria, 250.00))


def test_alerta_ignora_outra_categoria():
    alimentacao = Categoria("Alimentacao")
    transporte = Categoria("Transporte")

    alerta = AlertaMetaEstourada(Meta(alimentacao, 500.00))

    alerta(criar_evento(transporte, 800.00))
