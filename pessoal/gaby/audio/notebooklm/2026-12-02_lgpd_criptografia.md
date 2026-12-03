# Fonte NotebookLM — 02/12/2026 — LGPD (Lei 13.709/2018) + criptografia simétrica × assimétrica, hash e assinatura digital

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~25–35 min em **2 Audio Overviews**: A, LGPD, ~20 min; B, criptografia, ~10 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `LGPD + criptografia — 02/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (LGPD (Lei 13.709/2018)):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: dado pessoal identificado ou identificável; fundamentos do art. 2º, inclusive o desenvolvimento econômico e a inovação; o que fica fora da lei (uso particular e não econômico); a lista fechada de dados sensíveis e por que perfil comportamental não está nela; anonimização × pseudonimização com um exemplo de conselho; as dez bases legais e por que o consentimento não é sempre obrigatório, sobretudo no poder público; sensível sem legítimo interesse; criança com pelo menos um dos pais; controlador × operador × encarregado num Coren; encarregado obrigatório em conselho; ANPD com 5 diretores e 4 anos; sanções e por que conselho não leva multa. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Criptografia, hash e assinatura digital):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: a diferença entre chave única e par de chaves com uma analogia, por que a simétrica é rápida e a assimétrica serve para trocar chaves e assinar, o passo a passo da assinatura digital (privada para assinar, pública para conferir) e o fato de ela não dar sigilo, o hash como resumo de mão única e o papel do salt. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — LGPD (Lei 13.709/2018)

**Por que hoje importa:** a LGPD cai em quase toda prova Quadrix de conselho: **21 itens em 8 provas** no acervo, e o CREFITO-17 2026 cobrou cinco seguidos. Para você, que vai cuidar de TI num conselho, é a lei do dia a dia: cadastro de inscritos, atestados, sistema terceirizado, encarregado.

### 1. Fundamentos e alcance (arts. 1º a 4º e 24)

- **Objeto:** tratamento de dados pessoais por pessoa natural ou jurídica, **pública ou privada**, inclusive nos meios digitais.
- **Dado pessoal:** pessoa natural **identificada ou identificável** (o indireto também conta).
- **Fundamentos (art. 2º):** privacidade · **autodeterminação informativa** · liberdade de expressão, informação, comunicação e opinião · intimidade, honra e imagem · **desenvolvimento econômico e tecnológico e inovação** · livre iniciativa, concorrência e defesa do consumidor · direitos humanos, personalidade, dignidade e cidadania.
- **Não se aplica (art. 4º):** pessoa natural para fins **exclusivamente particulares e não econômicos**; fins exclusivamente jornalísticos, artísticos ou acadêmicos; segurança pública, defesa nacional, segurança do Estado, investigação penal; dados vindos do exterior sem tratamento aqui.
- **Estatal em concorrência** (empresa pública, sociedade de economia mista): trata dados **como empresa privada** (art. 24).

### 2. Dado sensível, anonimização e pseudonimização

- **Sensível (art. 5º, II), lista fechada:** origem racial ou étnica · convicção religiosa · opinião política · filiação a sindicato ou a organização religiosa, filosófica ou política · **saúde** ou vida sexual · **genético** · **biométrico**.
- **Não estão na lista:** perfil comportamental (é dado pessoal, art. 12, § 2º), dado financeiro, endereço.

| | Anonimização | Pseudonimização |
|---|---|---|
| Volta ao titular? | **Não**, com meios técnicos razoáveis | **Sim**, com a informação adicional guardada à parte |
| Ainda é dado pessoal? | Não (salvo se revertida) | **Sim** |
| Exemplo | Média de idade dos inscritos por região | CPF trocado por código, tabela de códigos no cofre |

### 3. Bases legais e consentimento (arts. 7º, 11 e 14)

- **Dez bases no art. 7º:** consentimento · **obrigação legal ou regulatória** · **políticas públicas** (Administração) · estudos por órgão de pesquisa · contrato · exercício regular de direitos em processo · proteção da vida · tutela da saúde · **legítimo interesse** · proteção do crédito.
- **Consentimento não é sempre obrigatório.** No poder público, a base costuma ser obrigação legal ou execução de competência.
- **Sensível (art. 11):** lista própria; **sem legítimo interesse e sem proteção do crédito**.
- **Criança (art. 14, § 1º):** consentimento específico e em destaque de **pelo menos um** dos pais ou do responsável legal.

### 4. Agentes de tratamento, encarregado e titular

| Papel | Definição (art. 5º) | No Coren |
|---|---|---|
| **Controlador** | A quem competem as **decisões** sobre o tratamento | O próprio Coren |
| **Operador** | Trata os dados **em nome do controlador** | Empresa que hospeda o sistema de inscrições |
| **Encarregado** | **Canal de comunicação** entre controlador, titulares e ANPD | Servidor designado como DPO |

- **Conselho é autarquia:** indicar encarregado é **obrigatório** (art. 23, III). Não há dispensa por porte.
- **Direitos do titular (art. 18):** confirmação e acesso · correção · anonimização, bloqueio ou eliminação do desnecessário · portabilidade · eliminação do que foi tratado com consentimento · saber com quem compartilharam · revogar o consentimento.

### 5. Poder público, ANPD e sanções

- **Poder público (art. 23):** trata dados para a **finalidade pública**, executando competências legais. A LGPD **convive** com a LAI (não há "prevalência" automática).
- **ANPD:** fiscaliza **públicos e privados**. Conselho Diretor: **5 diretores** (com o Diretor-Presidente), nomeados pelo Presidente da República após aprovação do Senado, **mandato de 4 anos**.
- **Sanções (art. 52):** advertência com prazo para correção → multa simples (até **2% do faturamento** da pessoa jurídica de direito **privado**, teto de **R$ 50 milhões** por infração) → multa diária → publicização → bloqueio → eliminação → suspensões e proibição.
- **Órgãos e entidades públicas** (conselhos incluídos): **não levam multa**; recebem advertência, publicização, bloqueio, eliminação e suspensões (art. 52, § 3º).

**Pegadinhas da Quadrix em LGPD:** "sempre", "em quaisquer hipóteses", "ambos os pais", "dispensa de encarregado", "multa ao Conselho", "6 diretores, 8 anos", "perfil comportamental é sensível".

## PARTE B — Criptografia, hash e assinatura digital

### 6. P3 do dia — criptografia simétrica × assimétrica, hash e assinatura digital

| | Simétrica | Assimétrica | Hash |
|---|---|---|---|
| Chaves | **1** secreta compartilhada | **Par**: pública e privada | Nenhuma |
| Exemplos | AES, 3DES | RSA, ECC | SHA-256, SHA-3 |
| Velocidade | Rápida | Lenta | Rápida |
| Garante | Confidencialidade | Confidencialidade ou autoria | Integridade |
| Problema | Distribuir a chave | Desempenho | Não é reversível |

- **Confidencialidade com assimétrica:** cifra com a **pública do destinatário**; só a privada dele abre.
- **Assinatura digital:** hash do documento → cifra o hash com a **privada do remetente** → quem recebe confere com a **pública**. Garante **autoria, integridade e não repúdio**, **não** sigilo.
- **Hash:** tamanho fixo, mão única; um bit mudado muda tudo. MD5 e SHA-1 têm colisões conhecidas.
- **Salt:** valor aleatório somado à senha antes do hash, para senhas iguais gerarem hashes diferentes e frustrar rainbow tables. **Não** acelera nada nem cifra o canal.
- **Na prática (TLS/HTTPS):** a assimétrica troca uma chave de sessão; a simétrica cifra os dados.

**Gancho:** *assina com a privada, confere com a pública; cifra com a pública do outro, abre com a privada dele.*
