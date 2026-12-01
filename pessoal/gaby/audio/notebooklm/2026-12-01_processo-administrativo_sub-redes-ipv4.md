# Fonte NotebookLM — 01/12/2026 — Processo administrativo (Lei 9.784/1999) + sub-redes IPv4 e CIDR

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~25–35 min em **2 Audio Overviews**: A, Lei 9.784, ~20 min; B, sub-redes, ~10 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Lei 9.784 + sub-redes — 01/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Processo administrativo (Lei 9.784/1999)):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: finalidade da lei (direitos dos administrados e fins da Administração); os 11 princípios, motivação também no ato discricionário e formalismo moderado; direitos e deveres do administrado (advogado facultativo, dever de verdade) e legitimados (associações); delegação, avocação e o que não se delega; impedimento (objetivo, inclusive litígio) × suspeição (amizade íntima, inimizade notória) e recurso sem efeito suspensivo; forma livre salvo lei, recusa de provas protelatórias, decisão em 30 dias, prioridade a partir de 60 anos; recurso por legalidade e mérito, 10 dias, 3 instâncias, sem efeito suspensivo, não conhecimento fora do prazo; autotutela e decadência de 5 anos. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Sub-redes IPv4 e CIDR):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: como achar o número de hosts (2 elevado aos bits de host menos 2), a relação máscara × prefixo, a receita do bloco e do broadcast com um exemplo falado passo a passo, e as faixas privadas. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Processo administrativo (Lei 9.784/1999)

**Por que hoje importa:** a Lei 9.784 é a regra do dia a dia de um conselho (inscrição, multa, recurso, fiscalização), e a Quadrix cobra muito: **39 itens em 8 provas** no acervo. Para você, que vai trabalhar no Cofen, ela também é a lei que rege os processos de contratação e os pedidos que chegam à TI.

### 1. Princípios e critérios (arts. 1º e 2º)

- A lei protege **os direitos dos administrados** e o **melhor cumprimento dos fins da Administração** (as duas coisas).
- **11 princípios:** legalidade, finalidade, **motivação**, razoabilidade, proporcionalidade, moralidade, ampla defesa, contraditório, **segurança jurídica**, interesse público e eficiência.
- **Critérios que mais caem:** probidade, decoro e **boa-fé**; **formas simples e suficientes** (formalismo moderado); gratuidade em regra; impulsão de ofício.
- **Motivação** vale também para ato **discricionário**.
- Atos que exigem participação do interessado: do modo **menos oneroso para ele** (art. 39, parágrafo único).

### 2. Direitos, deveres e legitimados

| Direitos do administrado (art. 3º) | Deveres (art. 4º) |
|---|---|
| Respeito; ciência, vista e cópias | Expor os fatos **conforme a verdade** |
| **Alegações e documentos antes da decisão** | Lealdade, urbanidade e **boa-fé** |
| Advogado **facultativo** (salvo lei que obrigue) | Não agir de modo temerário; prestar informações |

- **Interessados** (art. 9º): titular do direito; terceiros afetados; **associações representativas** (direitos **coletivos**); pessoas e associações (interesses **difusos**). Capazes: maiores de **18** anos.
- **Formulários:** órgãos **devem** padronizar modelos para pretensões equivalentes. Recusar documentos **sem motivo** é vedado.

### 3. Competência, impedimento e suspeição

- Competência é **irrenunciável**; admite **delegação** e **avocação** (excepcional, temporária e justificada).
- **Não se delegam:** atos **normativos**, **decisão de recurso** e matéria **exclusiva**.

| Impedimento (art. 18) · objetivo | Suspeição (art. 20) · subjetivo |
|---|---|
| Interesse direto ou indireto | **Amizade íntima** ou **inimizade notória** |
| Atuou como perito, testemunha ou representante (ou cônjuge, companheiro, parente até 3º grau) | Também com cônjuges, companheiros, parentes até 3º grau |
| **Litiga** com o interessado ou seu cônjuge | Indeferimento: recurso **sem efeito suspensivo** |

### 4. Forma, instrução, decisão e prioridade

| Ponto | Regra |
|---|---|
| Forma dos atos | **Livre**, salvo quando a **lei** exigir |
| Prazo para praticar atos | **5 dias** (prorrogável até o dobro) |
| Provas | Podem ser recusadas (decisão fundamentada) as ilícitas, impertinentes, desnecessárias ou **protelatórias** |
| Alegações finais | **10 dias** após a instrução |
| Decidir | **30 dias** após a instrução (+30, motivadamente) |
| Prioridade | **60 anos** ou mais, pessoa com deficiência, doença grave |

### 5. Recurso, revisão e autotutela

| Ponto | Regra |
|---|---|
| Fundamento do recurso | **Legalidade e mérito** |
| Prazo para recorrer | **10 dias** |
| Reconsideração pela autoridade | **5 dias** |
| Decidir o recurso | **30 dias** |
| Instâncias | No máximo **3** |
| Efeito | Em regra **sem efeito suspensivo** |
| Fora do prazo | **Não é conhecido**; a Administração pode rever de ofício o ato ilegal |
| Autotutela | **Deve anular** o ilegal; **pode revogar** o inconveniente |
| Anular ato favorável | Decai em **5 anos**, salvo **má-fé** |
| Revisão de sanção | A qualquer tempo, com fato novo; **sem agravar** |

#### Pares que a banca troca

| A banca escreve | A lei diz |
|---|---|
| A lei protege a supremacia da Administração | Protege **os administrados** e os fins da Administração |
| Motivação dispensável no ato discricionário | **Obrigatória** também |
| Advogado obrigatório / atos só por advogado | **Facultativo** |
| Administrado pode faltar com a verdade | **Dever** de verdade |
| Avocação proibida | **Permitida** (excepcional e temporária) |
| Litigar com o interessado = suspeição | **Impedimento** |
| Recurso da suspeição suspende o processo | **Sem** efeito suspensivo |
| Forma imposta sem lei | **Só com lei** |
| Provas protelatórias devem ser aceitas | Podem ser **recusadas** |
| Decidir em 60 dias | **30** (+30) |
| Prioridade a partir de 65 anos | **60** |
| Recurso só por legalidade | **Legalidade e mérito** |
| Recurso fora do prazo é conhecido | **Não é** |
| Administração não revê ato ilegal | **Deve anular** |

#### Ganchos de memória

- **Anula o ilegal, revoga o inconveniente.**
- **Recurso: 10 dias para entrar, 5 para reconsiderar, 30 para decidir, até 3 instâncias, sem suspender.**
- **Litígio = impedimento; amizade ou inimizade = suspeição.**
- **5 anos para anular ato favorável, salvo má-fé.**

## PARTE B — Sub-redes IPv4 e CIDR

### 6. P3 do dia — sub-redes IPv4 e CIDR

| Prefixo | Máscara | Bloco | Hosts úteis |
|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

**Receita em 3 passos:**

1. **Bloco** = 256 − último octeto da máscara.
2. As sub-redes começam nos **múltiplos do bloco** (no /26: .0, .64, .128, .192).
3. **Broadcast** = início da próxima − 1; hosts = do início + 1 até o broadcast − 1.

- **Hosts** = 2^(bits de host) − 2 (rede e broadcast não vão para computador).
- **Sub-redes** ao dividir = 2^(bits emprestados) (de /24 para /26: 2 bits → 4 sub-redes).
- **Privados (RFC 1918):** 10.0.0.0/8 · 172.16.0.0/12 (172.16 a 172.31) · 192.168.0.0/16.

**Exemplo resolvido:** 10.0.5.64/27 → bloco 32 → vai de .64 a .95 → hosts .65 a .94 → broadcast .95.

**Gancho:** **.224 = /27 · .240 = /28 · .248 = /29 · .252 = /30** e **sempre −2**.
