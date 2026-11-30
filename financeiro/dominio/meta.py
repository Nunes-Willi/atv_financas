from financeiro.dominio.categoria import Categoria


class Meta:

    def __init__(
        self,
        categoria: Categoria,
        limite: float,
    ) -> None:
        if limite <= 0:
            raise ValueError("O limite da meta deve ser positivo.")

        self.categoria = categoria
        self.limite = limite

    def verificar(self, total: float) -> bool:
        return total > self.limite
