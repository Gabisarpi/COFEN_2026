# Fonte NotebookLM — 27/12/2026 (domingo) — Bloco técnico em modo prova (BD, eng. de software, fundamentos) + discursiva real do CRP-SP (otimização de consultas)

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~20 min: ouça a parte A **antes** de escrever). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Bloco técnico + discursiva — 27/12` e faça upload **deste arquivo** (e, se quiser, do PDF do resumo aprofundado do dia em `pessoal/gaby/revisao/2026-12-27_bloco-tecnico_discursiva-consultas/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Discursiva e otimização de consultas):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: os três aspectos da discursiva do CRP-SP e o que não pode faltar em cada um, índices e seu custo, coringa no início do LIKE, consulta sargável, EXPLAIN e o otimizador baseado em custo. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Temas do bloco técnico):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: UML, Git, JSON × XML, GLPI, Zabbix e DokuWiki, macOS e clonagem de sistemas, BYOD e ETL. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Discursiva e otimização de consultas

**Por que hoje importa:** é a segunda discursiva **real** da Quadrix que você escreve, agora de banco de dados, e o bloco técnico treina o ritmo de prova com **40 itens reais** de três blocos do edital.

### 1. Como responder a discursiva de hoje (CRP-SP 2025)

Tema: **técnicas de otimização de consultas em bancos de dados relacionais**. Três aspectos, um parágrafo cada, 20 a 30 linhas:

| Aspecto | O que não pode faltar |
|---|---|
| a) importância | grande volume → consultas ruins consomem **CPU, memória e E/S**, causam **lentidão, bloqueios e indisponibilidade**; afetam decisões e usuários |
| b) técnicas (**nomeie pelo menos três**) | **índices** em colunas de WHERE, JOIN, ORDER BY e GROUP BY (evitam *full table scan*; custam nas escritas) · **evitar '%' no início do LIKE** · **EXPLAIN** (plano de execução) · selecionar só as colunas necessárias · estatísticas atualizadas · visões materializadas · particionamento |
| c) exemplo prático | tabela grande + consulta sem índice → varredura total → lentidão para a equipe → **solução**: criar o índice |

**Frase pronta:** "A ausência de índice na coluna utilizada como filtro obriga o SGBD a percorrer todos os registros da tabela, o que, em bases volumosas, degrada o tempo de resposta e compromete o atendimento ao usuário."

### 2. Otimização de consultas: o essencial

- **Índice** (árvore B, em geral): acelera a busca e a ordenação; **pesa** em INSERT, UPDATE e DELETE e ocupa espaço.
- **Consulta "sargável":** o filtro precisa permitir o uso do índice. Impedem o índice: função sobre a coluna (`WHERE YEAR(data) = 2026`), **coringa no início** (`LIKE '%silva'`), conversão de tipo implícita.
- **EXPLAIN / EXPLAIN ANALYZE:** mostra o **plano de execução** (varredura sequencial × busca por índice, tipo de junção, custo estimado).
- **Otimizador baseado em custo:** escolhe o plano com as **estatísticas** das tabelas; estatísticas velhas geram planos ruins.
- Outras: evitar `SELECT *`; filtrar cedo; paginar resultados; **visão materializada** para relatórios pesados; **particionamento** de tabelas enormes.

## PARTE B — Temas do bloco técnico

### 3. Temas do bloco técnico (para a correção)

- **UML:** casos de uso, classes, sequência, atividades (resumo de 23/12).
- **Git e repositórios:** commit local, push remoto, branch, merge; GitLab com CI/CD.
- **JSON** (pares chave-valor, objetos `{}` e listas `[]`, sem comentários) × **XML** (tags, atributos, mais verboso).
- **Ferramentas:** **GLPI** (central de serviços e inventário de ativos), **Zabbix** (monitoramento), **DokuWiki** (wiki sem banco de dados, em arquivos de texto).
- **macOS:** Terminal com **zsh** (não o CMD); **imagem/clonagem** de sistemas padroniza estações; **BYOD** exige política e MDM.
- **ETL:** extração → transformação → carga (resumo de 22/12).

### 4. Na fonte oficial

- **PostgreSQL, "Using EXPLAIN" e "Indexes"** ([postgresql.org/docs](https://www.postgresql.org/docs/current/using-explain.html)): o plano de execução e quando o índice é usado.
- **MySQL 8.4, "Optimization"** ([dev.mysql.com](https://dev.mysql.com/doc/refman/8.4/en/optimization.html)): índices, EXPLAIN, `LIKE` com coringa inicial não usa o índice B-tree.
- **Padrão definitivo da Quadrix (CRP-SP 2025)**: no arquivo separado `padrao-de-resposta_discursiva-otimizacao-consultas.md`. Abra só **depois** de escrever.
