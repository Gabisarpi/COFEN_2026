# Fonte NotebookLM — 21/12/2026 — Discursiva real (CRQ-RS 2026: backup e recovery) + bloco técnico em modo prova

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~20 min em **1 ou 2 Audio Overviews**: ouça a parte A **antes** de escrever). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Discursiva backup + modo prova — 21/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Como responder a discursiva de backup):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: o que a Quadrix espera num estudo de caso, os três aspectos do enunciado do CRQ-RS e o que não pode faltar em cada um, e as recomendações do CERT.br sobre backup. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Frases prontas, modo prova e fontes):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: frases prontas para o texto, por que redundância não é backup, como encarar o bloco em modo prova com erro anulando acerto, e o NIST SP 800-34. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Como responder a discursiva de backup

**Por que hoje importa:** a discursiva vale muito na sua nota, e esta é uma **prova real** da Quadrix de 2026 para cargo de informática de conselho, com padrão de resposta oficial. O bloco técnico treina o ritmo de prova.

### 1. Como responder a discursiva de hoje (CRQ-RS 2026)

É **estudo de caso**: o texto tem de falar do **CRQ-V** e do **incidente** (atualização que corrompeu registros de fiscalização + falha física do equipamento de armazenamento + dúvidas sobre periodicidade, validação e recuperação). Três aspectos, um parágrafo cada, 20 a 30 linhas:

| Aspecto | O que não pode faltar |
|---|---|
| a) importância + **pelo menos 3 práticas** | disponibilidade, integridade e recuperação dos dados do conselho; **nomear 3 ou mais** práticas (periodicidade pelo RPO, 3-2-1, cópia offline/imutável, retenção e versões, teste de restauração, criptografia) |
| b) recovery com integridade | etapas **em ordem**: conter → avaliar extensão → escolher ponto íntegro → restaurar em ambiente controlado → aplicar incrementais/logs → verificar integridade e consistência → testar → voltar à produção monitorando |
| c) medidas técnicas e administrativas | política formal com RPO/RTO e responsáveis; monitoramento e alertas; credenciais segregadas e MFA; redundância (**sem** substituir backup); testes e exercícios; gestão de mudanças; capacitação |

### 2. Leitura dirigida: CERT.br, fascículo Backup

Leia o fascículo ([cartilha.cert.br/fasciculos](https://cartilha.cert.br/fasciculos/)) **antes** de escrever, com estas perguntas:

1. Quantas cópias a cartilha recomenda e onde guardá-las?
2. Por que não deixar a mídia conectada o tempo todo?
3. Como saber se o backup funciona?

**Termos-âncora para usar no texto:** cópias em locais diferentes · mídia desconectada · teste periódico de restauração · criptografia · periodicidade conforme a necessidade.

Trechos literais curtos: "Não deixe as mídias conectadas o tempo todo"; "de tempos em tempos, acessar seus backups evita surpresas"; "Habilite criptografia sempre que possível".

## PARTE B — Frases prontas, modo prova e fontes

### 3. Frases prontas

- "A periodicidade das cópias deve decorrer do limite aceitável de perda de dados (RPO) dos sistemas do CRQ-V."
- "A redundância de equipamentos melhora a disponibilidade, mas não substitui o backup, pois replica também dados corrompidos."
- "Antes do retorno à produção, devem ser verificadas a integridade e a consistência referencial dos registros restaurados."

### 4. Bloco técnico em modo prova

39 itens reais **ainda não vistos** (redes, Linux, nuvem, virtualização, VDI, manutenção e monitoramento), em blocos inteiros da prova original, 1h15, sem consulta. Gabarito e resolução só depois de **Entregar prova**. Cada erro anula um acerto: na dúvida real, deixe em branco.

### 5. Na fonte oficial

- **CERT.br**, fascículo Backup (seção 2).
- **NIST SP 800-34 Rev. 1**: plano de contingência com BIA, estratégias de recuperação e **testes, treinamento e exercícios**.
- **Padrão definitivo de resposta da Quadrix (CRQ-RS 2026)**: está no arquivo separado `padrao-de-resposta_discursiva-backup.md`. Abra só **depois** de escrever.
