# Resumo aprofundado — 22/12 · Banco de dados: modelagem e normalização, SQL, transações, objetos do SGBD, NoSQL e BI

> **Prova:** P3 (banco de dados, bloco comum aos cargos de TI).
> **Fontes oficiais usadas:** documentação oficial do PostgreSQL ([postgresql.org/docs](https://www.postgresql.org/docs/current/)); *MySQL 8.4 Reference Manual* ([dev.mysql.com](https://dev.mysql.com/doc/refman/8.4/en/)); *Oracle Database Concepts*; Microsoft Learn (Transact-SQL); manual do MongoDB e documentação do Redis; padrão ISO/IEC 9075 (SQL). Modelagem e normalização segundo Elmasri e Navathe e Codd; DW segundo Inmon e Kimball.

## 1. Modelo relacional e chaves

- **Relação** = tabela; **tupla** = linha; **atributo** = coluna; **domínio** = conjunto de valores válidos.
- **Superchave:** identifica a linha. **Chave candidata:** superchave **mínima**. **Chave primária:** a candidata escolhida (única e **não nula**). **Chave alternativa:** candidata não escolhida. **Chave estrangeira:** referencia a primária de outra tabela (**integridade referencial**).
- **Integridade de entidade:** a chave primária não pode ser nula. **Integridade referencial:** a estrangeira aponta para algo que existe (ou é nula, se permitido). Ações: `ON DELETE CASCADE`, `SET NULL`, `RESTRICT`.

## 2. Modelagem entidade-relacionamento

| Cardinalidade | Exemplo | Como vira tabela |
|---|---|---|
| **1:1** | profissional × carteira | chave estrangeira em um dos lados |
| **1:N** | um profissional, várias anuidades | chave estrangeira no lado **N** |
| **N:N** | profissionais × cursos | **entidade associativa** com as duas chaves (e atributos próprios) |

- **Entidade fraca:** depende da forte para existir; é identificada por **chave parcial + chave da forte** (dependente de um servidor).
- **Atributos:** simples × composto, monovalorado × **multivalorado** (vira tabela própria), **derivado** (calculado, como idade).
- **Generalização/especialização:** superclasse e subclasses (pessoa → profissional, empregado).

## 3. Normalização

| Forma | Regra |
|---|---|
| **1FN** | valores **atômicos**; sem grupos repetidos nem atributos multivalorados |
| **2FN** | 1FN + todo atributo não chave depende da chave **inteira** (sem dependência **parcial** de chave composta) |
| **3FN** | 2FN + **sem dependência transitiva** (atributo não chave dependendo de outro não chave) |
| **FNBC** (Boyce-Codd) | todo **determinante** é chave candidata (mais rígida que a 3FN) |

**Exemplo de 3FN:** PROFISSIONAL(inscrição, nome, cod_cidade, nome_cidade): nome_cidade depende de cod_cidade, que não é chave → separar a tabela CIDADE.

**Desnormalização** proposital é comum em **data warehouse** e relatórios, para ganhar desempenho de leitura.

## 4. SQL

| Categoria | Comandos |
|---|---|
| **DDL** (definição) | CREATE, ALTER, DROP, TRUNCATE |
| **DML** (manipulação) | SELECT, INSERT, UPDATE, DELETE |
| **DCL** (controle) | GRANT, REVOKE |
| **TCL** (transação) | COMMIT, ROLLBACK, SAVEPOINT |

```sql
INSERT INTO enfermeiro (id, nome, idade) VALUES (1101, 'João da Silva', 32);
UPDATE enfermeiro SET idade = 33 WHERE id = 1101;   -- não existe MODIFY ... SET
DELETE FROM enfermeiro WHERE id = 1101;             -- sem asterisco
ALTER TABLE enfermeiro RENAME TO profissional;      -- PostgreSQL
```

- **DELETE** sem WHERE apaga **todas as linhas** e a tabela **continua existindo**; **TRUNCATE** esvazia mais rápido; **DROP TABLE** remove a tabela.
- **Dialetos:** `SELECT TOP 10` (SQL Server) × `LIMIT 10` (PostgreSQL e MySQL) × `FETCH FIRST 10 ROWS ONLY` (padrão e Oracle). `DESCRIBE tabela` mostra a estrutura no MySQL.
- **Agrupamento, junções e NULL:** resumo de **16/12** (WHERE filtra linha, HAVING filtra grupo; IS NULL).

## 5. Transações e ACID

| Propriedade | Garante |
|---|---|
| **Atomicidade** | tudo ou nada |
| **Consistência** | a transação leva o banco de um estado válido a outro |
| **Isolamento** | transações concorrentes não se atrapalham |
| **Durabilidade** | o que foi confirmado (COMMIT) sobrevive a falhas, graças ao **log de transações** |

- **Níveis de isolamento** (do menos ao mais rígido): *read uncommitted* · *read committed* · *repeatable read* · *serializable*. Problemas evitados: leitura suja, leitura não repetível, leitura fantasma.
- **Bloqueios** (*locks*) e **deadlock** (dois esperando um pelo outro; o SGBD aborta um).

## 6. Objetos e recursos do SGBD

- **Índice:** estrutura **opcional** (em geral árvore B) que **acelera consultas**; ocupa espaço e deixa a escrita mais lenta.
- **View:** consulta com nome, **tabela virtual**; não guarda dados. **View materializada:** guarda o resultado e precisa de **refresh**.
- **Stored procedure, função e trigger:** código no banco; o **trigger** dispara automaticamente em INSERT, UPDATE ou DELETE. O PostgreSQL aceita **PL/pgSQL, PL/Python, PL/Perl** e outras linguagens.
- **MySQL:** **InnoDB** (padrão) tem **transações ACID e chave estrangeira**; **MyISAM** não tem nenhum dos dois (o manual do MySQL lista "Transactions: No" e "Foreign key support: No").
- **Oracle, partida da instância:** **NOMOUNT** (instância sem banco) → **MOUNT** (lê o **control file**; banco associado, fechado) → **OPEN**.
- **Backup de banco:** **lógico** (pg_dump, mysqldump; gera comandos SQL) × **físico** (cópia dos arquivos + logs, permite *point-in-time recovery*). Dump em texto do PostgreSQL restaura com **psql**; formatos custom/diretório, com **pg_restore**.
- **Acesso por aplicações:** **ODBC** (API genérica, várias linguagens) e **JDBC** (Java, driver específico por banco).

## 7. NoSQL

| Tipo | Exemplo | Uso |
|---|---|---|
| **Chave-valor** | Redis | cache, sessão; busca **pela chave** |
| **Documentos** | MongoDB | registros JSON de estrutura variável (**esquema flexível**) |
| **Colunar** (família de colunas) | Cassandra | muita escrita distribuída |
| **Grafo** | Neo4j | relacionamentos complexos |

- NoSQL **escala na horizontal**. No MongoDB, **replica set** = cópias (disponibilidade) e **sharding** = dados divididos entre servidores (volume).
- **Teorema CAP:** com partição de rede, escolhe-se entre **consistência** e **disponibilidade**. Muitos NoSQL usam **consistência eventual** (modelo **BASE**), mas **não eliminam** a consistência.
- Muitos relacionamentos e JOINs → **relacional**.

## 8. Data warehouse, data lake e ETL

- **DW** (Inmon): **orientado a assunto, integrado, não volátil e variante no tempo**; junta dados de várias fontes para **análise**.
- **Modelagem dimensional** (Kimball): **tabela fato** (medidas: valor pago, quantidade) + **tabelas dimensão** (quem, quando, onde). **Esquema estrela** (dimensões desnormalizadas) × **floco de neve** (dimensões normalizadas).
- **OLTP** (transacional, dia a dia) × **OLAP** (analítico; operações **drill-down**, **roll-up**, **slice**, **dice**, **pivot**).
- **Data mart:** subconjunto do DW para uma área.
- **Data lake:** dado **bruto** em qualquer formato (estruturado, semiestruturado, não estruturado); esquema aplicado **na leitura**; pode estar na **nuvem ou local**.
- **ETL:** **Extração** (copia para a área de preparação) → **Transformação** (limpa, padroniza) → **Carga** (no DW). No **ELT**, carrega bruto e transforma no destino.

## 9. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| "vários × vários" descreve um 1:N | é **N:N** |
| a 2FN exige dependências transitivas | a **3FN elimina** dependências transitivas |
| MODIFY … SET atualiza registros | **UPDATE … SET** |
| DELETE * FROM tabela | **DELETE FROM** (sem asterisco) |
| DELETE remove a tabela | esvazia; **DROP** remove |
| a view duplica os dados em disco | é **virtual** (a materializada é que guarda) |
| InnoDB e MyISAM têm ACID | só o **InnoDB** |
| no MOUNT não há banco associado | isso é o **NOMOUNT** |
| NoSQL serve a todas as aplicações e elimina a consistência | **não** e **não** |
| sharding mantém cópias idênticas | isso é o **replica set** |
| a transformação grava no DW | isso é a **carga** |
| data lake é exclusivamente em nuvem | **nuvem ou local** |

## 10. Quadro de memorização

- **1FN atômico · 2FN chave inteira · 3FN nada além da chave · FNBC todo determinante é chave.**
- **DDL define · DML manipula · DCL controla · TCL confirma.**
- **ACID** com log de transações.
- **InnoDB ACID + FK · MyISAM nada.** **NOMOUNT → MOUNT (control file) → OPEN.**
- **Replica = cópia · shard = pedaço · CAP.**
- **E-T-L; fato + dimensão; estrela × floco de neve; OLTP × OLAP.**

## Fontes

- PostgreSQL, documentação oficial: <https://www.postgresql.org/docs/current/>
- MySQL 8.4 Reference Manual (InnoDB e MyISAM): <https://dev.mysql.com/doc/refman/8.4/en/>
- Oracle, *Database Concepts* (Oracle Instance Startup): <https://docs.oracle.com/en/database/>
- Microsoft Learn, Transact-SQL: <https://learn.microsoft.com/sql/t-sql/>
- MongoDB Manual (Replication e Sharding): <https://www.mongodb.com/docs/manual/>; Redis: <https://redis.io/docs/>
- Inmon, *Building the Data Warehouse*; Kimball, *The Data Warehouse Toolkit*.
