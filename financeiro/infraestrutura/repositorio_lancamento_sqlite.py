import sqlite3

from datetime import date
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class RepositorioLancamentoSQLite(RepositorioLancamento):

    def __init__(self, conexao: sqlite3.Connection) -> None:
        self._conexao = conexao
        
    def adicionar(self, lancamento: Lancamento) -> None:
        with self._conexao:
            cursor = self._conexao.execute(
                """
                INSERT INTO lancamento
                (descricao, valor, data, categoria)
                VALUES (?, ?, ?, ?)
                """,
                (
                    lancamento.descricao,
                    lancamento.valor,
                    lancamento.data.isoformat(),
                    lancamento.categoria.nome,
                ),
            )

        lancamento.atribuir_id(cursor.lastrowid)
    
    def obter(self, id: int) -> Lancamento:
        linha = self._conexao.execute(
            """
            SELECT id, descricao, valor, data, categoria
            FROM lancamento
            WHERE id = ?
            """,
            (id,),
        ).fetchone()

        if linha is None:
            raise ValueError(f"Lançamento {id} não encontrado")

        return self._reconstituir(linha)
    
    
    def listar(self) -> list[Lancamento]:
        linhas = self._conexao.execute(
            """
            SELECT id, descricao, valor, data, categoria
            FROM lancamento
            ORDER BY id
            """
        ).fetchall()

        return [self._reconstituir(linha) for linha in linhas]
    
    
    def atualizar(self, lancamento: Lancamento) -> None:
        with self._conexao:
            cursor = self._conexao.execute(
                """
                UPDATE lancamento
                SET descricao = ?, valor = ?, data = ?, categoria = ?
                WHERE id = ?
                """,
                (
                    lancamento.descricao,
                    lancamento.valor,
                    lancamento.data.isoformat(),
                    lancamento.categoria.nome,
                    lancamento.id,
                ),
            )

        if cursor.rowcount == 0:
            raise ValueError("Lançamento não encontrado")
        
        
    @staticmethod
    def _reconstituir(linha: tuple) -> Lancamento:
        id, descricao, valor, data, categoria = linha

        lancamento = Lancamento(
            descricao,
            valor,
            date.fromisoformat(data),
            Categoria(categoria),
        )

        lancamento.atribuir_id(id)

        return lancamento