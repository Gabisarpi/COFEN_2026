# Flashcards — Banco de dados (22/12/2026)

Fonte para o NotebookLM · COFEN 2026 · Cargo 407 Analista de TIC · banca Quadrix.

## Como usar no NotebookLM

1. Adicione este arquivo como fonte (no mesmo notebook do áudio do dia ou num notebook só de flashcards).
2. Na lista de fontes, deixe marcada só esta. No painel **Studio**, clique no lápis/“Personalizar” de **Flashcards** e cole o prompt abaixo.
3. Gere. Para treinar no formato da prova, gere também um **Teste/Quiz** com o mesmo prompt trocando “flashcards” por “itens certo/errado”.

**Prompt:**
> Crie exatamente 13 flashcards em português do Brasil, um para cada par PERGUNTA/RESPOSTA desta fonte, mantendo o texto da resposta sem acrescentar informação. Dificuldade: difícil.

---

### Cartão 1

**PERGUNTA:** 1:N × N:N

**RESPOSTA:** 1:N: chave estrangeira no lado N. N:N: entidade associativa.

### Cartão 2

**PERGUNTA:** Entidade fraca

**RESPOSTA:** Depende da forte; chave parcial + chave da forte.

### Cartão 3

**PERGUNTA:** 1FN, 2FN, 3FN

**RESPOSTA:** Atômico; sem dependência parcial da chave; sem dependência transitiva.

### Cartão 4

**PERGUNTA:** Comandos DML

**RESPOSTA:** INSERT INTO … VALUES · UPDATE … SET … WHERE · DELETE FROM … WHERE.

### Cartão 5

**PERGUNTA:** DELETE × TRUNCATE × DROP

**RESPOSTA:** Esvazia; esvazia rápido; remove a tabela.

### Cartão 6

**PERGUNTA:** TOP × LIMIT

**RESPOSTA:** TOP: SQL Server. LIMIT: PostgreSQL e MySQL.

### Cartão 7

**PERGUNTA:** View × materializada

**RESPOSTA:** View: virtual. Materializada: guarda o resultado e precisa de refresh.

### Cartão 8

**PERGUNTA:** InnoDB × MyISAM

**RESPOSTA:** InnoDB: ACID e FK. MyISAM: nenhum dos dois.

### Cartão 9

**PERGUNTA:** Partida do Oracle

**RESPOSTA:** NOMOUNT → MOUNT (control file, banco associado) → OPEN.

### Cartão 10

**PERGUNTA:** NoSQL

**RESPOSTA:** Escala horizontal, esquema flexível, consistência eventual (não abolida).

### Cartão 11

**PERGUNTA:** Replica set × sharding

**RESPOSTA:** Cópias (disponibilidade) × pedaços (volume).

### Cartão 12

**PERGUNTA:** ETL

**RESPOSTA:** Extração (staging) → Transformação → Carga.

### Cartão 13

**PERGUNTA:** DW × data lake

**RESPOSTA:** DW: tratado, por assunto. Data lake: bruto, qualquer formato, nuvem ou local.
