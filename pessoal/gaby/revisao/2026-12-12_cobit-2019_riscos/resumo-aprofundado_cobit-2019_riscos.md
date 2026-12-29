# Resumo aprofundado — 12/12 · COBIT 2019 + gestão de riscos de TIC

> **Prova:** P3 (governança de TI, gestão de riscos, auditoria).
> **Fontes oficiais usadas:** ISACA, *COBIT 2019 Framework: Introduction and Methodology* e *Governance and Management Objectives*; ABNT NBR ISO 31000:2018 (gestão de riscos); ABNT NBR ISO/IEC 27005 (riscos de segurança da informação). As publicações são pagas; o conteúdo está parafraseado.

## 1. Por que este assunto cai

O perfil do cargo 407 é **infraestrutura + governança, auditoria e contratos**. COBIT e gestão de riscos aparecem nas provas da Quadrix de 2025 e 2026 para analista de TI de conselhos, e a discursiva mais parecida com a do 407 (CREFITO-17 2026) pedia **indicadores e riscos com ITIL e COBIT**.

## 2. Governança × gestão

| | **Governança** | **Gestão** |
|---|---|---|
| Quem | conselho, alta direção (no Cofen: **Plenário** e Diretoria) | gerentes e equipes (no Cofen: **DTIC**) |
| Faz | **avalia** as necessidades e opções, **direciona** (prioriza e decide) e **monitora** o desempenho e a conformidade | **planeja, constrói, executa e monitora** as atividades, alinhada à direção da governança |
| Domínio COBIT | **EDM** | **APO · BAI · DSS · MEA** |

## 3. Os 40 objetivos de governança e gestão

| Domínio | Significado | Qtd. | Exemplos |
|---|---|---|---|
| **EDM** | Avaliar, Direcionar e Monitorar (*Evaluate, Direct and Monitor*) | **5** | EDM01 garantir a definição e manutenção do framework de governança; EDM03 garantir a otimização do risco |
| **APO** | Alinhar, Planejar e Organizar | **14** | APO01 gerenciar o framework de gestão de I&T; APO12 gerenciar riscos; APO13 gerenciar segurança |
| **BAI** | Construir, Adquirir e Implementar (*Build, Acquire and Implement*) | **11** | BAI03 gerenciar a construção e identificação de soluções; BAI06 gerenciar mudanças de TI |
| **DSS** | Entregar, Servir e Suportar (*Deliver, Service and Support*) | **6** | DSS02 gerenciar requisições e incidentes; DSS04 gerenciar continuidade; DSS05 gerenciar serviços de segurança |
| **MEA** | Monitorar, Avaliar e Analisar (*Monitor, Evaluate and Assess*) | **4** | MEA01 desempenho e conformidade; MEA03 conformidade com requisitos externos; MEA04 garantia (*assurance*) |

**Gancho:** *EDM manda · APO planeja · BAI constrói · DSS opera · MEA confere.* MEA tem "monitorar" no nome, mas é **gestão**.

## 4. Princípios, componentes e fatores de desenho

**Seis princípios do sistema de governança:**

1. prover **valor** às partes interessadas;
2. abordagem **holística**;
3. sistema de governança **dinâmico**;
4. governança **distinta** da gestão;
5. **adaptado** (*tailored*) às necessidades da organização;
6. sistema de governança **de ponta a ponta**.

**Três princípios do framework de governança:** baseado em **modelo conceitual**; **aberto e flexível**; **alinhado a padrões** relevantes (ITIL, ISO, TOGAF etc.).

**Sete componentes** do sistema de governança (antes chamados "habilitadores"): processos · estruturas organizacionais · princípios, políticas e frameworks · informação · cultura, ética e comportamento · pessoas, habilidades e competências · serviços, infraestrutura e aplicações. Atuam **juntos**, sem sequência obrigatória.

**Fatores de desenho** (*design factors*, 11): estratégia, metas corporativas, perfil de risco, questões de I&T, ameaças, requisitos de conformidade, papel da TI, modelo de fornecimento (*sourcing*), métodos de implementação, estratégia de adoção de tecnologia e **porte** da organização. São eles que tornam o sistema **sob medida**.

**Cascata de metas:** necessidades das partes interessadas → **metas corporativas** → **metas de alinhamento** → objetivos de governança e gestão.

**Capacidade dos processos:** níveis de **0 a 5**, baseados no **CMMI**.

## 5. Gestão de riscos (ISO 31000:2018)

- **Risco** = efeito da **incerteza** sobre os objetivos. Na prática: **nível de risco = probabilidade × impacto**.
- **Princípios** (o primeiro é a finalidade): a gestão de riscos **cria e protege valor**; deve ser integrada, estruturada e abrangente, personalizada, inclusiva, dinâmica, baseada na melhor informação disponível, considerar fatores humanos e culturais e promover melhoria contínua.
- **Estrutura:** liderança e comprometimento no centro; integração, concepção, implementação, avaliação e melhoria.
- **Processo:**
  1. comunicação e consulta (durante todo o processo);
  2. escopo, contexto e critérios;
  3. **processo de avaliação de riscos**: **identificação → análise → avaliação**;
  4. **tratamento**;
  5. monitoramento e análise crítica;
  6. registro e relato.

| Conceito | O que é |
|---|---|
| **Risco inerente** | antes de qualquer controle |
| **Risco residual** | o que sobra depois dos controles; **nunca é zero** |
| **Apetite a risco** | quanto risco a organização aceita para atingir seus objetivos |

| Resposta | Exemplo no Cofen |
|---|---|
| **Evitar** | não expor o banco de dados na internet; não fazer a atividade arriscada |
| **Mitigar** (reduzir) | backup externo, MFA, firewall, redundância |
| **Transferir / compartilhar** | seguro; contrato com SLA e multa; nuvem com responsabilidade compartilhada |
| **Aceitar** (reter) | lentidão do site à noite, de impacto baixo, com decisão registrada |

**Transferir não elimina o risco:** o evento ainda pode acontecer, e a organização continua responsável perante o cidadão.

- **Controles por momento:** **preventivo** (evita: controle de acesso), **detectivo** (descobre: log, auditoria, IDS), **corretivo** (corrige: restauração de backup).
- **Três linhas** (modelo do IIA, 2020): 1ª linha a gestão operacional, 2ª linha gestão de riscos e conformidade, 3ª linha **auditoria interna** independente. Na Lei 14.133, o art. 169 usa a ideia de linhas de defesa nas contratações.

## 6. Riscos na infraestrutura (como cai)

- Automação **reduz**, não **elimina**, o risco de falha humana.
- Patches e firmware: aplicar de forma **planejada e testada**, sem esperar a exploração.
- **Implantação em fases** limita o impacto; **big bang** concentra o risco.
- **Mudanças** passam pela avaliação de risco (ITIL, habilitação de mudança; COBIT, BAI06).

## 7. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| governança executa e gestão monitora | governança **avalia, direciona e monitora**; gestão **planeja, constrói, executa e monitora** |
| o COBIT 2019 tem 37 processos | **40 objetivos** (37 era o COBIT 5) |
| MEA é domínio de governança | é de **gestão**; governança é só **EDM** |
| o COBIT é genérico e se aplica igual a toda organização | é **sob medida**, via fatores de desenho |
| os componentes seguem sequência linear | atuam **juntos** |
| transferir o risco elimina o risco | **não elimina** |
| controles bem implantados zeram o risco | sempre há **risco residual** |
| a análise de risco vem antes da identificação | **identificar → analisar → avaliar** |

## 8. Quadro de memorização

- **EDM 5 · APO 14 · BAI 11 · DSS 6 · MEA 4 = 40.**
- **6 princípios do sistema + 3 do framework · 7 componentes · 11 fatores de desenho · capacidade 0–5.**
- Risco = **probabilidade × impacto**; residual **nunca é zero**.
- Respostas: **evitar · mitigar · transferir · aceitar**.
- ISO 31000: **identificar → analisar → avaliar → tratar**, com comunicação e monitoramento o tempo todo.

## Fontes

- ISACA, *COBIT 2019 Framework: Introduction and Methodology* e *COBIT 2019 Framework: Governance and Management Objectives*: <https://www.isaca.org/resources/cobit>
- ABNT NBR ISO 31000:2018, *Gestão de riscos: diretrizes*.
- IIA, *The IIA's Three Lines Model* (2020): <https://www.theiia.org>
- Lei nº 14.133/2021, art. 169.
