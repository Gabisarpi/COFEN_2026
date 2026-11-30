# Fonte NotebookLM — 30/11/2026 — Improbidade administrativa (Lei 8.429/1992 com a Lei 14.230/2021) + portas e protocolos

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~25–35 min em **2 Audio Overviews**: A, improbidade, ~20 min; B, portas, ~10 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Improbidade + portas — 30/11/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Improbidade administrativa):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: a exigência de dolo depois da Lei 14.230/2021 e o que não é improbidade (mero exercício da função, divergência interpretativa); os três tipos e como distinguir (agente ganha, cofre perde, princípio ferido sem dano), com os exemplos de despesa não autorizada (art. 10) e omissão de contas para ocultar irregularidade (art. 11); quem responde (particular com dolo, sócios só com participação e benefício direto, herdeiro até o limite da herança); sanções 14-12-4 e multa de 24 vezes só no art. 11; prescrição de 8 anos do fato e ressarcimento imprescritível por ato doloso; regras do processo (qualquer pessoa representa, indisponibilidade antecedente ou incidente, bem de família protegido, revelia sem presunção). Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Portas e protocolos):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: as portas mais cobradas e o transporte de cada serviço; DNS em UDP e TCP; DHCP 67 e 68; SMTP envia e POP3/IMAP recebem; cabeçalho UDP de 8 bytes; FIN × RST no TCP. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Improbidade administrativa

**Por que hoje importa:** improbidade é um dos temas de P2 que a Quadrix mais repete em conselhos: o acervo tem **54 itens em 7 provas**. E quase todos giram em torno de uma ideia só: **depois de 2021, sem dolo não há improbidade**.

### 1. Dolo: o que é e o que NÃO é improbidade

- Desde a **Lei 14.230/2021**, **todo** ato de improbidade exige **dolo**. Culpa (negligência, imprudência, imperícia, erro operacional), mesmo grave, **não** basta.
- **Dolo** (art. 1º, § 2º): vontade **livre e consciente** de alcançar o **resultado ilícito**. Não basta ter agido voluntariamente.
- **Não é improbidade:**
- o **mero exercício da função**, sem comprovação de ato doloso com fim ilícito (art. 1º, § 3º);
- a ação ou omissão por **divergência interpretativa** da lei, baseada em jurisprudência, **ainda que não pacificada** (art. 1º, § 8º).

### 2. Os três tipos

| Tipo | Ideia | Exemplos que caem |
|---|---|---|
| **Art. 9º · Enriquecimento ilícito** | O **agente ganha** | Propina; usar bens ou servidores em proveito próprio; patrimônio incompatível com a renda |
| **Art. 10 · Lesão ao erário** | O **cofre perde** | **Ordenar ou permitir despesa não autorizada** em lei; frustrar licitação |
| **Art. 11 · Princípios** (rol **taxativo**, **sem precisar de dano**) | Fere a honestidade, a imparcialidade, a legalidade | **Deixar de prestar contas** (quando obrigado e com condições) **para ocultar irregularidades**; **descumprir normas de parcerias**; revelar segredo; nepotismo |

### 3. Quem responde

- **Particular:** responde se **induzir ou concorrer dolosamente** (art. 3º). O mero beneficiário, sem participar, não.
- **Sócios, cotistas, diretores e colaboradores:** em regra **não** respondem pelo ato imputado à pessoa jurídica; **salvo** participação e benefícios diretos comprovados.
- **Herdeiro ou sucessor:** só a obrigação de **reparar o dano**, **até o limite da herança** (art. 8º). Pena não se herda.
- **Vários réus:** cada um no limite da sua participação, **sem solidariedade**.

### 4. Sanções e prescrição

| Tipo | Suspensão dos direitos políticos | Multa civil | Proibição de contratar |
|---|---|---|---|
| Art. 9º · Enriquecimento | até **14 anos** | = **acréscimo patrimonial** | até **14 anos** |
| Art. 10 · Lesão ao erário | até **12 anos** | = **valor do dano** | até **12 anos** |
| Art. 11 · Princípios | **não há** | até **24 vezes** a remuneração | até **4 anos** |

- Arts. 9º e 10 também levam à **perda da função**. Na unificação de sanções, o teto é de **20 anos** (art. 18-A).
- **Prescrição** (art. 23): **8 anos**, do fato ou, se a infração for permanente, do dia em que cessou. A regra antiga (5 anos do fim do mandato) foi **revogada**.
- **Ressarcimento** por ato **doloso** de improbidade: **imprescritível** (CF, art. 37, § 5º, segundo o STF).

### 5. Processo

| Ponto | Regra |
|---|---|
| Representação à autoridade | **Qualquer pessoa** (art. 14) |
| Indisponibilidade de bens | Em caráter **antecedente ou incidente**; com vários réus, a **soma** não passa do valor da inicial |
| Bem de família | **Não** pode ser bloqueado, **salvo** se for fruto da vantagem indevida |
| Revelia | **Não** gera presunção de veracidade |
| Remessa necessária | **Não há** |
| Inexistência do ato | O juiz julga **improcedente a qualquer momento** |

#### Pares que a banca troca

| A banca escreve | A lei diz |
|---|---|
| Conduta culposa pode ser improbidade | Só **dolo** |
| Divergência interpretativa é improbidade | **Não é** |
| Despesa não autorizada = enriquecimento | **Lesão ao erário** (art. 10) |
| Omitir contas para ocultar irregularidade = lesão ao erário | **Princípios** (art. 11) |
| Lei vale só para agentes públicos | Também para **particular** que induz ou concorre com dolo |
| Sócios, via de regra, respondem | Via de regra **não** respondem |
| Lesão ao erário: multa de 24× e 4 anos | Isso é do **art. 11**; no art. 10, multa = dano e até 12 anos |
| Prescrição em 5 anos do fim do mandato | **8 anos** do fato |
| Só o MP representa | **Qualquer pessoa** |
| Bem de família pode ser bloqueado | **Só** se fruto da vantagem indevida |
| Revelia presume os fatos | **Não** presume |

#### Ganchos de memória

- **Sem dolo, sem improbidade.**
- **Ganhou (9) · cofre perdeu (10) · feriu princípio (11, sem dano).**
- **14 – 12 – 4** e **24 vezes só no 11.**
- **8 anos para punir; devolver o dinheiro (com dolo), nunca prescreve.**

## PARTE B — Portas e protocolos

### 6. P3 do dia — portas e protocolos

| Serviço | Porta | Transporte | Para que serve |
|---|---|---|---|
| FTP | 20 (dados) / 21 (controle) | TCP | Transferência de arquivos |
| SSH | **22** | TCP | Acesso remoto **cifrado** |
| Telnet | **23** | TCP | Acesso remoto **sem** criptografia |
| SMTP | **25** (587 para envio autenticado) | TCP | **Enviar** e-mail |
| DNS | **53** | **UDP e TCP** | Nomes (TCP em transferência de zona e respostas grandes) |
| DHCP | **67** servidor / **68** cliente | UDP | Endereçamento automático |
| HTTP / HTTPS | 80 / 443 | TCP | Web / web cifrada |
| POP3 / IMAP | **110** / **143** | TCP | **Receber** e-mail |
| SNMP | 161 (traps 162) | UDP | Monitoramento |
| RDP | 3389 | TCP | Área de trabalho remota |

- **UDP:** sem conexão, cabeçalho de **8 bytes** (porta de origem, porta de destino, comprimento e checksum).
- **TCP:** abre conexão com three-way handshake; fecha de forma graciosa com **FIN**; o **RST** aborta a conexão na hora.

**Gancho:** **22 seguro, 23 sem segurança** · **SMTP manda, POP/IMAP buscam** · **DHCP: servidor 67, cliente 68** · **FIN despede, RST bate o telefone**.
