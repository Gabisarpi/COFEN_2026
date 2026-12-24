# Revisão — 22/12/2026 (terça) — Banco de dados: modelagem, SQL, SGBDs, NoSQL e BI

**Tags:** `esp.tic.bd`  
**PDF:** `pessoal/gaby/revisao/2026-12-22_banco-de-dados/folha-de-estudo_banco-de-dados.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_banco-de-dados.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-22_banco-de-dados.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-22_banco-de-dados_anki.tsv` (Anki/Quizlet) e `2026-12-22_banco-de-dados_notebooklm.md`  
**Caderno C/E (31 itens, 27 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-22_banco-de-dados/` · [abrir](https://claude.ai/artifact/L6TZffcZsAncCt78qLJCdZ)  
**Fonte oficial:** Documentação oficial do PostgreSQL, MySQL 8.4, Oracle, MongoDB e Microsoft Learn (T-SQL).



## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki |
| 0:15–1:00 | Ler as seções 1 a 6 |
| 1:00–2:00 | Caderno: D1 (modelagem) e D2 (SQL) |
| 2:00–2:15 | Pausa |
| 2:15–3:15 | Caderno: D3 (SGBD), D4 (NoSQL) e D5 (DW e ETL) |
| 3:15–3:45 | "Teste-se" · gabarito · erros · baixar o resultado |
| 3:45–5:00 | **Revisar** pelo filtro "Para revisar" + correção do bloco de 21/12, se ainda não fez |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 1 a 3 · núcleos D1 e D2 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "Banco de dados — 22/12", adicione a fonte `2026-12-22_banco-de-dados.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 22/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_banco-de-dados.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 22/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 22/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-22_banco-de-dados_anki.tsv` · NotebookLM: fonte `2026-12-22_banco-de-dados_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** banco de dados está no edital do 407 e a Quadrix gosta de mostrar um comando e perguntar se funciona. São **27 itens reais** de 6 provas.

## 1. Modelagem ER e normalização

- **1:N:** um profissional, várias anuidades → chave estrangeira no lado N. **N:N:** vários × vários → **entidade associativa** com as duas chaves.
- **Entidade fraca:** depende da forte; identificada por **chave parcial** + chave da forte.
- **1FN:** valores atômicos · **2FN:** 1FN + nada depende de **parte** da chave composta · **3FN:** 2FN + **sem dependência transitiva** (não chave dependendo de não chave).

## 2. SQL

| Quero | Comando |
|---|---|
| inserir | `INSERT INTO t (c1, c2) VALUES (v1, v2);` |
| alterar | `UPDATE t SET c = v WHERE …;` (não existe `MODIFY … SET`) |
| apagar linhas | `DELETE FROM t WHERE …;` (sem `*`) |
| apagar a tabela | `DROP TABLE t;` |
| renomear (PostgreSQL) | `ALTER TABLE t RENAME TO novo;` |

- `SELECT TOP 10` = SQL Server · `LIMIT 10` = PostgreSQL/MySQL · `DESCRIBE t` = MySQL.
- Dump em texto do PostgreSQL restaura com `psql`; formatos custom/diretório, com `pg_restore`.

## 3. Objetos do SGBD

- **Índice:** opcional, acelera a leitura, pesa na escrita.
- **View:** tabela **virtual** (consulta salva); não duplica dados. **Materializada:** guarda o resultado e precisa de refresh.
- **MySQL:** InnoDB = ACID + chave estrangeira; **MyISAM = nenhum dos dois**.
- **Oracle:** NOMOUNT (instância sem banco) → **MOUNT** (lê control file, banco associado, fechado) → OPEN.

## 4. NoSQL

- Escala **horizontal**, esquema flexível. **Não** serve a tudo e **não** elimina consistência (consistência eventual, teorema CAP).
- **Chave-valor** (Redis): busca pela chave. **Documentos** (MongoDB): replica set = cópias; sharding = pedaços. Muitos JOINs → relacional.

## 5. DW, data lake e ETL

- **DW:** integra várias fontes, histórico, por assunto, para análise.
- **Data lake:** dado bruto em qualquer formato; nuvem **ou** local.
- **ETL:** Extração (para a staging) → Transformação (limpa) → **Carga** (no destino).

## 6. Na fonte oficial

- **MySQL 8.4 Reference Manual**, tabela de recursos do MyISAM ([dev.mysql.com](https://dev.mysql.com/doc/refman/8.4/en/myisam-storage-engine.html)): "Transactions: No" e "Foreign key support: No".
- **Documentação do PostgreSQL** ([postgresql.org/docs](https://www.postgresql.org/docs/current/)): DELETE sem WHERE remove **todas as linhas** da tabela, que continua existindo; renomear é ALTER TABLE … RENAME TO; procedures em PL/pgSQL, PL/Python, PL/Perl.
- **Oracle Database Concepts**: estágios de partida NOMOUNT, MOUNT e OPEN.
- **Manual do MongoDB** ([mongodb.com/docs](https://www.mongodb.com/docs/manual/)): replicação por replica set e escala horizontal por sharding; esquema flexível.
- **Microsoft Learn, T-SQL:** TOP limita as linhas; sem ORDER BY, quais linhas voltam não é garantido.

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | Um N:N é representado por entidade associativa. |
| 2 | A 3FN admite dependência transitiva. |
| 3 | UPDATE é o comando para alterar linhas existentes. |
| 4 | DELETE FROM t; remove a tabela do banco. |
| 5 | A view comum armazena fisicamente os dados. |
| 6 | O MyISAM oferece transações ACID. |
| 7 | No Oracle, no estágio MOUNT a instância lê o control file. |
| 8 | O MongoDB é o mais indicado para sistemas com muitos JOINs. |
| 9 | No ETL, a transformação grava os dados no destino final. |
| 10 | Data lakes funcionam exclusivamente em nuvem. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| | | | |

## Amanhã

**23/12 (quarta):** Engenharia de software (processos, requisitos, UML, testes, SOA/REST, Git) + Raciocínio lógico.
