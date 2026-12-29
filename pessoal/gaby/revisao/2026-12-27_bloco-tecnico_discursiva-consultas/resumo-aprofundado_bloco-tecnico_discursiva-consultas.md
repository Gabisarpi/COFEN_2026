# Resumo aprofundado — 27/12 · Otimização de consultas em bancos relacionais (discursiva do CRP-SP 2025) + temas do bloco técnico

> **Prova:** discursiva e P3 (banco de dados, engenharia de software, fundamentos).
> **Fontes oficiais usadas:** PostgreSQL, *Using EXPLAIN*, *Indexes* e *Planner Statistics* ([postgresql.org/docs](https://www.postgresql.org/docs/current/using-explain.html)); MySQL 8.4 Reference Manual, *Optimization* e *How MySQL Uses Indexes* ([dev.mysql.com](https://dev.mysql.com/doc/refman/8.4/en/mysql-indexes.html)); Microsoft Learn, *Query processing architecture guide* (SQL Server); Elmasri e Navathe, *Sistemas de Banco de Dados*; RFC 8259 (JSON); W3C XML 1.0; padrão definitivo de resposta da Quadrix, discursiva do CRP-SP 2025.

## 1. Por que otimizar consultas

- Com **grande volume de dados**, uma consulta mal escrita lê muito mais do que precisa: consome **CPU, memória e E/S de disco**, segura **bloqueios** (*locks*) por mais tempo e pode deixar o sistema **lento ou indisponível**.
- O impacto é de **negócio**: atendimento lento, relatórios que não fecham, decisões atrasadas. No Cofen, pense na consulta de inscrição ou na emissão de certidões em dia de pico.
- Otimizar é mais barato que comprar hardware: um índice certo pode transformar segundos em milissegundos.

## 2. Como o SGBD executa uma consulta

1. **Análise** (*parser*): verifica a sintaxe e os objetos.
2. **Otimização:** o **otimizador baseado em custo** gera planos possíveis e escolhe o de **menor custo estimado**, usando **estatísticas** (número de linhas, distribuição dos valores).
3. **Execução** do plano escolhido.

- **EXPLAIN** mostra o plano **estimado**; **EXPLAIN ANALYZE** (PostgreSQL) executa e mostra o **real** (tempo, linhas). No Oracle, **EXPLAIN PLAN**; no SQL Server, o **plano de execução** gráfico.
- **Estatísticas desatualizadas** levam a planos ruins: atualize (`ANALYZE` no PostgreSQL; `ANALYZE TABLE` no MySQL; `UPDATE STATISTICS` no SQL Server).

**Operações que aparecem no plano:**

| Operação | O que significa |
|---|---|
| **Seq Scan / Full Table Scan** | lê a tabela inteira (ruim em tabela grande com filtro seletivo) |
| **Index Scan / Index Seek** | usa o índice para achar as linhas |
| **Index Only Scan** (índice de cobertura) | responde só com o índice, sem ir à tabela |
| **Nested Loop** | para cada linha de um lado, procura no outro (bom com poucas linhas e índice) |
| **Hash Join** | monta uma tabela hash de um lado (bom para grandes volumes sem ordem) |
| **Merge Join** | junta dois conjuntos já ordenados |

## 3. Índices

- **O que são:** estruturas auxiliares (em geral **árvore B**) que permitem achar linhas sem ler a tabela toda. **Hash** só serve para igualdade.
- **Onde criar:** colunas usadas em **WHERE**, **JOIN**, **ORDER BY** e **GROUP BY**, de **alta seletividade** (muitos valores diferentes).
- **Índice composto** (várias colunas): vale a **ordem**; um índice (uf, cidade) ajuda filtros por uf ou por uf + cidade, não só por cidade (regra do **prefixo mais à esquerda**).
- **Índice clusterizado** (SQL Server, InnoDB pela chave primária): define a ordem física; só um por tabela.
- **Custo:** cada índice ocupa espaço e precisa ser atualizado em **INSERT, UPDATE e DELETE**. Excesso de índices piora a escrita.

### Consultas "sargáveis" (que conseguem usar o índice)

| Impede o índice | Alternativa |
|---|---|
| `WHERE nome LIKE '%silva'` (coringa **no início**) | `LIKE 'silva%'`, ou busca textual (*full-text*) |
| `WHERE YEAR(data_pedido) = 2026` (função na coluna) | `WHERE data_pedido >= '2026-01-01' AND data_pedido < '2027-01-01'` |
| `WHERE cpf = 12345678900` com coluna texto (conversão implícita) | comparar com o mesmo tipo: `'12345678900'` |
| `WHERE salario * 1.1 > 5000` | `WHERE salario > 5000 / 1.1` |
| `OR` entre colunas diferentes (às vezes) | `UNION` de duas consultas indexadas |

## 4. Outras técnicas

- **Selecionar só as colunas necessárias** (evitar `SELECT *`): menos E/S e permite índice de cobertura.
- **Filtrar cedo** e **limitar** o resultado (`LIMIT`/`TOP`); **paginação por chave** (*keyset*: `WHERE id > :ultimo`) em vez de `OFFSET` grande.
- **EXISTS** em vez de `IN` com subconsulta grande (conforme o SGBD); `NOT EXISTS` em vez de `NOT IN` quando há NULL.
- **Evitar o problema N+1** na aplicação (uma consulta por item num laço): trazer tudo com um JOIN.
- **Visões materializadas** para relatórios pesados, atualizadas periodicamente.
- **Particionamento** de tabelas enormes (por data, por exemplo): a consulta lê só a partição necessária (*partition pruning*).
- **Desnormalização controlada** em relatórios e DW; **cache** na aplicação; **pool de conexões**.
- **Manutenção:** atualizar estatísticas, reconstruir índices fragmentados, `VACUUM` no PostgreSQL.
- **Transações curtas** reduzem bloqueios.

## 5. A discursiva do CRP-SP 2025, aspecto por aspecto

| Aspecto | O padrão da Quadrix pedia |
|---|---|
| **a) importância** | desempenho e experiência do usuário; consumo de CPU, memória e E/S; lentidão, bloqueios, indisponibilidade; sistemas críticos (banco, comércio eletrônico, saúde) e decisões em tempo real |
| **b) técnicas** | **índices** (WHERE, JOIN, ORDER BY, GROUP BY; evitam *full table scan*; custo na escrita) · **evitar coringa no início do LIKE** · **EXPLAIN / EXPLAIN PLAN** para analisar o plano e reescrever, criar índices ou visões materializadas |
| **c) exemplo** | comércio eletrônico com milhões de pedidos; consulta dos últimos 3 dias (`WHERE data_pedido >= CURRENT_DATE - 3`) **sem índice** em data_pedido → varredura total → lentidão na logística → **solução**: índice em data_pedido |

**Modelo de texto (adapte ao seu estilo):**

> Em ambientes com grande volume de dados, a otimização de consultas é fundamental, pois instruções mal formuladas consomem processamento, memória e operações de disco em excesso, provocando lentidão, bloqueios e até indisponibilidade de sistemas críticos.
>
> Entre as técnicas disponíveis, destaca-se a criação de índices nas colunas utilizadas em cláusulas WHERE, JOIN, ORDER BY e GROUP BY, o que evita a varredura completa da tabela, embora exija avaliar o impacto sobre as operações de escrita. Além disso, convém evitar o caractere curinga no início de expressões LIKE, que impede o uso do índice, e recorrer ao comando EXPLAIN para analisar o plano de execução e, a partir dele, reescrever a consulta ou criar visões materializadas.
>
> Como exemplo, um conselho profissional com milhões de registros de anuidades que consulte os pagamentos do último mês sem índice na coluna de data obrigará o banco a percorrer toda a tabela, atrasando o atendimento. A criação de um índice nessa coluna resolveria o problema.

## 6. Temas do bloco técnico

- **UML:** diagramas estruturais (classes, componentes, implantação) e comportamentais (casos de uso, atividades, estados, sequência). Associação, agregação (parte existe sozinha) e composição (parte morre com o todo).
- **Repositórios de código e Git:** controle de versão distribuído; `commit` local, `push` remoto, `branch` e `merge`; *pull/merge request* para revisão; GitLab e GitHub com CI/CD.
- **JSON** (RFC 8259): objetos `{"chave": valor}`, listas `[ ]`, tipos string, número, booleano, null; **não** admite comentários; chaves entre **aspas duplas**. **XML** (W3C): marcação com tags, atributos, namespaces; validação por **XSD** ou DTD; mais verboso.
- **Entity Framework** (.NET): **ORM** que mapeia classes para tabelas; consultas com LINQ; *migrations* versionam o esquema.
- **GLPI:** central de serviços (chamados) e **inventário de ativos**, com base de conhecimento. **Zabbix:** monitoramento com agentes, SNMP e *triggers*. **DokuWiki:** wiki que guarda as páginas em **arquivos de texto**, sem banco de dados.
- **macOS:** Terminal com **zsh** por padrão (Unix); **imagem de sistema** e **clonagem** padronizam estações e aceleram a implantação; **BYOD** (dispositivo pessoal no trabalho) exige política, **MDM** e separação de dados corporativos.
- **AWS:** **EC2** oferece instâncias **Linux e Windows** (e outros), não só Linux; **S3** é armazenamento de objetos.
- **Manutenção preventiva** de datacenter: limpeza, verificação de **nobreaks**, climatização, atualização de firmware, testes de redundância.
- **ETL e pré-processamento de dados:** limpeza (valores ausentes, duplicados), padronização, normalização, transformação de formatos (JSON ↔ XML ↔ tabelas).

## 7. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| índices não afetam as escritas | **afetam** (INSERT, UPDATE, DELETE) |
| `LIKE '%texto'` usa o índice normalmente | o coringa **inicial** impede o índice B-tree |
| EXPLAIN executa e altera a consulta | **mostra o plano**; quem muda a consulta é você |
| o otimizador ignora estatísticas | o otimizador baseado em custo **depende** delas |
| quanto mais índices, melhor | o excesso **piora** a escrita e ocupa espaço |
| JSON aceita comentários | **não** |
| o EC2 oferece apenas Linux | Linux, **Windows** e outros |
| o terminal do macOS usa o CMD do Windows | usa o **zsh** (Unix) |

## 8. Quadro de memorização

- **Por quê:** CPU, memória, E/S, bloqueios, indisponibilidade.
- **Como:** **índice** certo · **sem coringa inicial** · **sem função na coluna** · **EXPLAIN** · só as colunas necessárias · estatísticas em dia · materializar · particionar.
- **Plano:** Seq Scan (tudo) × Index Scan (índice) · Nested Loop · Hash Join · Merge Join.
- **Discursiva: problema + técnica + exemplo com solução.**
- **JSON sem comentários · GLPI chamados e ativos · Zabbix monitora · DokuWiki em arquivos.**

## Fontes

- PostgreSQL, *Using EXPLAIN*: <https://www.postgresql.org/docs/current/using-explain.html>; *Indexes*: <https://www.postgresql.org/docs/current/indexes.html>
- MySQL 8.4, *How MySQL Uses Indexes*: <https://dev.mysql.com/doc/refman/8.4/en/mysql-indexes.html>
- Microsoft Learn, *Query processing architecture guide*: <https://learn.microsoft.com/sql/relational-databases/query-processing-architecture-guide>
- Elmasri, R.; Navathe, S. *Sistemas de Banco de Dados*.
- RFC 8259 (JSON): <https://www.rfc-editor.org/rfc/rfc8259>; W3C, *Extensible Markup Language (XML) 1.0*: <https://www.w3.org/TR/xml/>
- Instituto Quadrix, padrão definitivo de resposta, discursiva do CRP-SP 2025 (acervo do repositório).
