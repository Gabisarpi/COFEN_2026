# Resumo aprofundado — 14/12 · Planejamento e controle de TIC: PDTIC, indicadores, projetos (PMBOK e valor agregado) e Scrum

> **Prova:** P3 (gestão e planejamento de TIC; gerenciamento de projetos).
> **Fontes oficiais usadas:** SISP/SGD, *Guia de PDTIC do SISP* e Portaria SGD/ME nº 778/2019 ([gov.br/governodigital](https://www.gov.br/governodigital)); IN SGD/ME 94/2022, art. 6º; PMI, *PMBOK Guide* 7ª edição (2021) e 8ª edição (novembro de 2025) ([pmi.org](https://www.pmi.org/standards/pmbok)); PMI, *Practice Standard for Earned Value Management*; Schwaber e Sutherland, *The Scrum Guide* (2020) ([scrumguides.org](https://scrumguides.org)).
> **Atenção ao PMBOK:** o PMI lançou a **8ª edição em novembro de 2025**. As provas da Quadrix de 2025 e 2026 ainda cobram a **7ª** (12 princípios, 8 domínios). Saiba as duas e leia o que o item cita.

## 1. Por que este assunto cai

As atribuições do 407 incluem "normas e padrões de TIC; relatórios e indicadores; supervisão de processos". A Quadrix cobra o **PDTIC** (o que é, quem aprova), **KPI × KGI**, **PMBOK** e conta de **valor agregado**, além dos papéis e eventos do **Scrum**.

## 2. PDTIC (Plano Diretor de Tecnologia da Informação e Comunicação)

- **O que é:** instrumento de **diagnóstico, planejamento e gestão** dos recursos e processos de TIC, para um período determinado (em geral **2 a 4 anos**), que visa atender às necessidades de informação e tecnologia do órgão.
- **Três perguntas:** onde estamos (**diagnóstico**, inventário de necessidades) → aonde queremos chegar (necessidades **priorizadas**, metas) → como chegar (**plano de ações**, de pessoal, orçamentário, de **gestão de riscos**).
- **Alinhamento:** ao **planejamento estratégico** do órgão e à **Estratégia de Governo Digital**.
- **Aprovação:** pelo **Comitê de Governança Digital** (ou de TIC) e pela **alta direção**. A TI elabora; a organização decide e patrocina.
- **Ligação com contratações:** pela IN SGD 94 (art. 6º), as contratações de TIC devem estar em **consonância com o PDTIC** e no **Plano de Contratações Anual**.
- **Revisão periódica:** o PDTIC é acompanhado e revisado durante a vigência.

## 3. Indicadores: KPI × KGI

| | **KGI** (indicador de meta) | **KPI** (indicador de desempenho) |
|---|---|---|
| Pergunta | atingimos o objetivo? | o processo está indo bem? |
| Natureza | **resultado**, olha para trás (*lag*) | **condutor**, permite corrigir a tempo (*lead*) |
| Exemplo | disponibilidade anual do sistema de inscrições ≥ 99,5% | % de patches aplicados no prazo no mês |

- **Bom indicador:** nome, **fórmula**, **meta**, **periodicidade**, **fonte** dos dados, **responsável**, **polaridade** (quanto maior, melhor ou pior).
- **Critérios SMART** para metas: específica, mensurável, atingível, relevante e com prazo.
- **BSC** (*Balanced Scorecard*): quatro perspectivas, **financeira, clientes, processos internos, aprendizado e crescimento**; no setor público, a perspectiva da sociedade costuma ficar no topo.
- **Relatórios gerenciais** e **painéis** (BI) acompanham os indicadores.

## 4. Gerenciamento de projetos: PMBOK

### PMBOK 7ª edição (2021): o que as provas recentes cobram

- **12 princípios**, válidos para qualquer abordagem (preditiva, ágil ou híbrida): ser um **administrador diligente**; criar um ambiente **colaborativo** de equipe; engajar as **partes interessadas**; focar no **valor**; reconhecer as **interações do sistema**; demonstrar **liderança**; **adaptar** (*tailoring*) conforme o contexto; incorporar **qualidade**; navegar a **complexidade**; otimizar as respostas aos **riscos**; adotar **adaptabilidade e resiliência**; habilitar a **mudança**.
- **8 domínios de desempenho:** partes interessadas · equipe · abordagem de desenvolvimento e ciclo de vida · planejamento · trabalho do projeto · entrega · medição · incerteza.
- A 7ª edição **abandonou** a organização por áreas de conhecimento e por processos como estrutura principal.

### PMBOK 6ª edição (2017): ainda aparece em itens

- **5 grupos de processos:** iniciação · planejamento · execução · monitoramento e controle · encerramento.
- **10 áreas de conhecimento:** integração, escopo, cronograma, custos, qualidade, recursos, comunicações, riscos, aquisições e partes interessadas; **49 processos**.

### PMBOK 8ª edição (novembro de 2025): o que mudou

- Segundo o PMI, mantém a base de princípios e domínios da 7ª, mas **simplifica**: **6 princípios** centrais, **7 domínios de desempenho** e reintroduz orientação de processo de forma **não prescritiva** (as "áreas de foco"), com mais conteúdo sobre IA, PMO e aquisições.

## 5. Valor agregado (EVM)

| Sigla | Nome | Pergunta |
|---|---|---|
| **PV** | valor planejado | quanto eu **planejava** ter executado até hoje? |
| **EV** | valor agregado | quanto **vale o que eu fiz**? |
| **AC** | custo real | quanto eu **gastei** de fato? |
| **BAC** | orçamento no término | qual o orçamento total? |

| Fórmula | Interpretação |
|---|---|
| **CV = EV − AC** | negativo = acima do custo |
| **SV = EV − PV** | negativo = atrasado |
| **CPI = EV ÷ AC** | < 1 = gastando mais do que agrega |
| **SPI = EV ÷ PV** | < 1 = atrasado |
| **EAC = BAC ÷ CPI** | estimativa do custo final, se o desempenho de custo continuar igual |

**O EV fica sempre em cima (ou na frente).** Exemplo: PV 50 mil, EV 40 mil, AC 50 mil → CV = −10 mil, SV = −10 mil, CPI = 0,8 (acima do custo), SPI = 0,8 (atrasado). Com BAC de 200 mil, EAC = 200 ÷ 0,8 = **250 mil**.

## 6. Scrum (Guia do Scrum, 2020)

**Pilares do empirismo:** **transparência, inspeção e adaptação**. **Valores:** compromisso, foco, abertura, respeito e coragem.

| Responsabilidade | Faz | Não faz |
|---|---|---|
| **Product Owner** | maximiza o **valor** do produto; gerencia e **ordena o Product Backlog**; é **uma pessoa**, não um comitê | não diz como construir |
| **Scrum Master** | responde pela **eficácia** do Scrum; ensina, facilita, remove impedimentos; é um **líder que serve** | não atribui tarefas nem aprova entregas |
| **Developers** | criam o incremento; montam o **Sprint Backlog**; seguem a **Definição de Pronto** | não recebem tarefas "de cima" |

- **Time Scrum:** pequeno, em geral **10 pessoas ou menos**, sem sub-times nem hierarquia.

| Evento | Duração máxima (Sprint de 1 mês) | Para quê |
|---|---|---|
| **Sprint** | **até 1 mês** | contêiner de todos os eventos |
| **Sprint Planning** | **8 h** | por que, o quê e como |
| **Daily Scrum** | **15 min** | inspecionar o progresso rumo à **meta da Sprint**; é dos **Developers** |
| **Sprint Review** | **4 h** | inspecionar o resultado com as partes interessadas |
| **Sprint Retrospective** | **3 h** | melhorar qualidade e eficácia |

| Artefato | Compromisso |
|---|---|
| **Product Backlog** | **Meta do Produto** |
| **Sprint Backlog** | **Meta da Sprint** |
| **Incremento** | **Definição de Pronto** |

## 7. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| o PDTIC é aprovado pela própria área de TI | pelo **comitê de governança** e pela alta direção |
| KPI mede se a meta foi atingida | isso é **KGI**; KPI mede o **desempenho** do processo |
| o PMBOK 7 tem 5 grupos de processos | isso é o **PMBOK 6**; o 7 tem **12 princípios e 8 domínios** |
| os princípios do PMBOK 7 valem só para projetos preditivos | valem para **qualquer** abordagem |
| CPI = AC ÷ EV | **EV ÷ AC** |
| SPI maior que 1 indica atraso | indica **adiantamento** |
| o Scrum Master atribui tarefas aos desenvolvedores | os **Developers** se auto-organizam |
| o Product Owner pode ser um comitê | é **uma pessoa** |
| a Daily dura 30 minutos | **15 minutos** |

## 8. Quadro de memorização

- **PDTIC:** diagnóstico → priorização → plano; aprovado pelo **comitê** e pela **alta direção**; contratações **alinhadas** a ele.
- **KGI = chegamos? · KPI = estamos indo bem?**
- **PMBOK 6: 5 grupos + 10 áreas · PMBOK 7: 12 princípios + 8 domínios · PMBOK 8: 6 princípios + 7 domínios.**
- **EV em cima:** CPI = EV/AC · SPI = EV/PV · CV = EV − AC · SV = EV − PV.
- Scrum: **3 responsabilidades · 5 eventos · 3 artefatos com 3 compromissos · Daily 15 min · Sprint ≤ 1 mês.**

## Fontes

- SGD/MGI, Guia de PDTIC do SISP e Portaria SGD/ME nº 778/2019: <https://www.gov.br/governodigital>
- PMI, *PMBOK Guide*, 7ª edição (2021) e 8ª edição (2025): <https://www.pmi.org/standards/pmbok>
- Schwaber e Sutherland, *The Scrum Guide* (novembro de 2020): <https://scrumguides.org>
- Kaplan e Norton, *The Balanced Scorecard* (1996).
