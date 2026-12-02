import json
from datetime import date
from pathlib import Path

import pytest

from sv_paths import _carregar, _carregar_opcional, _data_de

CASOS = json.loads((Path(__file__).resolve().parents[2] / "testes/fixtures/configuracao-env.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("caso", CASOS, ids=lambda caso: caso["nome"])
def test_contrato_env(caso, tmp_path):
    arquivo = tmp_path / "config.env"
    if not caso.get("ausente"):
        arquivo.write_text(caso["texto"], encoding="utf-8")
    if caso.get("erro"):
        with pytest.raises(SystemExit):
            _carregar(arquivo)
        if caso.get("ausente"):
            assert _carregar_opcional(arquivo) == {}
        else:
            with pytest.raises(SystemExit):
                _carregar_opcional(arquivo)
    else:
        assert _carregar(arquivo) == caso["valores"]
        assert _carregar_opcional(arquivo) == caso["valores"]
    assert _carregar_opcional(tmp_path / "ausente.env") == {}


def test_linha_invalida_nao_expoe_conteudo_da_configuracao(tmp_path):
    arquivo = tmp_path / 'smtp.env'
    segredo = 'segredo-ficticio-sem-delimitador'
    arquivo.write_text('# fixture\n' + segredo, encoding='utf-8')
    with pytest.raises(SystemExit) as erro:
        _carregar(arquivo)
    mensagem = str(erro.value)
    assert str(arquivo) in mensagem
    assert '(2)' in mensagem
    assert segredo not in mensagem


def test_data_opcional_e_padrao(monkeypatch):
    ambiente = _data_de.__globals__["AMBIENTE"]
    monkeypatch.delitem(ambiente, "DATA_EXEMPLO", raising=False)
    assert _data_de("DATA_EXEMPLO") is None
    assert _data_de("DATA_EXEMPLO", "2000-01-01") == date(2000, 1, 1)
    monkeypatch.setitem(ambiente, "DATA_EXEMPLO", "2030-01-01")
    assert _data_de("DATA_EXEMPLO") == date(2030, 1, 1)
    monkeypatch.setitem(ambiente, "DATA_EXEMPLO", " ")
    assert _data_de("DATA_EXEMPLO") is None
    monkeypatch.setitem(ambiente, "DATA_EXEMPLO", "invalida")
    with pytest.raises(SystemExit):
        _data_de("DATA_EXEMPLO")
