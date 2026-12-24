# Revisão — 20/12/2026 (domingo) — Segurança da informação: princípios, criptografia, ataques, autenticação e normas

**Tags:** `esp.tic.seguranca`  
**PDF:** `pessoal/gaby/revisao/2026-12-20_seguranca-da-informacao/folha-de-estudo_seguranca-da-informacao.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_seguranca-da-informacao.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-20_seguranca-da-informacao.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-20_seguranca-da-informacao_anki.tsv` (Anki/Quizlet) e `2026-12-20_seguranca-da-informacao_notebooklm.md`  
**Caderno C/E (31 itens, 30 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-20_seguranca-da-informacao/` · [abrir](https://claude.ai/artifact/ThH7MYpcMtJnapF5xc66Yx)  
**Fonte oficial:** MP 2.200-2/2001 (texto legal), NIST SP 800-207, SP 800-94, NIST CSF 2.0, CERT.br, ABNT NBR ISO/IEC 27001/27002.



## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki |
| 0:15–1:00 | Ler as seções 1 a 6 |
| 1:00–2:00 | Caderno: S1 (princípios) e S2 (criptografia e ICP-Brasil) |
| 2:00–2:15 | Pausa |
| 2:15–3:30 | Caderno: S3 (ataques e defesas), S4 (MFA) e S5 (normas) |
| 3:30–4:00 | "Teste-se" · gabarito · erros · baixar o resultado |
| 4:00–5:00 | **Preparar a discursiva de amanhã:** reler a seção 1 e a seção 5 da folha de 18/12 (CERT.br e backup) |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 1, 2 e 5 · núcleos S2 e S5 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "Segurança da informação — 20/12", adicione a fonte `2026-12-20_seguranca-da-informacao.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 20/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_seguranca-da-informacao.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 20/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 20/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-20_seguranca-da-informacao_anki.tsv` · NotebookLM: fonte `2026-12-20_seguranca-da-informacao_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** segurança é o bloco com mais itens no acervo do 407, e as normas (27001 × 27002) e a ICP-Brasil (AC × AR) aparecem em quase toda prova. São **30 itens reais** de 7 provas.

## 1. Princípios

- **C**onfidencialidade (só quem pode lê) · **I**ntegridade (sem alteração indevida) · **D**isponibilidade (acessível quando precisa) · **A**utenticidade (é de quem diz ser). Não repúdio: o autor não pode negar.
- **Alterou** = integridade · **vazou** = confidencialidade · **parou** = disponibilidade.
- **Privilégio mínimo:** só o acesso necessário à função.
- **Zero-day:** falha **sem correção pública**. Com patch publicado, deixa de ser zero-day.
- **Zero trust:** nada é confiável por estar "dentro"; verificar **continuamente**.

## 2. Criptografia e ICP-Brasil

- **Simétrica:** uma chave, rápida (AES). **Assimétrica:** par de chaves, lenta (RSA, ECC). **Hash:** mão única, integridade.
- **CBC:** cada bloco é combinado (XOR) com o cifrado anterior; o primeiro, com o **vetor de inicialização**.
- **ICP-Brasil:** AC-Raiz (ITI) credencia as ACs; **AC emite, renova e revoga**; **AR identifica e cadastra** o titular e encaminha à AC.
- **Certificado EV:** validação mais rigorosa da organização (DV só o domínio; OV a organização).

## 3. Ataques e defesas

- **DoS/DDoS:** derruba a **disponibilidade**, de forma remota (botnet). Não é invasão.
- **Firewall:** filtro de pacotes (IP, porta) → stateful (estado da conexão) → **NGFW** (inspeção profunda, aplicações, IPS integrado).
- **iptables** configura o **netfilter** do kernel: cadeias INPUT, OUTPUT, FORWARD.
- **pfSense:** pf (camadas 3 e 4); camada 7 com pacotes extras (Snort, Suricata, Squid).
- **IDS** detecta e alerta · **IPS** também **bloqueia**. **HIDS** no host · **NIDS** na rede.

## 4. Autenticação e dispositivos

- **MFA:** fatores de **tipos diferentes**: sabe (senha) + tem (celular, token) + é (biometria).
- Senha forte + VPN = **um** fator. Biometria **sozinha** = um fator.
- **TPM + criptografia de disco:** equipamento furtado não revela os dados. **MDM:** celular fora da política perde acesso.

## 5. Normas e frameworks

| Referência | O que é |
|---|---|
| **ISO/IEC 27001** | requisitos do **SGSI**; **certifica**; alta direção estabelece a política |
| **ISO/IEC 27002** | guia de **controles** (93 em 2022: organizacionais, pessoas, físicos, tecnológicos); não certifica |
| **ISO/IEC 27032** | segurança cibernética e colaboração entre partes |
| **NIST CSF 2.0** | voluntário: Governar, Identificar, Proteger, Detectar, Responder, Recuperar |
| **CIS Controls v8** | boas práticas priorizadas, voluntárias |

## 6. Na fonte oficial

- **MP nº 2.200-2/2001** ([planalto.gov.br](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm)), texto legal, art. 10, § 1º: as declarações em documentos eletrônicos com certificação ICP-Brasil **"presumem-se verdadeiros em relação aos signatários"**. É isso que dá validade jurídica à assinatura digital. Os arts. 6º e 7º separam AC (emite, expede, distribui, revoga) e AR (identifica e cadastra, encaminha à AC).
- **NIST SP 800-207** ([csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/207/final)): zero trust; nenhuma confiança implícita pela localização na rede; autenticação e autorização a cada sessão.
- **NIST SP 800-94**: IDS × IPS (detecção × prevenção). **NIST CSF 2.0** ([nist.gov/cyberframework](https://www.nist.gov/cyberframework)): as seis funções acima, com a nova função **Governar**.
- **CERT.br, Cartilha** ([cartilha.cert.br](https://cartilha.cert.br/)): ativar a **verificação em duas etapas** sempre que disponível; manter sistemas atualizados.
- **ABNT NBR ISO/IEC 27001 e 27002:2022**: normas pagas; cite pela cláusula (27001, 5.2: política estabelecida pela alta direção).

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | Alterar um cadastro sem autorização compromete a integridade. |
| 2 | Uma falha com correção já publicada continua sendo zero-day até ser aplicada. |
| 3 | No zero trust, o usuário é validado uma vez e passa a ser confiável. |
| 4 | Na ICP-Brasil, a AR emite os certificados. |
| 5 | A criptografia assimétrica usa uma única chave. |
| 6 | O DDoS visa à indisponibilidade do serviço. |
| 7 | O IDS bloqueia o tráfego malicioso em tempo real. |
| 8 | Senha forte com VPN equivale a MFA. |
| 9 | A ISO/IEC 27002, sozinha, basta para certificar um SGSI. |
| 10 | O NIST CSF é obrigatório para todas as organizações. |
| 11 | Documento assinado com certificado ICP-Brasil presume-se verdadeiro em relação ao signatário. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| | | | |

## Amanhã

**21/12 (segunda):** discursiva real do CRQ-RS 2026 (backup e recovery) + bloco técnico de 39 itens em modo prova.
