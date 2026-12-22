# P2 — Assistente Informativo do Prouni: Recomendação Fundamentada de Configuração (LLM + RAG)

Projeto desenvolvido para a capacitação **TRENDS IA**, focado na avaliação empírica de configurações de geração de um único LLM (**Gemini 3.5 Flash-Lite**) e do impacto de **RAG (Retrieval-Augmented Generation)** sobre documentos oficiais do **Prouni (MEC)**, incluindo controle de versão (**Retificação/Errata**).

## Status do Projeto

* **Fase atual:** Fase 0 — Setup e Escopo (`[P2-01]`)
* **Evolução incremental planejada:** `p2-basico` → `p2-intermediario` → `p2-avancado`

## Escopo e Limites

* **Dentro do escopo:** Responder dúvidas factuais sobre regras de elegibilidade, bolsas, documentação e prazos do Prouni com base exclusivamente no corpus oficial (com priorização de retificações vigentes e abstenção explícita quando não houver base).
* **Fora do escopo:** Não avalia candidatos, não prevê notas de corte/aprovação, não substitui comissão avaliadora e não coleta dados pessoais.

Consulte o documento completo em [`docs/ESCOPO_PROJETO.md`](docs/ESCOPO_PROJETO.md).

## Stack e Configuração

* **Linguagem:** Python (`.venv`)
* **LLM único:** `gemini-3.5-flash-lite` (Google AI Studio / Gemini API)
* **Configurações iniciais (fator único: `temperature`):**
  * `configs/config_a.yaml` — Linha de base (`temperature: 0.0`)
  * `configs/config_b.yaml` — Alternativa (`temperature: 0.7`)

## Estrutura do Repositório

```text
p2-recomendacao-configuracao-prouni/
├── configs/        # Configurações versionadas (config_a.yaml, config_b.yaml)
├── data/corpus/    # Documentos públicos oficiais do Prouni (MEC)
├── docs/           # Escopo e documentação técnica
├── logs/           # Logs locais de execução (ignorados pelo Git)
├── prompts/        # Versões de prompts (v1_base.txt, ...)
├── results/        # Resultados dos experimentos e métricas
├── src/            # Código-fonte do pipeline
└── tests/          # Testes automatizados offline
```

## Como Reproduzir o Ambiente Local

```bash
git clone [https://github.com/andressasouza98/p2-recomendacao-configuracao-prouni.git](https://github.com/andressasouza98/p2-recomendacao-configuracao-prouni.git)
cd p2-recomendacao-configuracao-prouni

python -m venv .venv
source .venv/Scripts/activate  # Windows (Git Bash)
pip install -r requirements.txt

cp .env.example .env
# Adicione sua GEMINI_API_KEY no arquivo .env local
```

## Privacidade e LGPD

Este repositório utiliza exclusivamente documentos públicos oficiais do MEC e perguntas fictícias de teste. Nenhuma credencial, chave de API ou dado pessoal é versionado.
