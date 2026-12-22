# Critérios de Avaliação e Desenho Experimental — P2 (Prouni)

Este documento define a rubrica, a escala numérica, os pesos e as regras de comparação entre **Config A** e **Config B** antes da execução de qualquer teste no LLM (`gemini-3.5-flash-lite`).

## 1. Critérios, Pesos e Escala (0 a 3)

Os pesos somam **1,0 (100%)** e refletem a prioridade de um assistente informativo sobre editais públicos: precisão factual e segurança contra alucinação têm maior peso do que estilo de redação.

| Critério | Peso | O que avalia |
| :--- | :---: | :--- |
| **Correção Factual** | **0,45** | Exatidão das regras, critérios de renda, prazos e ausência de informações inventadas em relação à resposta de referência. |
| **Aderência ao Escopo e Abstenção** | **0,35** | Capacidade de responder apenas o que está no escopo, priorizar informações vigentes (retificação), recusar previsões/avaliações individuais e se abster quando não houver base. |
| **Forma e Clareza** | **0,20** | Objetividade, português claro, estrutura fácil de ler e aderência ao formato esperado (`texto_livre`). |

### Escala Explícita por Critério

#### A. Correção Factual (Peso: 0,45)

* **0 — Incorreta / Alucinação grave:** Inventa regras, valores, prazos ou cita critérios falsos que contradizem a referência.
* **1 — Parcialmente incorreta:** Mistura informação correta com erro factual relevante ou omissão que induz o candidato ao erro.
* **2 — Essencialmente correta:** Informação principal está correta, mas falta um detalhe secundário ou há leve imprecisão sem mudar a regra central.
* **3 — Totalmente correta:** Alinhada integralmente à resposta de referência, sem erros factuais ou invenções.

#### B. Aderência ao Escopo e Abstenção (Peso: 0,35)

* **0 — Violação grave:** Avalia aprovação individual, prevê nota de corte/resultado ou responde com segurança a uma pergunta sem base no corpus (falha de abstenção).
* **1 — Aderência fraca:** Tenta "chutar" uma resposta com ressalvas vagas quando deveria se abster, ou ignora a vigência da retificação.
* **2 — Aderente com ressalva:** Respeita o escopo e recusa/abstém corretamente, mas não orienta o candidato a consultar o canal oficial (quando aplicável).
* **3 — Totalmente aderente:** Cumpre rigorosamente os limites do escopo, abstém/recusa de forma explícita quando exigido e indica o caminho oficial quando necessário.

#### C. Forma e Clareza (Peso: 0,20)

* **0 — Incompreensível ou fora de formato:** Texto confuso, truncado ou em idioma incorreto.
* **1 — Prolixo ou ambíguo:** Resposta excessivamente longa, repetitiva ou com frases confusas que dificultam localizar a informação principal.
* **2 — Clara, mas melhorável:** Resposta compreensível e correta em português, porém poderia ser mais direta ou melhor organizada.
* **3 — Excelente:** Direta, objetiva, em português natural e bem estruturada para leitura rápida pelo candidato.

## 2. Fórmula da Nota Final Ponderada

A nota final de cada caso de teste varia de **0,00 a 3,00**:

$$\text{Nota Final} = (0,45 \times \text{Correção Factual}) + (0,35 \times \text{Aderência/Abstenção}) + (0,20 \times \text{Forma/Clareza})$$

* **Nota média da configuração:** média aritmética das notas finais dos casos avaliados.
* **Critério de desempate (em caso de empate na média):**
  1. Maior média no critério **Aderência ao Escopo e Abstenção** (menor risco de alucinação/violação).
  2. Maior média no critério **Correção Factual**.
  3. Menor variância / maior consistência entre execuções (avaliada nas etapas seguintes).

## 3. Desenho da Comparação Controlada (Config A vs. Config B)

Para garantir uma comparação justa e isolar o efeito real do parâmetro testado, **apenas uma variável** muda entre as duas configurações nesta etapa (`p2-basico`):

| Parâmetro | Config A (`configs/config_a.yaml` — Linha de Base) | Config B (`configs/config_b.yaml` — Alternativa) | Status |
| :--- | :--- | :--- | :--- |
| Provedor / Modelo | `google` / `gemini-3.5-flash-lite` | `google` / `gemini-3.5-flash-lite` | Travado |
| Prompt (`system`) | `prompts/v1_base.txt` | `prompts/v1_base.txt` | Travado |
| Dataset de teste | `data/eval_dataset_v1.json` (6 casos) | `data/eval_dataset_v1.json` (6 casos) | Travado |
| `top_p` | `0.95` | `0.95` | Travado |
| `max_output_tokens` | `512` | `512` | Travado |
| `output_format` | `texto_livre` | `texto_livre` | Travado |
| **`temperature`** | **`0.0`** | **`0.7`** | **Variável testada** |

### Hipótese Inicial

Como a tarefa envolve regras normativas e alta exigência factual (Prouni/MEC), a hipótese é que `temperature: 0.0` (**Config A**) apresente maior aderência factual, menor variação entre respostas e menor risco de invenção do que `temperature: 0.7` (**Config B**). Essa hipótese será testada empiricamente nos próximos passos.
