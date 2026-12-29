# Resumo aprofundado — 20/12 · Segurança da informação: princípios, criptografia e ICP-Brasil, ameaças e defesas, autenticação e normas

> **Prova:** P3 (segurança da informação, o bloco com mais itens no acervo do 407).
> **Fontes oficiais usadas:** Medida Provisória nº 2.200-2/2001 (ICP-Brasil) ([Planalto](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm)); Lei nº 14.063/2020 (níveis de assinatura eletrônica); NIST SP 800-207 (zero trust), SP 800-94 (IDPS), SP 800-63 (identidade digital), SP 800-41 (firewalls), NIST Cybersecurity Framework 2.0; CERT.br, *Cartilha de Segurança para Internet*; ABNT NBR ISO/IEC 27001 e 27002:2022 (citadas pela cláusula, por serem pagas); CIS Controls v8.

## 1. Princípios

| Propriedade | Pergunta | Exemplo de quebra |
|---|---|---|
| **Confidencialidade** | só quem pode **lê**? | vazamento do cadastro de inscritos |
| **Integridade** | o dado está **correto**, sem alteração indevida? | alguém altera um cadastro funcional |
| **Disponibilidade** | está **acessível** quando precisa? | sistema fora do ar por DDoS |
| **Autenticidade** | é de **quem diz ser**? | e-mail falso em nome do Cofen |
| **Não repúdio** | o autor **não pode negar** | assinatura digital de um parecer |

- **Gancho:** **alterou** = integridade · **vazou** = confidencialidade · **parou** = disponibilidade.
- **Privilégio mínimo:** cada um com o acesso estritamente necessário. **Necessidade de conhecer** (*need to know*). **Segregação de funções:** quem solicita não aprova.
- **Defesa em profundidade:** várias camadas de controle.
- **Zero trust** (NIST SP 800-207): **nenhuma confiança implícita** pela localização na rede; usuário, dispositivo e contexto são **verificados a cada acesso**, de forma contínua.
- **Vulnerabilidade** (fraqueza) × **ameaça** (o que pode explorar) × **risco** (probabilidade × impacto) × **incidente** (o evento que ocorreu).
- **Zero-day:** vulnerabilidade **sem correção pública**. Publicado o patch, deixa de ser zero-day, mesmo que ainda não aplicado.

## 2. Criptografia (revisão de 02/12) e ICP-Brasil

- **Simétrica** (uma chave, rápida: AES) × **assimétrica** (par de chaves, lenta: RSA, ECC) × **hash** (mão única, integridade: SHA-256).
- **Modos de operação** (NIST SP 800-38A): **ECB** cifra cada bloco independentemente (blocos iguais geram cifrados iguais: inseguro); **CBC** combina cada bloco com o **cifrado anterior** e usa **vetor de inicialização** no primeiro; **GCM** cifra e autentica.
- **Assinatura digital:** hash cifrado com a **chave privada** do signatário. Garante **autenticidade, integridade e não repúdio**.

### ICP-Brasil (MP 2.200-2/2001)

| Entidade | Papel |
|---|---|
| **Comitê Gestor** | políticas e normas da ICP-Brasil |
| **AC-Raiz** (o **ITI**, autarquia federal) | primeira da cadeia; **credencia, fiscaliza** e emite certificados para as ACs; **não** emite para usuário final |
| **AC** (autoridade certificadora) | **emite, expede, distribui, revoga e gerencia** os certificados |
| **AR** (autoridade de registro) | **identifica e cadastra** o titular, presencialmente, e **encaminha** a solicitação à AC |

- **Art. 10, § 1º:** as declarações em documentos eletrônicos com certificação ICP-Brasil **"presumem-se verdadeiros em relação aos signatários"**. É o que dá validade jurídica à assinatura digital no Brasil.
- **Art. 10, § 2º:** a lei **não impede** outros meios de comprovação de autoria e integridade, desde que **admitidos pelas partes** ou aceitos por quem recebe.
- **Lei 14.063/2020** (assinaturas com entes públicos): **simples**, **avançada** e **qualificada**; a **qualificada** é a que usa certificado **ICP-Brasil**.
- **Certificados:** **A1** (gerado e guardado em **software**, validade de até 1 ano) × **A3** (em **token ou cartão** criptográfico). **LCR** (lista de certificados revogados) e **OCSP** verificam revogação.
- **Certificados TLS de sites:** **DV** valida só o domínio; **OV** valida a organização; **EV** faz a verificação **mais rigorosa** da organização.

## 3. Ameaças e ataques

| Ataque | O que é |
|---|---|
| **Phishing** | mensagem falsa que induz a vítima a entregar dados ou clicar; **spear phishing** é direcionado; **smishing** por SMS; **vishing** por voz |
| **Ransomware** | cifra os dados e pede resgate; hoje também **vaza** dados (dupla extorsão) |
| **DoS / DDoS** | sobrecarrega o alvo para derrubar a **disponibilidade**; o DDoS usa muitas origens (**botnet**); é feito **remotamente** |
| **Man-in-the-middle** | intercepta a comunicação entre duas partes |
| **SQL injection** | entrada maliciosa vira comando no banco; defesa: **consultas parametrizadas** |
| **XSS** | injeta script no navegador de outros usuários |
| **Força bruta / credential stuffing** | tenta senhas em massa / reutiliza senhas vazadas |
| **Engenharia social** | explora a confiança das pessoas |
| **Malware:** vírus (precisa de hospedeiro), **worm** (se espalha sozinho), **cavalo de troia** (parece legítimo), **rootkit** (se esconde), **spyware**, **keylogger**, **backdoor** | |

## 4. Defesas de rede

- **Firewall de filtro de pacotes:** decide por IP, porta e protocolo. **Stateful:** acompanha o **estado** das conexões. **NGFW:** inspeção profunda, identificação de **aplicações**, IPS integrado.
- **iptables** configura o **netfilter** do kernel Linux; cadeias **INPUT** (entra no host), **OUTPUT** (sai do host), **FORWARD** (atravessa o host).
- **pfSense:** o **pf** filtra nas camadas 3 e 4; camada 7 depende de pacotes adicionais (Snort, Suricata, Squid).
- **IDS × IPS** (NIST SP 800-94): o **IDS detecta e alerta**; o **IPS** fica no caminho e **bloqueia**. **HIDS** no host; **NIDS** no tráfego. Detecção por **assinatura** (conhecidos) × por **anomalia** (desvio do normal, mais falsos positivos).
- **DMZ:** rede intermediária para servidores expostos à internet.
- **WAF:** firewall de aplicação web (contra SQL injection, XSS).
- **SIEM:** centraliza, **correlaciona** e alerta; **SOC** é a equipe que monitora.

## 5. Autenticação e dispositivos

- **Fatores:** algo que você **sabe** (senha), **tem** (token, celular) e **é** (biometria). **MFA** combina fatores de **tipos diferentes**; duas senhas são o mesmo fator.
- **Senha forte + VPN** ainda é **um** fator. **Biometria sozinha** é um fator.
- O CERT.br recomenda ativar a **verificação em duas etapas** sempre que disponível.
- **TPM + criptografia de disco** (BitLocker): equipamento furtado não revela dados. **MDM:** impõe política aos celulares (senha, criptografia, atualização) e bloqueia quem não cumpre.
- **SSO** (login único) e **federação** (SAML, OpenID Connect); **RADIUS** e **802.1X** para acesso à rede.

## 6. Normas e frameworks

| Referência | O que é |
|---|---|
| **ISO/IEC 27001:2022** | requisitos do **SGSI** (sistema de gestão de segurança da informação): contexto, **liderança**, planejamento por **riscos**, operação, avaliação e **melhoria contínua** (PDCA); é a norma **certificável**; a **alta direção** estabelece a política (cláusula 5.2) |
| **ISO/IEC 27002:2022** | **guia de controles**: **93 controles** em **4 temas** (organizacionais 37, de pessoas 8, físicos 14, tecnológicos 34); apoia a 27001, **não certifica** sozinha |
| **ISO/IEC 27005** | gestão de **riscos** de segurança da informação |
| **ISO/IEC 27032** | **segurança cibernética**; colaboração entre as partes no ciberespaço |
| **ISO/IEC 27701** | extensão para **privacidade** (dados pessoais) |
| **NIST CSF 2.0** (2024) | **voluntário**; funções **Governar, Identificar, Proteger, Detectar, Responder, Recuperar** |
| **CIS Controls v8** | **18 controles** priorizados, voluntários, em grupos de implementação (IG1 a IG3) |

- **PSI** (política de segurança da informação): aprovada pela **alta direção**, divulgada a todos, revisada periodicamente; sem patrocínio, não funciona.
- **Classificação da informação** e **conscientização** dos usuários são controles organizacionais e de pessoas.

## 7. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| alteração não autorizada compromete a disponibilidade | compromete a **integridade** |
| falha com patch publicado continua sendo zero-day | **deixa de ser** |
| no zero trust, a validação inicial é definitiva | verificação **contínua** |
| na ICP-Brasil, a AR emite o certificado | a **AC** emite; a AR **identifica e cadastra** |
| documento com certificado ICP-Brasil precisa de firma reconhecida | presume-se **verdadeiro** em relação ao signatário |
| o DDoS serve para instalar malware | visa a **indisponibilidade** |
| o IDS bloqueia | **detecta e alerta**; o IPS bloqueia |
| biometria sozinha equivale a MFA | é **um** fator |
| a ISO 27001 trata só de aspectos técnicos | é norma de **gestão** |
| a 27002 basta para certificar | certifica-se pela **27001** |
| o NIST CSF e o CIS são obrigatórios para todas | **voluntários** |

## 8. Quadro de memorização

- **C-I-D-A + não repúdio.** Alterou, vazou, parou.
- **AC emite · AR registra · ITI é a raiz.** Presunção de veracidade: **art. 10, § 1º**.
- **A1 software · A3 token.** **DV < OV < EV.**
- **IDS avisa · IPS barra · HIDS host · NIDS rede.**
- **MFA = tipos diferentes.**
- **27001 certifica (SGSI) · 27002 orienta (93 controles, 4 temas) · CSF 2.0 com "Governar".**

## Fontes

- Medida Provisória nº 2.200-2/2001: <https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm>
- Lei nº 14.063/2020: <https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l14063.htm>
- NIST SP 800-207, 800-94, 800-63, 800-41 e 800-38A: <https://csrc.nist.gov>; NIST CSF 2.0: <https://www.nist.gov/cyberframework>
- CERT.br, *Cartilha de Segurança para Internet*: <https://cartilha.cert.br>
- CIS Controls v8: <https://www.cisecurity.org/controls>
- ABNT NBR ISO/IEC 27001:2022, 27002:2022, 27005, 27032 e 27701.
