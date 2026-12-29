# Revisão — 27/12/2026 (domingo) — Bloco técnico em modo prova (BD, eng. de software, fundamentos) + discursiva real do CRP-SP (otimização de consultas)

**Tags:** `disc.tic` · `esp.tic.bd` · `esp.tic.engsw` · `esp.tic.fundamentos`  
**PDF:** `pessoal/gaby/revisao/2026-12-27_bloco-tecnico_discursiva-consultas/folha-de-estudo_bloco-tecnico_discursiva-consultas.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_bloco-tecnico_discursiva-consultas.pdf`, na mesma pasta)  
**Resumo aprofundado:** `pessoal/gaby/revisao/2026-12-27_bloco-tecnico_discursiva-consultas/resumo-aprofundado_bloco-tecnico_discursiva-consultas.pdf` (mais completo que esta folha, com as fontes oficiais)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-27_bloco-tecnico_discursiva-consultas.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-27_bloco-tecnico_discursiva-consultas_anki.tsv` (Anki/Quizlet) e `2026-12-27_bloco-tecnico_discursiva-consultas_notebooklm.md`  
**Discursiva (editor, 20 a 30 linhas):** [abrir](https://claude.ai/artifact/XmrRCB5mTWd785AaGvTRhW) · enunciado em `pessoal/gaby/simulados/gerados/2026-12-27_discursiva_otimizacao-consultas/discursiva.md` · padrão de resposta em arquivo separado  
**Bloco técnico em modo prova (40 itens reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-27_bloco-tecnico_modo-prova/` · [abrir](https://claude.ai/artifact/1PWz3pn1BojkScfrvQP8z6)  
**Fonte oficial:** PostgreSQL (Using EXPLAIN, Indexes); MySQL 8.4 (Optimization); padrão definitivo da Quadrix (CRP-SP 2025).

## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki |
| 0:15–0:45 | Ler as seções 1 e 2 |
| 0:45–2:00 | **Discursiva** no editor: 1h15, sem consulta |
| 2:00–2:20 | Abrir o padrão de resposta (arquivo separado) e marcar o que faltou |
| 2:20–2:35 | Pausa |
| 2:35–3:50 | **Bloco técnico** em modo prova: 40 itens, 1h15 |
| 3:50–4:30 | Entregar, ver o gabarito, baixar o resultado |
| 4:30–5:00 | "Teste-se" e flashcards |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · discursiva completa (seções 1 e 2) · bloco técnico pode ficar para outro dia · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora do horário, quando puder):** no **NotebookLM**, crie o notebook "Bloco técnico + discursiva — 27/12", adicione a fonte `2026-12-27_bloco-tecnico_discursiva-consultas.md` (pasta `audio/notebooklm/`) e, se quiser, o PDF do resumo aprofundado; gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Aprofundar** | `resumo-aprofundado_bloco-tecnico_discursiva-consultas.pdf` | Leia as partes em que a folha não bastou |
| 4 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 27/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 5 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_bloco-tecnico_discursiva-consultas.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 6 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 7 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 27/12 → nota | Uma frase por erro |
| 8 | **Marcar Feito** | Painel → card de 27/12 → **Feito** | Corrija as horas se precisar |
| 9 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-27_bloco-tecnico_discursiva-consultas_anki.tsv` · NotebookLM: fonte `2026-12-27_bloco-tecnico_discursiva-consultas_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** é a segunda discursiva **real** da Quadrix que você escreve, agora de banco de dados, e o bloco técnico treina o ritmo de prova com **40 itens reais** de três blocos do edital.

## 1. Como responder a discursiva de hoje (CRP-SP 2025)

Tema: **técnicas de otimização de consultas em bancos de dados relacionais**. Três aspectos, um parágrafo cada, 20 a 30 linhas:

| Aspecto | O que não pode faltar |
|---|---|
| a) importância | grande volume → consultas ruins consomem **CPU, memória e E/S**, causam **lentidão, bloqueios e indisponibilidade**; afetam decisões e usuários |
| b) técnicas (**nomeie pelo menos três**) | **índices** em colunas de WHERE, JOIN, ORDER BY e GROUP BY (evitam *full table scan*; custam nas escritas) · **evitar '%' no início do LIKE** · **EXPLAIN** (plano de execução) · selecionar só as colunas necessárias · estatísticas atualizadas · visões materializadas · particionamento |
| c) exemplo prático | tabela grande + consulta sem índice → varredura total → lentidão para a equipe → **solução**: criar o índice |

**Frase pronta:** "A ausência de índice na coluna utilizada como filtro obriga o SGBD a percorrer todos os registros da tabela, o que, em bases volumosas, degrada o tempo de resposta e compromete o atendimento ao usuário."

## 2. Otimização de consultas: o essencial

- **Índice** (árvore B, em geral): acelera a busca e a ordenação; **pesa** em INSERT, UPDATE e DELETE e ocupa espaço.
- **Consulta "sargável":** o filtro precisa permitir o uso do índice. Impedem o índice: função sobre a coluna (`WHERE YEAR(data) = 2026`), **coringa no início** (`LIKE '%silva'`), conversão de tipo implícita.
- **EXPLAIN / EXPLAIN ANALYZE:** mostra o **plano de execução** (varredura sequencial × busca por índice, tipo de junção, custo estimado).
- **Otimizador baseado em custo:** escolhe o plano com as **estatísticas** das tabelas; estatísticas velhas geram planos ruins.
- Outras: evitar `SELECT *`; filtrar cedo; paginar resultados; **visão materializada** para relatórios pesados; **particionamento** de tabelas enormes.

## 3. Temas do bloco técnico (para a correção)

- **UML:** casos de uso, classes, sequência, atividades (resumo de 23/12).
- **Git e repositórios:** commit local, push remoto, branch, merge; GitLab com CI/CD.
- **JSON** (pares chave-valor, objetos `{}` e listas `[]`, sem comentários) × **XML** (tags, atributos, mais verboso).
- **Ferramentas:** **GLPI** (central de serviços e inventário de ativos), **Zabbix** (monitoramento), **DokuWiki** (wiki sem banco de dados, em arquivos de texto).
- **macOS:** Terminal com **zsh** (não o CMD); **imagem/clonagem** de sistemas padroniza estações; **BYOD** exige política e MDM.
- **ETL:** extração → transformação → carga (resumo de 22/12).

## 4. Na fonte oficial

- **PostgreSQL, "Using EXPLAIN" e "Indexes"** ([postgresql.org/docs](https://www.postgresql.org/docs/current/using-explain.html)): o plano de execução e quando o índice é usado.
- **MySQL 8.4, "Optimization"** ([dev.mysql.com](https://dev.mysql.com/doc/refman/8.4/en/optimization.html)): índices, EXPLAIN, `LIKE` com coringa inicial não usa o índice B-tree.
- **Padrão definitivo da Quadrix (CRP-SP 2025)**: no arquivo separado `padrao-de-resposta_discursiva-otimizacao-consultas.md`. Abra só **depois** de escrever.

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | Índices aceleram consultas e não têm custo nas operações de escrita. |
| 2 | LIKE '%silva' impede o uso do índice na coluna. |
| 3 | EXPLAIN mostra o plano de execução da consulta. |
| 4 | Aplicar função sobre a coluna filtrada favorece o uso do índice. |
| 5 | O otimizador baseado em custo depende de estatísticas atualizadas. |
| 6 | Full table scan é sempre a melhor estratégia em tabelas grandes. |
| 7 | Na discursiva, basta citar uma técnica de otimização no aspecto b. |
| 8 | O exemplo prático deve trazer o problema e a solução. |
| 9 | JSON admite comentários dentro do documento. |
| 10 | O GLPI é ferramenta de central de serviços e inventário. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| | | | |

## Amanhã

**28/12 (segunda):** Ética no serviço público, Lei de Acesso à Informação (Lei 12.527) e Lei Anticorrupção (Lei 12.846).
