# Comparativo Baseline (Sem RAG) — Config A vs. Config B

- **Prompt:** `prompts/v1_base.txt`
- **Dataset:** `data/eval_dataset_v1.json` (6 casos)
- **Formato de saída:** `texto_livre` em ambas as configurações (sem variação de formato nesta rodada)
- **Variável testada:** `temperature` (`0.0` vs. `0.7`)
- **Câmbio de referência:** R$ 5.66 / USD (2026-12-22 — Banco Central do Brasil (PTAX venda - fechamento))
- **Preços de referência (USD / 1M tokens):** entrada `$0.075` | saída `$0.3`

| Configuração | Temp. | Taxa de Sucesso | Latência Média (ms) | Tokens Entrada (médio) | Tokens Saída (médio) | Custo Entrada / 1.000 (BRL) | Custo Saída / 1.000 (BRL) | Custo Total / 1.000 (BRL) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `config_a_baseline` | `0.0` | 100.0% (6/6) | 2011.63 | 144.33 | 107.17 | R$ 0.0613 | R$ 0.1821 | **R$ 0.2434** |
| `config_b_criativa` | `0.7` | 100.0% (6/6) | 1781.03 | 144.33 | 98.33 | R$ 0.0613 | R$ 0.1671 | **R$ 0.2284** |
