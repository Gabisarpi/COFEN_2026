# Revisão — 02/12/2026 (quarta) — LGPD (Lei 13.709/2018) + P3 do dia: criptografia simétrica × assimétrica, hash e assinatura digital

**Tags:** `comp.leg.lgpd` · `esp.tic.seguranca`  
**PDF:** `pessoal/gaby/revisao/2026-12-02_lgpd_criptografia/folha-de-estudo_lgpd_criptografia.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_lgpd_criptografia.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-02_lgpd_criptografia.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-02_lgpd_criptografia_anki.tsv` (Anki/Quizlet) e `2026-12-02_lgpd_criptografia_notebooklm.md`  
**Caderno C/E (27 itens, 22 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-02_lgpd_criptografia/` · [abrir](https://claude.ai/artifact/8qM14KkjKqC3P3p2vL4vaf)  
**Fonte oficial:** LGPD no Planalto: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>

## Roteiro do dia (2 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:10 | **Revisão espaçada:** Anki (o que vencer hoje) + **Refazer** do organograma (caderno de 29/11) |
| 0:10–0:40 | Ler as seções 1 a 5 e os quadros desta folha |
| 0:40–1:20 | Caderno: núcleos L1 a L5 (21 itens, 18 de provas reais), sem consultar |
| 1:20–1:45 | **P3 do dia:** seção 6 + núcleo T1 do caderno (6 itens) |
| 1:45–2:00 | "Teste-se" · conferir o `gabarito-do-teste-se_lgpd_criptografia.pdf` · "Meus erros do dia" · baixar o resultado do caderno |

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "LGPD + criptografia — 02/12", adicione a fonte `2026-12-02_lgpd_criptografia.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B. Ouça no deslocamento ou na academia: é reforço, não substitui os passos abaixo.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki + [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 29/11 → caderno → **Revisar → Para revisar → Refazer** | Responda de cabeça antes de virar; no caderno voltam só os erros e as dúvidas |
| 2 | **Ler a folha** (seções 1 a 5) | Este PDF | Leitura ativa: sublinhe o que é número, lista fechada ou "quem faz o quê" |
| 3 | **Caderno: LGPD** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 02/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução de cada item logo depois |
| 4 | **P3 do dia** | Seção 6 + núcleo T1 no caderno | Mesmo procedimento do passo 3 |
| 5 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_lgpd_criptografia.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 6 | **Baixar o resultado do caderno** | Caderno → botão **Baixar arquivo** | Sai `…yaml.txt` em Downloads; **não precisa renomear**: me diga "salve meu resultado" |
| 7 | **Âncoras dos erros** | Painel → card de 02/12 → campo de nota | Uma frase por erro; ou me mande no chat |
| 8 | **Marcar o dia como feito** | Painel → card de 02/12 → **Feito** | Corrija as horas se precisar |
| 9 | **Importar os flashcards de hoje** (para amanhã) | Anki: *Arquivo → Importar* `2026-12-02_lgpd_criptografia_anki.tsv` · NotebookLM: fonte `2026-12-02_lgpd_criptografia_notebooklm.md` → Studio → Flashcards → Personalizar (prompt no topo do arquivo) | Só importar; a revisão é amanhã no passo 1 |

**Por que hoje importa:** a LGPD cai em quase toda prova Quadrix de conselho: **21 itens em 8 provas** no acervo, e o CREFITO-17 2026 cobrou cinco seguidos. Para você, que vai cuidar de TI num conselho, é a lei do dia a dia: cadastro de inscritos, atestados, sistema terceirizado, encarregado.

## 1. Fundamentos e alcance (arts. 1º a 4º e 24)

- **Objeto:** tratamento de dados pessoais por pessoa natural ou jurídica, **pública ou privada**, inclusive nos meios digitais.
- **Dado pessoal:** pessoa natural **identificada ou identificável** (o indireto também conta).
- **Fundamentos (art. 2º):** privacidade · **autodeterminação informativa** · liberdade de expressão, informação, comunicação e opinião · intimidade, honra e imagem · **desenvolvimento econômico e tecnológico e inovação** · livre iniciativa, concorrência e defesa do consumidor · direitos humanos, personalidade, dignidade e cidadania.
- **Não se aplica (art. 4º):** pessoa natural para fins **exclusivamente particulares e não econômicos**; fins exclusivamente jornalísticos, artísticos ou acadêmicos; segurança pública, defesa nacional, segurança do Estado, investigação penal; dados vindos do exterior sem tratamento aqui.
- **Estatal em concorrência** (empresa pública, sociedade de economia mista): trata dados **como empresa privada** (art. 24).

## 2. Dado sensível, anonimização e pseudonimização

- **Sensível (art. 5º, II), lista fechada:** origem racial ou étnica · convicção religiosa · opinião política · filiação a sindicato ou a organização religiosa, filosófica ou política · **saúde** ou vida sexual · **genético** · **biométrico**.
- **Não estão na lista:** perfil comportamental (é dado pessoal, art. 12, § 2º), dado financeiro, endereço.

| | Anonimização | Pseudonimização |
|---|---|---|
| Volta ao titular? | **Não**, com meios técnicos razoáveis | **Sim**, com a informação adicional guardada à parte |
| Ainda é dado pessoal? | Não (salvo se revertida) | **Sim** |
| Exemplo | Média de idade dos inscritos por região | CPF trocado por código, tabela de códigos no cofre |

## 3. Bases legais e consentimento (arts. 7º, 11 e 14)

- **Dez bases no art. 7º:** consentimento · **obrigação legal ou regulatória** · **políticas públicas** (Administração) · estudos por órgão de pesquisa · contrato · exercício regular de direitos em processo · proteção da vida · tutela da saúde · **legítimo interesse** · proteção do crédito.
- **Consentimento não é sempre obrigatório.** No poder público, a base costuma ser obrigação legal ou execução de competência.
- **Sensível (art. 11):** lista própria; **sem legítimo interesse e sem proteção do crédito**.
- **Criança (art. 14, § 1º):** consentimento específico e em destaque de **pelo menos um** dos pais ou do responsável legal.

## 4. Agentes de tratamento, encarregado e titular

| Papel | Definição (art. 5º) | No Coren |
|---|---|---|
| **Controlador** | A quem competem as **decisões** sobre o tratamento | O próprio Coren |
| **Operador** | Trata os dados **em nome do controlador** | Empresa que hospeda o sistema de inscrições |
| **Encarregado** | **Canal de comunicação** entre controlador, titulares e ANPD | Servidor designado como DPO |

- **Conselho é autarquia:** indicar encarregado é **obrigatório** (art. 23, III). Não há dispensa por porte.
- **Direitos do titular (art. 18):** confirmação e acesso · correção · anonimização, bloqueio ou eliminação do desnecessário · portabilidade · eliminação do que foi tratado com consentimento · saber com quem compartilharam · revogar o consentimento.

## 5. Poder público, ANPD e sanções

- **Poder público (art. 23):** trata dados para a **finalidade pública**, executando competências legais. A LGPD **convive** com a LAI (não há "prevalência" automática).
- **ANPD:** fiscaliza **públicos e privados**. Conselho Diretor: **5 diretores** (com o Diretor-Presidente), nomeados pelo Presidente da República após aprovação do Senado, **mandato de 4 anos**.
- **Sanções (art. 52):** advertência com prazo para correção → multa simples (até **2% do faturamento** da pessoa jurídica de direito **privado**, teto de **R$ 50 milhões** por infração) → multa diária → publicização → bloqueio → eliminação → suspensões e proibição.
- **Órgãos e entidades públicas** (conselhos incluídos): **não levam multa**; recebem advertência, publicização, bloqueio, eliminação e suspensões (art. 52, § 3º).

**Pegadinhas da Quadrix em LGPD:** "sempre", "em quaisquer hipóteses", "ambos os pais", "dispensa de encarregado", "multa ao Conselho", "6 diretores, 8 anos", "perfil comportamental é sensível".

## 6. P3 do dia — criptografia simétrica × assimétrica, hash e assinatura digital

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

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | A LGPD protege também os dados de pessoa identificável de forma indireta. |
| 2 | O desenvolvimento econômico e tecnológico é fundamento da LGPD. |
| 3 | A LGPD se aplica à agenda pessoal de contatos de uma pessoa natural. |
| 4 | Dado biométrico é dado pessoal sensível. |
| 5 | O dado pseudonimizado deixa de ser dado pessoal. |
| 6 | O consentimento é sempre exigido para o tratamento de dados pela Administração. |
| 7 | O legítimo interesse pode fundamentar o tratamento de dados sensíveis. |
| 8 | Para dados de criança, basta o consentimento de um dos pais. |
| 9 | O operador é quem toma as decisões sobre o tratamento. |
| 10 | Um conselho profissional pode dispensar a indicação de encarregado. |
| 11 | A ANPD pode aplicar multa de 2% do faturamento a um conselho profissional. |
| 12 | Na assinatura digital, o hash é cifrado com a chave privada do remetente. |
| 13 | A criptografia simétrica usa um par de chaves, pública e privada. |
| 14 | A função de hash permite recuperar a mensagem original. |

## Meus erros do dia

**Resultado (02/12, fechado em 11/12):** caderno 20/27 (líquido +13) · LGPD 14/21 · criptografia 6/6 · **Teste-se:** 12/14.

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| L2-2 · perfil comportamental é sensível | C (certeza) | E | Lista de sensíveis é fechada; perfil não está nela. |
| L3-3 + Teste-se 7 · legítimo interesse e dado sensível | errei 2× | não cabe | Sensível tem menos portas: sem legítimo interesse, sem crédito. |
| L3-1 · consentimento sempre obrigatório na Administração | C (dúvida) | E | No Coren, a base é a lei e a finalidade pública. |
| L5-1 · poder público vinculado à finalidade pública | E (dúvida) | C | Art. 23: finalidade pública. |
| L1-4 · não protege identificação indireta | C (dúvida) | E | Identificada OU identificável. |
| L1-2 · estatal em concorrência = privada | E (dúvida) | C | Estatal que concorre = empresa privada (art. 24). |
| L4-1 · acessar, corrigir e excluir | E (dúvida) | C | Síntese simples de direitos do art. 18: a Quadrix dá C. |
| Teste-se 14 · hash recupera a mensagem | errei | E | Hash é mão única. |

## Amanhã

**03/12 (quinta):** Bloco C/E P2 em modo prova (30 itens reais: enfermagem + improbidade + Lei 9.784 + LGPD) · P3 do dia: SLA × OLA × contrato de apoio.
