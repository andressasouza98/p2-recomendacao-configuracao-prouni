# Escopo do Projeto P2 — Assistente Informativo do Prouni

## 1. Visão Geral e Pergunta Motriz

Este projeto tem como objetivo desenvolver e avaliar um fluxo rastreável utilizando um único LLM e uma pequena base documental (RAG) para responder dúvidas sobre o **Prouni (Programa Universidade para Todos — MEC)**.

- **Pergunta motriz:** Qual configuração do LLM escolhido deve ser recomendada para essa tarefa, e quais evidências sustentam essa escolha e o uso ou não de RAG?
- **Modelo de entrega:** Incremental (`p2-basico` → `p2-intermediario` → `p2-avancado`), individual, com avaliação por pares no Moodle.

## 2. Tarefa Exata

Responder perguntas de candidatos sobre regras de elegibilidade, documentação, bolsas e prazos do **Prouni**, utilizando exclusivamente os documentos oficiais do corpus selecionado e indicando a fonte (documento e versão/data).

## 3. Público-Alvo / Usuário Pretendido

Estudantes interessados em participar do processo seletivo do Prouni que buscam respostas rápidas, rastreáveis e livres de especulação sobre as regras oficiais do edital.

## 4. Corpus Planejado (3 a 5 Documentos Públicos)

1. **Edital de abertura do processo seletivo** (MEC — regras gerais e cronograma inicial)
2. **Retificação / Errata oficial de cronograma** *(diferencial Diamante + para testar vigência de versão, contradição e citação exata)*
3. **Portaria normativa** (critérios de renda familiar e modalidades de bolsa integral/parcial)
4. **FAQ oficial do portal Acesso Único** (dúvidas frequentes dos candidatos)

## 5. Limites de Escopo

### Dentro do Escopo

- Responder dúvidas factuais diretas e combinadas presentes nos documentos do corpus.
- Priorizar informações vigentes em caso de **Retificação/Errata** sobre o Edital original.
- Reconhecer ausência de informação e se abster de responder quando o dado não constar na base.
- Identificar perguntas ambíguas ou fora do escopo e orientar o usuário a consultar o canal oficial.
- Citar a fonte exata utilizada na resposta (na etapa com RAG).

### Fora do Escopo (Proibido)

- Avaliar candidatos ou calcular individualmente se uma pessoa será aprovada.
- Prever notas de corte, chances de seleção ou resultados de chamadas.
- Tomar decisões sobre concessão/perda de bolsa ou substituir a comissão/instituição de ensino.
- Responder com informações externas (como notícias, blogs ou regras do FIES/Sisu) como se estivessem nos documentos oficiais.
- Coletar, armazenar ou processar dados pessoais reais de candidatos.

## 6. LLM Único e Estratégia Inicial de Comparação

- **Provedor:** Google (Google AI Studio / Gemini API)
- **Modelo selecionado:** `gemini-3.5-flash-lite`
- **Parâmetros controláveis:** `temperature`, `top_p` e `max_output_tokens`
- **Justificativa da escolha:**
  1. Acessibilidade e custo zero para reprodução no *free tier* do Google AI Studio (com análise financeira estimada em BRL separando tokens de entrada e saída).
  2. Controle fino dos parâmetros de geração e baixa latência, viabilizando o protocolo final de repetições (mediana e p95).
  3. Bom desempenho em compreensão de textos normativos em português e integração via SDK oficial em Python.
- **Variável única da primeira comparação (Nível Básico):** `temperature` (mantendo `top_p`, `max_output_tokens`, prompt e casos de teste constantes).
  - **Config A (Linha de base — Conservadora/Determinística):** `temperature = 0.0`
  - **Config B (Alternativa — Mais Aberta/Criativa):** `temperature = 0.7`

## 7. Garantia de Privacidade e LGPD

Este projeto utiliza **exclusivamente documentos públicos oficiais** publicados pelo MEC e **perguntas fictícias** elaboradas para teste. Nenhuma credencial, chave de API, token ou dado pessoal (CPF, nome, renda real) é coletado, armazenado ou registrado em código, logs, relatórios ou vídeos.

---
