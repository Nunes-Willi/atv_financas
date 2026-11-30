import pytest

from financeiro.aplicacao.obs_lancamento import ObsLancamento


def test_obs_lancamento_nao_pode_ser_instanciado():
    with pytest.raises(TypeError):
        ObsLancamento()