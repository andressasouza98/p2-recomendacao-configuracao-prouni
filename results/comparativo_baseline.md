# Comparativo Baseline (Sem RAG) — Config A vs. Config B

- **Prompt:** `prompts/v1_base.txt`
- **Dataset:** `data/eval_dataset_v1.json` (6 casos)
- **Formato de saída:** `texto_livre` em ambas as configurações (sem variação de formato nesta rodada)
- **Variável testada:** `temperature` (`0.0` vs. `0.7`)
- **Câmbio de referência:** R$ 5.80 / USD (2026-12-22 — Cotação de referência manual (substituir pela PTAX/BCB do dia se necessário))
- **Preços de referência (USD / 1M tokens):** entrada `$0.075` | saída `$0.3`

| Configuração | Temp. | Taxa de Sucesso | Latência Média (ms) | Tokens Entrada (médio) | Tokens Saída (médio) | Custo Entrada / 1.000 (BRL) | Custo Saída / 1.000 (BRL) | Custo Total / 1.000 (BRL) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `config_a_baseline` | `0.0` | 100.0% (6/6) | 3648.34 | 144.33 | 120.17 | R$ 0.0628 | R$ 0.2091 | **R$ 0.2719** |
| `config_b_criativa` | `0.7` | 100.0% (6/6) | 2855.45 | 144.33 | 98.67 | R$ 0.0628 | R$ 0.1717 | **R$ 0.2345** |
