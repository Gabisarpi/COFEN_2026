# Fonte NotebookLM — 14/12/2026 — Planejamento e controle de TIC: PDTIC, indicadores, projetos e Scrum

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~25–30 min em **2 Audio Overviews**: A, PDTIC e indicadores, ~12 min; B, projetos e Scrum, ~15 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Planejamento e controle de TIC — 14/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (PDTIC e indicadores):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: o PDTIC como diagnóstico, planejamento e gestão, com o exemplo de um conselho que prevê migrar o sistema de inscrições para a nuvem; alinhamento ao planejamento estratégico e aprovação pela alta direção; contratações previstas no PDTIC; KPI × KGI com exemplos; o que um bom indicador precisa ter. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Projetos, valor agregado e Scrum):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: princípios e domínios do PMBOK 7 e a diferença para os grupos de processos do PMBOK 6; PV, EV e AC com o exemplo numérico da folha, falando as contas devagar; CPI e SPI e a regra 'o EV fica sempre em cima'; os papéis do Scrum e por que o Scrum Master não manda. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — PDTIC e indicadores

**Por que hoje importa:** o 407 é o analista que **planeja e controla** a TI do conselho. A Quadrix cobra PMBOK 7, valor agregado e Scrum (o CRP-SP 2025 teve cinco itens seguidos), e o PDTIC amarra tudo à IN SGD 94.

### 1. PDTIC

- **O que é:** instrumento de **diagnóstico, planejamento e gestão** dos recursos e processos de TIC, por um período (em geral 2 a 4 anos).
- **Três perguntas:** onde estamos (diagnóstico) → aonde queremos chegar (necessidades priorizadas) → como chegar (metas, ações, pessoal, orçamento, riscos).
- **Alinhado** ao planejamento estratégico do órgão e à Estratégia de Governo Digital.
- **Aprovação:** comitê de governança digital (ou de TIC) e alta direção. A TI elabora, a organização decide.
- **Contratações de TIC** devem estar previstas no PDTIC (IN SGD 94).

### 2. Indicadores: KPI × KGI

| | KGI (meta) | KPI (desempenho) |
|---|---|---|
| Pergunta | Chegamos lá? | Estamos indo bem? |
| Natureza | Resultado (olha para trás) | Condutor (permite corrigir a tempo) |
| Exemplo | Disponibilidade anual ≥ 99,5% | % de patches aplicados no prazo no mês |

- **Bom indicador:** nome, fórmula, **meta**, **periodicidade**, fonte de dados, responsável.
- **BI e painéis** acompanham os KPIs.

## PARTE B — Projetos, valor agregado e Scrum

### 3. Projetos: PMBOK 7

- **12 princípios**, universais: valem para preditivo, ágil ou híbrido.
- **8 domínios de desempenho** (não opcionais): partes interessadas · equipe · abordagem e ciclo de vida · planejamento · trabalho do projeto · entrega · medição · incerteza.
- **5 grupos de processos** (iniciação, planejamento, execução, monitoramento e controle, encerramento) são do **PMBOK 6**. Não existem "5Ds".

### 4. Valor agregado (EVM)

| Sigla | Pergunta |
|---|---|
| **PV** | Quanto eu **planejava** ter executado até hoje? |
| **EV** | Quanto vale o que eu **fiz**? |
| **AC** | Quanto eu **gastei**? |

- **CPI = EV ÷ AC** (custo) · **SPI = EV ÷ PV** (prazo). **O EV fica sempre em cima.**
- Maior que 1 = bom; menor que 1 = ruim.
- Exemplo: PV 50 mil, EV 40 mil, AC 50 mil → CPI 0,8 (acima do custo) e SPI 0,8 (atrasado).

### 5. Scrum: papéis

| Papel | Faz | Não faz |
|---|---|---|
| **Product Owner** | Maximiza o valor; ordena o Product Backlog | Não diz como construir |
| **Scrum Master** | Facilita, ensina, remove impedimentos | Não atribui tarefas, não aprova entregas |
| **Developers** | Planejam e executam a Sprint, auto-organizados | Não recebem tarefas "de cima" |
