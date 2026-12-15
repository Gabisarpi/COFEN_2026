# Flashcards — Normalização: 1FN, 2FN e 3FN (15/12/2026)

Fonte para o NotebookLM · COFEN 2026 · Cargo 407 · P3 do dia do simulado 1.

## Como usar no NotebookLM

1. Adicione este arquivo como fonte num notebook (pode ser o de flashcards).
2. Deixe marcada só esta fonte. Em **Studio → Flashcards → Personalizar**, cole o prompt abaixo.

**Prompt:**
> Crie exatamente 8 flashcards em português do Brasil, um para cada par PERGUNTA/RESPOSTA desta fonte, mantendo o texto da resposta sem acrescentar informação. Dificuldade: difícil.

---

### Cartão 1

**PERGUNTA:** Objetivo da normalização

**RESPOSTA:** Reduzir redundância e anomalias de inserção, atualização e exclusão.

### Cartão 2

**PERGUNTA:** 1FN (primeira forma normal)

**RESPOSTA:** Atributos atômicos: sem grupos repetidos nem atributos multivalorados.

### Cartão 3

**PERGUNTA:** 2FN (segunda forma normal)

**RESPOSTA:** Está na 1FN e nenhum atributo não chave depende de PARTE da chave composta (sem dependência parcial).

### Cartão 4

**PERGUNTA:** 3FN (terceira forma normal)

**RESPOSTA:** Está na 2FN e nenhum atributo não chave depende de outro atributo não chave (sem dependência transitiva).

### Cartão 5

**PERGUNTA:** Dependência parcial

**RESPOSTA:** Atributo depende de só uma parte da chave primária composta; viola a 2FN.

### Cartão 6

**PERGUNTA:** Dependência transitiva

**RESPOSTA:** A → B → C, em que C depende de A por meio de B (não chave); viola a 3FN.

### Cartão 7

**PERGUNTA:** Tabela com chave simples e na 1FN já está na 2FN?

**RESPOSTA:** Sim: só há dependência parcial quando a chave é composta.

### Cartão 8

**PERGUNTA:** Gancho das formas normais

**RESPOSTA:** A chave, a chave inteira e nada além da chave.
