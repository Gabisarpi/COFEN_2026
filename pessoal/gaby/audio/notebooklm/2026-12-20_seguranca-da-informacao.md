# Fonte NotebookLM — 20/12/2026 — Segurança da informação: princípios, criptografia, ataques, autenticação e normas

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~30 min em **2 Audio Overviews**: A, princípios a ataques, ~18 min; B, autenticação e normas, ~12 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Segurança da informação — 20/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Princípios, criptografia, ICP-Brasil e ataques):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: CIDA com exemplos (alterou, vazou, parou), privilégio mínimo, zero-day, zero trust, simétrica × assimétrica, modo CBC, ICP-Brasil com AC × AR e a presunção de veracidade da MP 2.200-2, certificado EV, DDoS, tipos de firewall, iptables, pfSense, IDS × IPS e HIDS × NIDS. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Autenticação, normas e fontes oficiais):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: MFA e por que senha + VPN ou biometria sozinha não bastam, TPM e MDM, ISO 27001 × 27002 × 27032, NIST CSF 2.0 e CIS Controls como referências voluntárias, e o que dizem a MP 2.200-2, o NIST e o CERT.br. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Princípios, criptografia, ICP-Brasil e ataques

**Por que hoje importa:** segurança é o bloco com mais itens no acervo do 407, e as normas (27001 × 27002) e a ICP-Brasil (AC × AR) aparecem em quase toda prova. São **30 itens reais** de 7 provas.

### 1. Princípios

- **C**onfidencialidade (só quem pode lê) · **I**ntegridade (sem alteração indevida) · **D**isponibilidade (acessível quando precisa) · **A**utenticidade (é de quem diz ser). Não repúdio: o autor não pode negar.
- **Alterou** = integridade · **vazou** = confidencialidade · **parou** = disponibilidade.
- **Privilégio mínimo:** só o acesso necessário à função.
- **Zero-day:** falha **sem correção pública**. Com patch publicado, deixa de ser zero-day.
- **Zero trust:** nada é confiável por estar "dentro"; verificar **continuamente**.

### 2. Criptografia e ICP-Brasil

- **Simétrica:** uma chave, rápida (AES). **Assimétrica:** par de chaves, lenta (RSA, ECC). **Hash:** mão única, integridade.
- **CBC:** cada bloco é combinado (XOR) com o cifrado anterior; o primeiro, com o **vetor de inicialização**.
- **ICP-Brasil:** AC-Raiz (ITI) credencia as ACs; **AC emite, renova e revoga**; **AR identifica e cadastra** o titular e encaminha à AC.
- **Certificado EV:** validação mais rigorosa da organização (DV só o domínio; OV a organização).

### 3. Ataques e defesas

- **DoS/DDoS:** derruba a **disponibilidade**, de forma remota (botnet). Não é invasão.
- **Firewall:** filtro de pacotes (IP, porta) → stateful (estado da conexão) → **NGFW** (inspeção profunda, aplicações, IPS integrado).
- **iptables** configura o **netfilter** do kernel: cadeias INPUT, OUTPUT, FORWARD.
- **pfSense:** pf (camadas 3 e 4); camada 7 com pacotes extras (Snort, Suricata, Squid).
- **IDS** detecta e alerta · **IPS** também **bloqueia**. **HIDS** no host · **NIDS** na rede.

## PARTE B — Autenticação, normas e fontes oficiais

### 4. Autenticação e dispositivos

- **MFA:** fatores de **tipos diferentes**: sabe (senha) + tem (celular, token) + é (biometria).
- Senha forte + VPN = **um** fator. Biometria **sozinha** = um fator.
- **TPM + criptografia de disco:** equipamento furtado não revela os dados. **MDM:** celular fora da política perde acesso.

### 5. Normas e frameworks

| Referência | O que é |
|---|---|
| **ISO/IEC 27001** | requisitos do **SGSI**; **certifica**; alta direção estabelece a política |
| **ISO/IEC 27002** | guia de **controles** (93 em 2022: organizacionais, pessoas, físicos, tecnológicos); não certifica |
| **ISO/IEC 27032** | segurança cibernética e colaboração entre partes |
| **NIST CSF 2.0** | voluntário: Governar, Identificar, Proteger, Detectar, Responder, Recuperar |
| **CIS Controls v8** | boas práticas priorizadas, voluntárias |

### 6. Na fonte oficial

- **MP nº 2.200-2/2001** ([planalto.gov.br](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm)), texto legal, art. 10, § 1º: as declarações em documentos eletrônicos com certificação ICP-Brasil **"presumem-se verdadeiros em relação aos signatários"**. É isso que dá validade jurídica à assinatura digital. Os arts. 6º e 7º separam AC (emite, expede, distribui, revoga) e AR (identifica e cadastra, encaminha à AC).
- **NIST SP 800-207** ([csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/207/final)): zero trust; nenhuma confiança implícita pela localização na rede; autenticação e autorização a cada sessão.
- **NIST SP 800-94**: IDS × IPS (detecção × prevenção). **NIST CSF 2.0** ([nist.gov/cyberframework](https://www.nist.gov/cyberframework)): as seis funções acima, com a nova função **Governar**.
- **CERT.br, Cartilha** ([cartilha.cert.br](https://cartilha.cert.br/)): ativar a **verificação em duas etapas** sempre que disponível; manter sistemas atualizados.
- **ABNT NBR ISO/IEC 27001 e 27002:2022**: normas pagas; cite pela cláusula (27001, 5.2: política estabelecida pela alta direção).
