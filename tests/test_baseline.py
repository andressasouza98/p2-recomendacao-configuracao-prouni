"""Testes offline (sem chamar a API real) para validar configurações e cálculo de custo."""

from pathlib import Path

from src.cost_estimator import estimar_custo_1000_tarefas_brl
from src.run_baseline import carregar_yaml

BASE_DIR = Path(__file__).resolve().parent.parent


def test_carregamento_configs_yaml_mantem_fator_unico() -> None:
    cfg_a = carregar_yaml(BASE_DIR / "configs" / "config_a.yaml")
    cfg_b = carregar_yaml(BASE_DIR / "configs" / "config_b.yaml")

    assert cfg_a["generation_params"]["temperature"] == 0.0
    assert cfg_b["generation_params"]["temperature"] == 0.7
    assert cfg_a["generation_params"]["top_p"] == cfg_b["generation_params"]["top_p"]
    assert (
        cfg_a["generation_params"]["max_output_tokens"]
        == cfg_b["generation_params"]["max_output_tokens"]
    )
    assert cfg_a["output_format"] == cfg_b["output_format"] == "texto_livre"


def test_calculo_custo_1000_tarefas_brl_separando_entrada_e_saida() -> None:
    resultado = estimar_custo_1000_tarefas_brl(
        media_tokens_entrada=200.0,
        media_tokens_saida=100.0,
        preco_entrada_usd_1m=0.10,
        preco_saida_usd_1m=0.40,
        usd_to_brl=5.00,
        data_cambio="2026-12-22",
        fonte_cambio="Teste unitário",
    )

    # Entrada: 200 * 1000 / 1_000_000 * 0.10 * 5.00 = 0.10 BRL
    # Saída:   100 * 1000 / 1_000_000 * 0.40 * 5.00 = 0.20 BRL
    assert resultado["custo_entrada_brl_1000"] == 0.10
    assert resultado["custo_saida_brl_1000"] == 0.20
    assert resultado["custo_total_brl_1000"] == 0.30
    assert resultado["data_cambio"] == "2026-12-22"
