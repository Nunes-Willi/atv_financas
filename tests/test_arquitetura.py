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
                    and partes[1] != camada
                ):
                    importadas.add(partes[1])

    return importadas


def test_dominio_nao_conhece_as_outras_camadas():
    assert not (
        _camadas_importadas("dominio")
        & {"aplicacao", "infraestrutura"}
    )


def test_aplicacao_nao_conhece_a_infraestrutura():
    assert "infraestrutura" not in _camadas_importadas("aplicacao")


def test_infraestrutura_so_depende_de_dominio_e_aplicacao():
    importadas = _camadas_importadas("infraestrutura")

    assert importadas <= {"dominio", "aplicacao"}


def test_nao_ha_modulos_soltos_alem_da_raiz_de_composicao():
    financeiro = RAIZ / "financeiro"

    modulos_soltos = {
        arquivo.stem
        for arquivo in financeiro.glob("*.py")
        if arquivo.stem != "__init__"
    }

    assert modulos_soltos <= {"composicao"}
    
def test_entrada_nao_conhece_a_infraestrutura():
    assert "infraestrutura" not in _camadas_importadas("entrada")


def test_nenhuma_camada_interna_importa_a_entrada():
    for camada in ("dominio", "aplicacao", "infraestrutura"):
        assert "entrada" not in _camadas_importadas(camada), camada