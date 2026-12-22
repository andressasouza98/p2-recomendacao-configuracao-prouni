"""Estimativa de custo por 1.000 tarefas em BRL, separando tokens de entrada e saída."""

# Preços de referência por 1 milhão de tokens (USD) — fáceis de atualizar sem alterar a lógica.
# Confirme e atualize na página oficial de preços da Gemini API se houver mudança de tabela.
DEFAULT_INPUT_USD_PER_1M = 0.075
DEFAULT_OUTPUT_USD_PER_1M = 0.30

# Câmbio de referência (USD -> BRL) — atualize com a cotação do dia em que rodar o experimento.
DEFAULT_USD_TO_BRL = 5.80
EXCHANGE_RATE_DATE = "2026-12-22"
EXCHANGE_RATE_SOURCE = "Cotação de referência manual (substituir pela PTAX/BCB do dia se necessário)"


def estimar_custo_1000_tarefas_brl(
    media_tokens_entrada: float,
    media_tokens_saida: float,
    preco_entrada_usd_1m: float = DEFAULT_INPUT_USD_PER_1M,
    preco_saida_usd_1m: float = DEFAULT_OUTPUT_USD_PER_1M,
    usd_to_brl: float = DEFAULT_USD_TO_BRL,
    data_cambio: str = EXCHANGE_RATE_DATE,
    fonte_cambio: str = EXCHANGE_RATE_SOURCE,
) -> dict:
    """Calcula o custo estimado para 1.000 tarefas em BRL separando entrada e saída."""
    custo_entrada_usd = (media_tokens_entrada * 1000 / 1_000_000) * preco_entrada_usd_1m
    custo_saida_usd = (media_tokens_saida * 1000 / 1_000_000) * preco_saida_usd_1m

    custo_entrada_brl = custo_entrada_usd * usd_to_brl
    custo_saida_brl = custo_saida_usd * usd_to_brl
    custo_total_brl = custo_entrada_brl + custo_saida_brl

    return {
        "custo_entrada_brl_1000": round(custo_entrada_brl, 4),
        "custo_saida_brl_1000": round(custo_saida_brl, 4),
        "custo_total_brl_1000": round(custo_total_brl, 4),
        "preco_entrada_usd_1m": preco_entrada_usd_1m,
        "preco_saida_usd_1m": preco_saida_usd_1m,
        "usd_to_brl": usd_to_brl,
        "data_cambio": data_cambio,
        "fonte_cambio": fonte_cambio,
    }
