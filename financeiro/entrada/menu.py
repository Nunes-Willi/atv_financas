from typing import Callable

from financeiro.composicao import Aplicacao
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.categoria import Categoria
from datetime import date


Entrada = Callable[[str], str]
Saida = Callable[[str], None]


OPCOES = """
1. Registrar lançamento
2. Listar lançamentos
3. Ver auditoria
0. Sair
"""


class Menu:
    def __init__(
        self,
        app: Aplicacao,
        entrada: Entrada = input,
        saida: Saida = print,
    ) -> None:
        self._app = app
        self._entrada = entrada
        self._saida = saida

        self._acoes = {
            "1": self._registrar_lancamento,
            "2": self._listar_lancamentos,
            "3": self._ver_auditoria,
        }

    def executar(self) -> None:
        while True:
            self._saida(OPCOES)

            opcao = self._entrada("Opcao: ").strip()

            if opcao == "0":
                self._saida("Ate logo.")
                return

            acao = self._acoes.get(opcao)

            if acao is None:
                self._saida("Opcao invalida.")
                continue

            try:
                acao()
            except ValueError as erro:
                self._saida(f"Erro: {erro}")

    def _registrar_lancamento(self) -> None:
        categoria = Categoria(
            input("Categoria: ")
        )
        descricao = self._entrada("Descricao: ").strip()
    
        try:
            valor = float(self._entrada("Valor: ").strip())
        except ValueError:
            self._saida("Erro: valor invalido.")
            return
    
        data = date.fromisoformat(
            input("Data (AAAA-MM-DD): ")
        )  
    
        lancamento = Lancamento(
            categoria=categoria,
            descricao=descricao,
            valor=valor,
            data=data,
        )
    
        self._app.registrar_lancamento.executar(lancamento)
    
        self._saida(
            f"Lancamento registrado: {lancamento.id}"
        )

    def _listar_lancamentos(self) -> None:
        lancamentos = self._app.listar_lancamentos.executar()

        if not lancamentos:
            self._saida("Nenhum lancamento registrado.")
            return

        self._saida("Lancamentos:")

        for lancamento in lancamentos:
            self._saida(
                f"  {lancamento.id}. "
                f"{lancamento.descricao} - "
                f"R$ {lancamento.valor:.2f} - "
                f"{lancamento.categoria}"
            )

    def _ver_auditoria(self) -> None:
        self._saida("Auditoria:")

        for registro in self._app.auditoria.registros:
            self._saida(f"  {registro}")
        