# Revisão — 12/12/2026 (sábado) — COBIT 2019 + gestão de riscos de TIC

**Tags:** `esp.tic.govti` · `esp.tic.gestao`  
**PDF:** `pessoal/gaby/revisao/2026-12-12_cobit-2019_riscos/folha-de-estudo_cobit-2019_riscos.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_cobit-2019_riscos.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-12_cobit-2019_riscos.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-12_cobit-2019_riscos_anki.tsv` (Anki/Quizlet) e `2026-12-12_cobit-2019_riscos_notebooklm.md`  
**Caderno C/E (14 itens, 10 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-12_cobit-2019_riscos/` · [abrir](https://claude.ai/artifact/VnE7wsJ41kUNAHD9ozqhwq)  
**Fonte oficial:** ISACA, *COBIT 2019 Framework*; ABNT NBR ISO 31000:2018.

> **Replanejado em 08/12:** este conteúdo era de 08/12.

## Roteiro do dia (2 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:10 | **Revisão espaçada:** Anki (o que vencer hoje) |
| 0:10–0:45 | Ler as seções da folha |
| 0:45–1:35 | Caderno (14 itens), sem consultar |
| 1:35–2:00 | "Teste-se" · conferir o gabarito · "Meus erros do dia" · baixar o resultado do caderno |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 1 e 3 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "COBIT + riscos — 12/12", adicione a fonte `2026-12-12_cobit-2019_riscos.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 12/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_cobit-2019_riscos.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 12/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 12/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-12_cobit-2019_riscos_anki.tsv` · NotebookLM: fonte `2026-12-12_cobit-2019_riscos_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** COBIT e riscos são o lado **gerencial** do 407: 10 itens reais em 6 provas Quadrix, e é o tema da discursiva do CREFITO-17 que você fará em 02/01.

## 1. Governança × gestão e os 40 objetivos

| | Governança | Gestão |
|---|---|---|
| Quem | Conselho e alta direção (no Coren: Plenário e Diretoria) | Gerentes e equipes (no Coren: DTIC) |
| Faz | **Avalia, direciona, monitora** | Planeja, constrói, executa, monitora |
| Domínio | **EDM** | **APO · BAI · DSS · MEA** |

- **40 objetivos:** EDM 5 · APO 14 · BAI 11 · DSS 6 · MEA 4.
- **Gancho:** *EDM manda, APO planeja, BAI constrói, DSS opera, MEA confere.*
- MEA tem "monitorar" no nome, mas é **gestão**.

## 2. Princípios, componentes e fatores de desenho

- **Princípios do sistema de governança:** entregar valor · holístico · dinâmico · governança distinta de gestão · **sob medida** · de ponta a ponta.
- **Fatores de desenho** (design factors) tornam o sistema sob medida: estratégia, metas, perfil de risco, questões de I&T, ameaças, conformidade, papel da TI, modelo de fornecimento, métodos de implementação, adoção de tecnologia, porte.
- **7 componentes:** processos · estruturas organizacionais · princípios, políticas e frameworks · informação · cultura, ética e comportamento · pessoas, habilidades e competências · serviços, infraestrutura e aplicações.
- Componentes atuam **juntos**, sem sequência obrigatória.
- Pegadinhas: "genérico e universal", "sequência linear", "centrado só em processos".

## 3. Gestão de riscos: inerente, residual e respostas

- **Nível de risco = probabilidade × impacto.**
- **Inerente:** antes de qualquer controle. **Residual:** o que sobra depois (não é zero).

| Resposta | Exemplo no Coren |
|---|---|
| **Evitar** | Não expor o sistema na internet |
| **Mitigar** | Backup externo, MFA, firewall |
| **Transferir / compartilhar** | Seguro; contrato com SLA e multa |
| **Aceitar** | Lentidão do site à noite (impacto baixo) |

- **Transferir não elimina o risco**: o evento ainda pode acontecer; os controles continuam.

## 4. Riscos na prática da infraestrutura

- Automação **reduz**, não **elimina**, o risco de falha.
- Patches e firmware: aplicar de forma **planejada e testada**; não esperar a exploração.
- **Implantação em fases** (por módulo ou unidade) limita o impacto; o oposto é o **big bang**.

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | EDM é o domínio de governança do COBIT 2019. |
| 2 | MEA é domínio de governança. |
| 3 | O COBIT 2019 tem 40 objetivos de governança e gestão. |
| 4 | O COBIT 2019 é genérico: a mesma configuração vale para qualquer organização. |
| 5 | Os componentes do COBIT 2019 seguem uma sequência linear obrigatória. |
| 6 | Porte da organização é um fator de desenho. |
| 7 | Risco inerente é o que sobra depois dos controles. |
| 8 | Transferir o risco elimina a sua ocorrência. |
| 9 | Aceitar o risco é resposta admissível. |
| 10 | O risco residual deve ser sempre zero. |
| 11 | Automatizar atualizações elimina o risco de falhas. |
| 12 | A implantação em fases limita o impacto de uma falha. |
| 13 | Governança cabe à alta direção. |
| 14 | A gestão, no COBIT, é exclusiva do service desk. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| Teste-se 14/14 | — | — | Sem erros. |

## Amanhã

**13/12 (domingo):** 1ª discursiva real (DNS, CFN 2024): aprender o formato de 20 a 30 linhas.
