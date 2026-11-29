from financeiro.dominio.categoria import Categoria
class TestCategoria:
    def test_cria_categoria_com_nome(self) -> None:
        cat = Categoria("Transporte")
        assert cat.nome == "Transporte"