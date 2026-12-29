# Revisão — 11/12/2026 (sexta) — ITIL 4: valor, sistema de valor de serviço, dimensões, princípios, mudanças e central de serviço

**Tags:** `esp.tic.govti`  
**PDF:** `pessoal/gaby/revisao/2026-12-11_itil-4/folha-de-estudo_itil-4.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_itil-4.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-11_itil-4.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-11_itil-4_anki.tsv` (Anki/Quizlet) e `2026-12-11_itil-4_notebooklm.md`  
**Caderno C/E (16 itens, 11 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-11_itil-4/` · [abrir](https://claude.ai/artifact/FWDfpUR5zCuAi6HagmQjnb)  
**Fonte oficial:** AXELOS, *ITIL 4 Foundation* (2019).

> **Replanejado em 08/12:** este conteúdo era de 07/12.

## Roteiro do dia (2 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:10 | **Revisão espaçada:** Anki (o que vencer hoje) |
| 0:10–0:45 | Ler as seções da folha |
| 0:45–1:35 | Caderno (16 itens), sem consultar |
| 1:35–2:00 | "Teste-se" · conferir o gabarito · "Meus erros do dia" · baixar o resultado do caderno |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 1, 4 e 5 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "ITIL 4 — 11/12", adicione a fonte `2026-12-11_itil-4.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 11/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_itil-4.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 11/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 11/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-11_itil-4_anki.tsv` · NotebookLM: fonte `2026-12-11_itil-4_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** ITIL aparece em **6 provas Quadrix** do acervo, e a banca mistura ITIL 2011 com ITIL 4. Você já viu incidente × problema × requisição em 27/11; hoje é o resto: o modelo do ITIL 4, mudanças e central de serviço.

## 1. Valor cocriado e sistema de valor de serviço (SVS)

- **Valor é cocriado** entre provedor e consumidor; o foco é o **resultado do cliente**, não só a entrega.
- **SVS (5 componentes):** princípios orientadores · governança · **cadeia de valor de serviço** · práticas · melhoria contínua.
- **Cadeia de valor (6 atividades):** planejar · melhorar · engajar · desenho e transição · obter/construir · entregar e suportar. É **flexível**: as atividades se combinam em fluxos de valor, sem ordem fixa.

## 2. Quatro dimensões e sete princípios

| Dimensão | Pergunta |
|---|---|
| Organizações e pessoas | Quem usa, quem opera, que cultura e treinamento? |
| Informação e tecnologia | Que software, dados e infraestrutura? |
| Parceiros e fornecedores | Quem de fora participa? |
| Fluxos de valor e processos | Como o trabalho anda do pedido ao resultado? |

- **7 princípios orientadores:** foco no valor · **comece de onde você está** (aproveite o que funciona) · progrida iterativamente com feedback · colabore e promova visibilidade · pense e trabalhe holisticamente · mantenha simples e prático · **otimize e automatize** (nessa ordem).

## 3. ITIL 2011 (v3) × ITIL 4

| ITIL v3 / 2011 | ITIL 4 |
|---|---|
| Ciclo de vida de **5 estágios**: estratégia → desenho → transição → **operação** → melhoria contínua | SVS + cadeia de valor |
| Processos | **Práticas** (34) |

- **Operação de serviço (v3):** dia a dia, entregar e suportar nos níveis acordados (SLAs); abriga service desk, incidentes, requisições, eventos, acesso e problemas.
- Pegadinha: listas de "etapas" com cara de projeto (desenvolvimento, implementação, treinamento).

## 4. Gerenciamento de mudanças

- **Objetivo:** maximizar mudanças **bem-sucedidas**: avaliar riscos, autorizar e organizar o cronograma.
- **Padrão:** baixo risco, rotineira, **pré-autorizada** (criar conta de e-mail de servidor novo).
- **Normal:** avaliada e autorizada caso a caso (migrar o banco do sistema de inscrições).
- **Emergencial:** o quanto antes, com autorização acelerada (corrigir vulnerabilidade explorada).
- As **três** estão no escopo. Manter a infraestrutura disponível é do gerenciamento de **disponibilidade**.

## 5. Central de serviço, níveis de suporte e base de conhecimento

- **Central de serviço:** **ponto único de contato**; registra incidentes **e** requisições; também é **proativa** (comunica mudanças, sugere melhorias).
- **Ticketing** registra tudo, não só falhas críticas.
- **1º nível:** atende, registra, resolve o simples. **2º nível:** logs, reconfiguração, reinstalação. **3º nível:** especialistas e fornecedores.
- **Base de conhecimento:** para todos que precisam, inclusive o usuário (autoatendimento).

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | No ITIL 4, o valor é cocriado entre provedor e consumidor. |
| 2 | A cadeia de valor de serviço tem seis atividades. |
| 3 | A cadeia de valor é uma sequência fixa de etapas. |
| 4 | Governança é uma das quatro dimensões do ITIL 4. |
| 5 | 'Comece de onde você está' manda recomeçar do zero. |
| 6 | O ITIL 4 recomenda otimizar antes de automatizar. |
| 7 | Os estágios do ITIL 2011 incluem desenvolvimento e treinamento. |
| 8 | A operação de serviço entrega os serviços nos níveis acordados. |
| 9 | A mudança padrão é pré-autorizada. |
| 10 | O gerenciamento de mudanças cuida só das mudanças emergenciais. |
| 11 | Manter a infraestrutura disponível é objetivo do gerenciamento de mudanças. |
| 12 | A central de serviço é o ponto único de contato com os usuários. |
| 13 | O 2º nível de suporte faz o atendimento direto ao usuário. |
| 14 | A base de conhecimento é restrita a especialistas. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| Teste-se 2 · cadeia de valor tem 6 atividades | E | **C** | Planejar, melhorar, engajar, desenho e transição, obter/construir, entregar e suportar. |

## Amanhã

**12/12 (sábado):** COBIT 2019 + riscos de TIC (governança × gestão, objetivos EDM/APO/BAI/DSS/MEA, fatores de desenho; identificar, analisar e tratar riscos).
