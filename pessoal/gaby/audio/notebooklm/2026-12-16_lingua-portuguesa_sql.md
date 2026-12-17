# Fonte NotebookLM — 16/12/2026 — Língua Portuguesa Quadrix + P3 do dia: SQL

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~25–30 min em **2 Audio Overviews**: A, Língua Portuguesa, ~18 min; B, SQL, ~10 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `LP + SQL — 16/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Língua Portuguesa no estilo Quadrix):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: como julgar itens de compreensão (quem faz o quê, palavras que ampliam, juízo de valor), reescrita com manutenção de sentido e correção, o 'o que' que retoma a oração inteira, sujeito posposto, haver impessoal, as vírgulas obrigatórias de termo intercalado e de oração reduzida anteposta, crase facultativa e a clareza como qualidade básica do texto oficial; use frases de exemplo faladas devagar. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (SQL):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: a ordem lógica do SQL com o exemplo do relatório de fisioterapeutas (WHERE filtra linha, HAVING filtra grupo), INNER × LEFT JOIN, IS NULL, e as categorias DDL, DML e DCL. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Língua Portuguesa no estilo Quadrix

**Por que hoje importa:** LP é o maior bloco do P1 (cerca de 16 itens) e a Quadrix cobra sempre o mesmo pacote: compreensão, reescrita, sujeito, haver, vírgulas e crase. SQL aparece em quase toda prova de TI da banca.

> **Sobre a correção do simulado 1:** ela estava prevista para hoje, mas depende de você fazer o simulado. Quando fizer, me diga "salve meu simulado" e eu monto a correção no dia seguinte.

### 1. Compreensão: o que o texto diz (e o que não diz)

- O item só é **C** se o texto sustentar aquilo. Volte ao trecho e confira **quem faz o quê**.
- Desconfie de palavras que **ampliam** ("igualmente", "todos", "os mais afetados") e de **juízos de valor** que o texto não fez ("grande avanço").
- Atenção a inversões de papel: no texto 1, quem é mais vulnerável ao aliciamento são os **homens**; as mulheres sofrem restrição de circulação.

### 2. Reescrita e referência

- Reescrita só é C se mantiver **correção** e **sentido**. "Enquanto" de contraste = "ao passo que". Travessões podem substituir vírgulas numa intercalação.
- "…, **o que** …" retoma a **oração inteira** anterior, não a última palavra.
- "Desde **então**" aponta para o fato principal citado antes, não para as causas dele.
- Gerúndio de consequência ("criando") pode virar "e cria".

### 3. Sintaxe e concordância

- **Sujeito posposto:** pergunte "o quê?" ao verbo e procure **depois** dele: "começaram a chamar a atenção … **as diferenças salariais**".
- **Haver = existir** é impessoal: "houvesse diferenças", nunca "houvessem" nem "haverem".
- Troca de advérbio: "decerto" (certeza) → "possivelmente" (possibilidade) mantém a correção, mas muda o sentido.

### 4. Pontuação e crase

- **Termo explicativo intercalado** ("como, **por exemplo**, a existência"): duas vírgulas, **obrigatórias**.
- **Oração reduzida anteposta** ("Sendo assim,"): a vírgula é exigida.
- **Crase facultativa:** quando o substantivo admite artigo ou não sem erro ("exposição a/à violência").

### 5. Manual de Redação da Presidência da República

- A **qualidade básica** de todo texto oficial é a **clareza**.
- Atributos: clareza e precisão, objetividade, concisão, coesão e coerência, impessoalidade, formalidade e padronização, norma padrão.
- **Padrão ofício** = diagramação única. Na 3ª edição, ofício, aviso e memorando viraram todos "ofício".

## PARTE B — SQL

### 6. P3 do dia — SQL: WHERE, GROUP BY, HAVING, JOIN e NULL

| Ordem lógica | Faz |
|---|---|
| 1. FROM / JOIN | Junta as tabelas |
| 2. WHERE | Filtra **linhas** |
| 3. GROUP BY | Agrupa |
| 4. HAVING | Filtra **grupos** (aceita COUNT, SUM) |
| 5. SELECT | Escolhe colunas e calcula |
| 6. ORDER BY | Ordena |

- **INNER JOIN:** só o que casa nos dois lados. **LEFT JOIN:** mantém toda a tabela da esquerda, com NULL onde não casa.
- **NULL:** compare com `IS NULL` / `IS NOT NULL`, nunca `= NULL`.
- **Categorias:** DDL = CREATE, ALTER, DROP · DML = SELECT, INSERT, UPDATE, DELETE · DCL = GRANT, REVOKE.
- **Gancho:** *WHERE filtra linha; HAVING filtra grupo.*
