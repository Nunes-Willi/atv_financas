from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.meta import Meta


class AlertaMetaEstourada:

    def __init__(self, meta: Meta) -> None:
        self._meta = meta
        self._total = 0.0

    def __call__(self, evento: LancamentoRegistrado) -> None:
        lancamento = evento.lancamento

        if lancamento.categoria.nome != self._meta.categoria.nome:
            return

        self._total += lancamento.valor

        if self._meta.verificar(self._total):
            raise RuntimeError(
                f"Meta de {self._meta.categoria.nome} ultrapassada: "
                f"R$ {self._total:.2f} "
                f"(limite: R$ {self._meta.limite:.2f})"
            )
