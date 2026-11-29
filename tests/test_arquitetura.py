import ast
from pathlib import Path
import pytest

RAIZ = Path(__file__).parent.parent
CAMADAS = {"dominio", "aplicacao", "infraestrutura"}


def _camadas_importadas(camada: str) -> set[str]:
    importadas = set()

    for arquivo in (RAIZ / "financeiro" / camada).rglob("*.py"):
        arvore = ast.parse(arquivo.read_text(encoding="utf-8"))

        for no in ast.walk(arvore):
            if isinstance(no, ast.ImportFrom) and no.module:
                partes = no.module.split(".")

                if (
                    partes[0] == "financeiro"
                    and len(partes) > 1
                    and partes[1] in CAMADAS
                ):
                    importadas.add(partes[1])

    return importadas


def test_dominio_nao_conhece_as_outras_camadas():
    assert not (
        _camadas_importadas("dominio")
        & {"aplicacao", "infraestrutura"}
    )


import pytest


@pytest.mark.xfail(
    strict=True,
    reason="dívida arquitetural: a aplicação ainda importa uma implementação concreta da infraestrutura",
)
def test_aplicacao_nao_conhece_a_infraestrutura():
    assert "infraestrutura" not in _camadas_importadas("aplicacao")