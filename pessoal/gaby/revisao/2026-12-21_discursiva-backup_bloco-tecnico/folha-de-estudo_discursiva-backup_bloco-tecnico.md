# Revisão — 21/12/2026 (segunda) — Discursiva real (CRQ-RS 2026: backup e recovery) + bloco técnico em modo prova

**Tags:** `disc.tic` · `esp.tic.infra` · `esp.tic.redes`  
**PDF:** `pessoal/gaby/revisao/2026-12-21_discursiva-backup_bloco-tecnico/folha-de-estudo_discursiva-backup_bloco-tecnico.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_discursiva-backup_bloco-tecnico.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-21_discursiva-backup_bloco-tecnico.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-21_discursiva-backup_bloco-tecnico_anki.tsv` (Anki/Quizlet) e `2026-12-21_discursiva-backup_bloco-tecnico_notebooklm.md`  
**Discursiva (editor, 20 a 30 linhas):** [abrir](https://claude.ai/artifact/2jj6UNUg2MUqVPFjoLmL7B) · enunciado em `pessoal/gaby/simulados/gerados/2026-12-21_discursiva_backup/discursiva.md` · padrão de resposta em arquivo separado  
**Bloco técnico em modo prova (39 itens reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-21_bloco-tecnico_modo-prova/` · [abrir](https://claude.ai/artifact/Pz4TqQCh4ModKhoyhuqUq1)  
**Fonte oficial:** CERT.br (fascículo Backup), NIST SP 800-34, padrão definitivo da Quadrix (CRQ-RS 2026).



## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki |
| 0:15–0:45 | Leitura dirigida CERT.br (seção 2) + seções 1 e 3 |
| 0:45–2:00 | **Discursiva** no editor: 1h15, sem consulta, 20 a 30 linhas |
| 2:00–2:20 | Abrir o padrão de resposta (arquivo separado) e marcar o que faltou |
| 2:20–2:35 | Pausa |
| 2:35–3:50 | **Bloco técnico** em modo prova: 39 itens, 1h15 |
| 3:50–4:30 | Entregar, ver o gabarito, baixar o resultado |
| 4:30–5:00 | "Teste-se" e flashcards |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · discursiva completa (seções 1 a 3) · bloco técnico pode ficar para 22/12 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "Discursiva backup — 21/12", adicione a fonte `2026-12-21_discursiva-backup_bloco-tecnico.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 21/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_discursiva-backup_bloco-tecnico.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 21/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 21/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-21_discursiva-backup_bloco-tecnico_anki.tsv` · NotebookLM: fonte `2026-12-21_discursiva-backup_bloco-tecnico_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** a discursiva vale muito na sua nota, e esta é uma **prova real** da Quadrix de 2026 para cargo de informática de conselho, com padrão de resposta oficial. O bloco técnico treina o ritmo de prova.

## 1. Como responder a discursiva de hoje (CRQ-RS 2026)

É **estudo de caso**: o texto tem de falar do **CRQ-V** e do **incidente** (atualização que corrompeu registros de fiscalização + falha física do equipamento de armazenamento + dúvidas sobre periodicidade, validação e recuperação). Três aspectos, um parágrafo cada, 20 a 30 linhas:

| Aspecto | O que não pode faltar |
|---|---|
| a) importância + **pelo menos 3 práticas** | disponibilidade, integridade e recuperação dos dados do conselho; **nomear 3 ou mais** práticas (periodicidade pelo RPO, 3-2-1, cópia offline/imutável, retenção e versões, teste de restauração, criptografia) |
| b) recovery com integridade | etapas **em ordem**: conter → avaliar extensão → escolher ponto íntegro → restaurar em ambiente controlado → aplicar incrementais/logs → verificar integridade e consistência → testar → voltar à produção monitorando |
| c) medidas técnicas e administrativas | política formal com RPO/RTO e responsáveis; monitoramento e alertas; credenciais segregadas e MFA; redundância (**sem** substituir backup); testes e exercícios; gestão de mudanças; capacitação |

## 2. Leitura dirigida: CERT.br, fascículo Backup

Leia o fascículo ([cartilha.cert.br/fasciculos](https://cartilha.cert.br/fasciculos/)) **antes** de escrever, com estas perguntas:

1. Quantas cópias a cartilha recomenda e onde guardá-las?
2. Por que não deixar a mídia conectada o tempo todo?
3. Como saber se o backup funciona?

**Termos-âncora para usar no texto:** cópias em locais diferentes · mídia desconectada · teste periódico de restauração · criptografia · periodicidade conforme a necessidade.

Trechos literais curtos: "Não deixe as mídias conectadas o tempo todo"; "de tempos em tempos, acessar seus backups evita surpresas"; "Habilite criptografia sempre que possível".

## 3. Frases prontas

- "A periodicidade das cópias deve decorrer do limite aceitável de perda de dados (RPO) dos sistemas do CRQ-V."
- "A redundância de equipamentos melhora a disponibilidade, mas não substitui o backup, pois replica também dados corrompidos."
- "Antes do retorno à produção, devem ser verificadas a integridade e a consistência referencial dos registros restaurados."

## 4. Bloco técnico em modo prova

39 itens reais **ainda não vistos** (redes, Linux, nuvem, virtualização, VDI, manutenção e monitoramento), em blocos inteiros da prova original, 1h15, sem consulta. Gabarito e resolução só depois de **Entregar prova**. Cada erro anula um acerto: na dúvida real, deixe em branco.

## 5. Na fonte oficial

- **CERT.br**, fascículo Backup (seção 2).
- **NIST SP 800-34 Rev. 1**: plano de contingência com BIA, estratégias de recuperação e **testes, treinamento e exercícios**.
- **Padrão definitivo de resposta da Quadrix (CRQ-RS 2026)**: está no arquivo separado `padrao-de-resposta_discursiva-backup.md`. Abra só **depois** de escrever.

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | Numa discursiva de estudo de caso, basta explicar os conceitos sem citar a situação. |
| 2 | O aspecto a) exige pelo menos três práticas de backup. |
| 3 | Na recuperação, restaura-se direto em produção para ganhar tempo. |
| 4 | A redundância de storage substitui o backup. |
| 5 | O RPO orienta a periodicidade do backup. |
| 6 | Segundo o CERT.br, é bom acessar os backups de tempos em tempos. |
| 7 | No modo prova da Quadrix, chutar na dúvida aumenta a nota esperada. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| | | | |

## Amanhã

**22/12 (terça):** Banco de dados (modelagem e normalização, SQL, SGBDs, NoSQL, DW e ETL).
