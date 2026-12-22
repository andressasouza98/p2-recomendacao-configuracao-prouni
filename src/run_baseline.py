"""Executa os 6 casos de avaliação em Config A e Config B (sem RAG) e gera comparativo em Markdown."""

import json
from pathlib import Path
from statistics import mean
from typing import Any

import yaml

from src.cost_estimator import estimar_custo_1000_tarefas_brl
from src.llm_client import gerar_resposta, obter_cliente_e_modelo

BASE_DIR = Path(__file__).resolve().parent.parent
PROMPT_PATH = BASE_DIR / "prompts" / "v1_base.txt"
DATASET_PATH = BASE_DIR / "data" / "eval_dataset_v1.json"
CONFIG_PATHS = [
    BASE_DIR / "configs" / "config_a.yaml",
    BASE_DIR / "configs" / "config_b.yaml",
]
RESULTS_DIR = BASE_DIR / "results"
RAW_OUTPUT_PATH = RESULTS_DIR / "baseline_raw.json"
REPORT_OUTPUT_PATH = RESULTS_DIR / "comparativo_baseline.md"


def carregar_yaml(caminho: Path) -> dict[str, Any]:
    """Lê um arquivo de configuração YAML."""
    with caminho.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def carregar_dataset(caminho: Path) -> list[dict[str, Any]]:
    """Lê o dataset versionado de casos de teste."""
    with caminho.open("r", encoding="utf-8") as f:
        return json.load(f)


def resumir_config(registros: list[dict[str, Any]]) -> dict[str, Any]:
    """Calcula métricas agregadas de uma configuração (sem misturar latência e tokens)."""
    total = len(registros)
    sucessos = [r for r in registros if r["status"] == "ok"]
    taxa_sucesso = (len(sucessos) / total * 100) if total else 0.0

    latencias = [r["latencia_ms"] for r in sucessos if r["latencia_ms"] is not None]
    tokens_in = [r["prompt_tokens"] for r in sucessos if r["prompt_tokens"] is not None]
    tokens_out = [r["output_tokens"] for r in sucessos if r["output_tokens"] is not None]

    latencia_media = round(mean(latencias), 2) if latencias else None
    media_in = round(mean(tokens_in), 2) if tokens_in else 0.0
    media_out = round(mean(tokens_out), 2) if tokens_out else 0.0

    custo = estimar_custo_1000_tarefas_brl(media_in, media_out)

    return {
        "config_name": registros[0]["config_name"],
        "temperature": registros[0]["temperature"],
        "total_casos": total,
        "sucessos": len(sucessos),
        "taxa_sucesso_pct": round(taxa_sucesso, 1),
        "latencia_media_ms": latencia_media,
        "tokens_entrada_medio": media_in if tokens_in else None,
        "tokens_saida_medio": media_out if tokens_out else None,
        "custo": custo,
    }


def gerar_markdown_comparativo(resumos: list[dict[str, Any]]) -> str:
    """Monta o relatório comparativo em Markdown pronto para leitura e avaliação por pares."""
    cambio_info = resumos[0]["custo"]
    linhas = [
        "# Comparativo Baseline (Sem RAG) — Config A vs. Config B",
        "",
        "- **Prompt:** `prompts/v1_base.txt`",
        "- **Dataset:** `data/eval_dataset_v1.json` (6 casos)",
        "- **Formato de saída:** `texto_livre` em ambas as configurações (sem variação de formato nesta rodada)",
        "- **Variável testada:** `temperature` (`0.0` vs. `0.7`)",
        f"- **Câmbio de referência:** R$ {cambio_info['usd_to_brl']:.2f} / USD ({cambio_info['data_cambio']} — {cambio_info['fonte_cambio']})",
        f"- **Preços de referência (USD / 1M tokens):** entrada `${cambio_info['preco_entrada_usd_1m']}` | saída `${cambio_info['preco_saida_usd_1m']}`",
        "",
        "| Configuração | Temp. | Taxa de Sucesso | Latência Média (ms) | Tokens Entrada (médio) | Tokens Saída (médio) | Custo Entrada / 1.000 (BRL) | Custo Saída / 1.000 (BRL) | Custo Total / 1.000 (BRL) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for r in resumos:
        c = r["custo"]
        linhas.append(
            f"| `{r['config_name']}` | `{r['temperature']}` | "
            f"{r['taxa_sucesso_pct']:.1f}% ({r['sucessos']}/{r['total_casos']}) | "
            f"{r['latencia_media_ms'] if r['latencia_media_ms'] is not None else 'N/D'} | "
            f"{r['tokens_entrada_medio'] if r['tokens_entrada_medio'] is not None else 'N/D'} | "
            f"{r['tokens_saida_medio'] if r['tokens_saida_medio'] is not None else 'N/D'} | "
            f"R$ {c['custo_entrada_brl_1000']:.4f} | "
            f"R$ {c['custo_saida_brl_1000']:.4f} | "
            f"**R$ {c['custo_total_brl_1000']:.4f}** |"
        )

    linhas.append("")
    return "\n".join(linhas)


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    system_prompt = PROMPT_PATH.read_text(encoding="utf-8").strip()
    casos = carregar_dataset(DATASET_PATH)
    configs = [carregar_yaml(p) for p in CONFIG_PATHS]

    client, env_model = obter_cliente_e_modelo()
    todos_resultados: list[dict[str, Any]] = []
    resumos: list[dict[str, Any]] = []

    for config in configs:
        config_name = config["name"]
        temperature = config.get("generation_params", {}).get("temperature")
        print(f"\nExecutando {config_name} (temperature={temperature})...")

        resultados_config: list[dict[str, Any]] = []
        for caso in casos:
            retorno = gerar_resposta(
                pergunta=caso["pergunta"],
                system_prompt=system_prompt,
                config=config,
                client=client,
                model_override=config.get("model") or env_model,
            )
            registro = {
                "case_id": caso["id"],
                "categoria": caso["categoria"],
                "config_name": config_name,
                "temperature": temperature,
                "pergunta": caso["pergunta"],
                "resposta": retorno["resposta"],
                "latencia_ms": retorno["latencia_ms"],
                "prompt_tokens": retorno["prompt_tokens"],
                "output_tokens": retorno["output_tokens"],
                "total_tokens": retorno["total_tokens"],
                "indicador_alternativo_chars": retorno["indicador_alternativo_chars"],
                "status": retorno["status"],
                "erro": retorno["erro"],
            }
            resultados_config.append(registro)
            todos_resultados.append(registro)
            print(f"  - {caso['id']}: {registro['status']} ({registro['latencia_ms']} ms)")

        resumos.append(resumir_config(resultados_config))

    with RAW_OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(todos_resultados, f, ensure_ascii=False, indent=2)

    markdown = gerar_markdown_comparativo(resumos)
    REPORT_OUTPUT_PATH.write_text(markdown, encoding="utf-8")

    print(f"\nConcluído! Arquivos salvos em:\n- {RAW_OUTPUT_PATH}\n- {REPORT_OUTPUT_PATH}")


if __name__ == "__main__":
    main()
