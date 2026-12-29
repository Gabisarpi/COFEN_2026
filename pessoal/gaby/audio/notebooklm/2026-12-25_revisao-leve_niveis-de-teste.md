# Fonte NotebookLM — 25/12/2026 (sexta, Natal) — Revisão leve (LGPD e Lei 9.784) + P3: níveis de teste

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~20 min em **2 Audio Overviews** curtos). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Revisão + testes — 25/12` e faça upload **deste arquivo** (e, se quiser, do PDF do resumo aprofundado do dia em `pessoal/gaby/revisao/2026-12-25_revisao-leve_niveis-de-teste/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (LGPD e Lei 9.784):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: o alcance da LGPD, finalidade × adequação × necessidade, quando os dados podem ser conservados (art. 16), transferência internacional, forma dos atos na Lei 9.784, intimação por publicação oficial e impedimento × suspeição. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Níveis de teste):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: os quatro níveis de teste do ISTQB, o que cada um verifica e quem faz, aceitação alfa e beta, e confirmação × regressão. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — LGPD e Lei 9.784

**Por que hoje importa:** é Natal: o dia é leve, mas revisa as duas matérias em que você teve mais dúvida (Lei 9.784 e LGPD) com **13 questões reais que você ainda não viu**.

### 2. LGPD: os pontos novos de hoje

- **Alcance (art. 3º):** tratamento por pessoa **natural ou jurídica**, de direito **público ou privado**.
- **Finalidade** (propósitos legítimos, específicos, explícitos e informados) · **adequação** (compatível com a finalidade) · **necessidade** (o mínimo).
- **Conservação (art. 16):** mesmo após o fim do tratamento ou pedido de eliminação, os dados podem ser **conservados** para **obrigação legal ou regulatória**, pesquisa, transferência autorizada ou uso exclusivo do controlador **anonimizados**.
- **Transferência internacional (art. 33, I):** permitida para países ou organismos com **grau de proteção adequado**.
- **ANPD** fiscaliza agentes **públicos e privados**.

### 3. Lei 9.784: os pontos novos de hoje

- **Forma (art. 22):** atos **não dependem de forma determinada**, salvo quando a **lei** exigir. A Administração **não** pode inventar forma sem lei.
- **Intimação (art. 26, § 4º):** interessados **indeterminados, desconhecidos ou com domicílio indefinido** → **publicação oficial**.
- **Alegações finais (art. 44):** até **10 dias** depois da instrução.
- **Impedimento (art. 18, II):** servidor, **cônjuge**, companheiro ou parente até o 3º grau que atuou como **perito, testemunha ou representante**. Não é suspeição.
- **Indelegáveis (art. 13):** **normativo, recurso, exclusivo**.

## PARTE B — Níveis de teste

### 4. P3 do dia: níveis e tipos de teste (ISTQB)

| Nível | Testa | Quem |
|---|---|---|
| **Componente** (unitário) | unidade isolada, com dublês | desenvolvedores |
| **Integração** | **interfaces** entre componentes ou sistemas | devs e testadores |
| **Sistema** | o sistema inteiro contra os **requisitos** (funcionais e não funcionais) | equipe de teste |
| **Aceitação** | se atende ao **negócio e ao usuário**; **alfa** (no fornecedor) e **beta** (no usuário) | usuários, clientes |

- **Confirmação** (reteste do defeito corrigido) × **regressão** (a mudança quebrou outra coisa?).
- Testes unitários são os **mais automatizados** e rodam a **cada alteração**.

### 5. Na fonte oficial

- **Lei 13.709/2018** ([Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)), arts. 3º, 6º, 16 e 33.
- **Lei 9.784/1999** ([Planalto](https://www.planalto.gov.br/ccivil_03/leis/l9784.htm)), arts. 13, 18, 22, 26 e 44.
- **ISTQB, programa CTFL 4.0** ([istqb.org](https://www.istqb.org)): níveis de teste, testes de confirmação e de regressão.
