# Fonte NotebookLM — 22/12/2026 — Banco de dados: modelagem, SQL, SGBDs, NoSQL e BI

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~30 min em **2 Audio Overviews**: A, modelagem e SQL, ~15 min; B, SGBDs e BI, ~15 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Banco de dados — 22/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Modelagem, normalização e SQL):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: cardinalidades e entidade associativa, entidade fraca, 1FN a 3FN com o exemplo da cidade do profissional, a forma certa de INSERT, UPDATE e DELETE, DELETE × DROP, TOP × LIMIT, DESCRIBE e o rename do PostgreSQL. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (SGBDs, NoSQL, DW e ETL):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: índice, view e view materializada, InnoDB × MyISAM, os estágios de partida do Oracle, NoSQL e consistência, Redis e MongoDB, DW, data lake e as fases do ETL. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Modelagem, normalização e SQL

**Por que hoje importa:** banco de dados está no edital do 407 e a Quadrix gosta de mostrar um comando e perguntar se funciona. São **27 itens reais** de 6 provas.

### 1. Modelagem ER e normalização

- **1:N:** um profissional, várias anuidades → chave estrangeira no lado N. **N:N:** vários × vários → **entidade associativa** com as duas chaves.
- **Entidade fraca:** depende da forte; identificada por **chave parcial** + chave da forte.
- **1FN:** valores atômicos · **2FN:** 1FN + nada depende de **parte** da chave composta · **3FN:** 2FN + **sem dependência transitiva** (não chave dependendo de não chave).

### 2. SQL

| Quero | Comando |
|---|---|
| inserir | `INSERT INTO t (c1, c2) VALUES (v1, v2);` |
| alterar | `UPDATE t SET c = v WHERE …;` (não existe `MODIFY … SET`) |
| apagar linhas | `DELETE FROM t WHERE …;` (sem `*`) |
| apagar a tabela | `DROP TABLE t;` |
| renomear (PostgreSQL) | `ALTER TABLE t RENAME TO novo;` |

- `SELECT TOP 10` = SQL Server · `LIMIT 10` = PostgreSQL/MySQL · `DESCRIBE t` = MySQL.
- Dump em texto do PostgreSQL restaura com `psql`; formatos custom/diretório, com `pg_restore`.

## PARTE B — SGBDs, NoSQL, DW e ETL

### 3. Objetos do SGBD

- **Índice:** opcional, acelera a leitura, pesa na escrita.
- **View:** tabela **virtual** (consulta salva); não duplica dados. **Materializada:** guarda o resultado e precisa de refresh.
- **MySQL:** InnoDB = ACID + chave estrangeira; **MyISAM = nenhum dos dois**.
- **Oracle:** NOMOUNT (instância sem banco) → **MOUNT** (lê control file, banco associado, fechado) → OPEN.

### 4. NoSQL

- Escala **horizontal**, esquema flexível. **Não** serve a tudo e **não** elimina consistência (consistência eventual, teorema CAP).
- **Chave-valor** (Redis): busca pela chave. **Documentos** (MongoDB): replica set = cópias; sharding = pedaços. Muitos JOINs → relacional.

### 5. DW, data lake e ETL

- **DW:** integra várias fontes, histórico, por assunto, para análise.
- **Data lake:** dado bruto em qualquer formato; nuvem **ou** local.
- **ETL:** Extração (para a staging) → Transformação (limpa) → **Carga** (no destino).

### 6. Na fonte oficial

- **MySQL 8.4 Reference Manual**, tabela de recursos do MyISAM ([dev.mysql.com](https://dev.mysql.com/doc/refman/8.4/en/myisam-storage-engine.html)): "Transactions: No" e "Foreign key support: No".
- **Documentação do PostgreSQL** ([postgresql.org/docs](https://www.postgresql.org/docs/current/)): DELETE sem WHERE remove **todas as linhas** da tabela, que continua existindo; renomear é ALTER TABLE … RENAME TO; procedures em PL/pgSQL, PL/Python, PL/Perl.
- **Oracle Database Concepts**: estágios de partida NOMOUNT, MOUNT e OPEN.
- **Manual do MongoDB** ([mongodb.com/docs](https://www.mongodb.com/docs/manual/)): replicação por replica set e escala horizontal por sharding; esquema flexível.
- **Microsoft Learn, T-SQL:** TOP limita as linhas; sem ORDER BY, quais linhas voltam não é garantido.
