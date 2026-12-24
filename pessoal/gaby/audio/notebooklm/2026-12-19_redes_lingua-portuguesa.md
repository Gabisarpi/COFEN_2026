# Fonte NotebookLM — 19/12/2026 — Redes de computadores + Língua Portuguesa

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~30 min em **2 Audio Overviews**: A, redes, ~18 min; B, VPN, Wi-Fi e LP, ~12 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Redes + LP — 19/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (OSI, TCP/IP, IPv6, DNS, DHCP, VLAN e NAT):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: as sete camadas OSI com um equipamento de exemplo em cada uma, TCP × UDP e o three-way handshake, IPv6 sem broadcast, registros DNS, o DORA do DHCP com as portas, VLAN e roteamento entre VLANs, NAT/PAT e as faixas privadas da RFC 1918. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (VPN, Wi-Fi, Língua Portuguesa e RFCs):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: VPN IPsec (AH × ESP, transporte × túnel) e SSL/TLS, WPA2 × WPA3 e as faixas de 2,4 e 5 GHz, como a Quadrix cobra reescrita em Língua Portuguesa, e o que cada RFC estabelece. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — OSI, TCP/IP, IPv6, DNS, DHCP, VLAN e NAT

**Por que hoje importa:** redes caem em todas as provas de TI da Quadrix, e a LP do COREN-PR é a prova mais próxima da sua (mesmo tipo de texto e de comando). São **39 itens reais**.

### 1. Modelo OSI e TCP/IP

| Camada OSI | Faz | Exemplos |
|---|---|---|
| 7 Aplicação | serviço ao usuário | HTTP, DNS, DHCP, SMTP |
| 6 Apresentação | formato, criptografia, compressão | TLS (didaticamente), JPEG |
| 5 Sessão | abre e mantém diálogos | — |
| 4 Transporte | fim a fim, portas | TCP, UDP |
| 3 Rede | endereçamento lógico, roteamento | IP, ICMP; roteador |
| 2 Enlace | quadro, MAC | Ethernet, 802.11; switch |
| 1 Física | bits no meio | cabo, rádio; hub |

- **TCP:** orientado a conexão (three-way handshake SYN, SYN-ACK, ACK), confiável, ordenado. **UDP:** sem conexão, mais leve (DNS, DHCP, VoIP).
- **TCP/IP** tem 4 camadas: aplicação, transporte, internet, acesso à rede.

### 2. IPv6, DNS e DHCP

- **IPv6:** 128 bits, hexadecimal; **sem broadcast** (usa multicast e anycast); **sem NAT** como regra; cabeçalho base fixo de 40 bytes; fragmentação só na origem.
- **DNS:** nomes → IP; UDP/TCP 53. Registros: A (IPv4), AAAA (IPv6), MX (e-mail), CNAME (apelido), PTR (reverso), NS.
- **DHCP:** distribui IP, máscara, gateway e DNS. DORA: Discover, Offer, Request, Ack. UDP 67 (servidor) e 68 (cliente).

### 3. VLAN e NAT

- **VLAN** (802.1Q): divide um switch em redes lógicas separadas (**domínios de broadcast**). Entre VLANs, só com **roteamento** (roteador ou switch L3). **Trunk** leva várias VLANs com *tag*.
- **NAT:** traduz IPs privados para o público. **PAT/NAT overload:** muitos privados num público, diferenciados pela **porta**.
- **Faixas privadas (RFC 1918):** 10.0.0.0/8 · 172.16.0.0/12 · 192.168.0.0/16.

## PARTE B — VPN, Wi-Fi, Língua Portuguesa e RFCs

### 4. VPN e Wi-Fi

- **VPN:** túnel criptografado sobre rede pública. **IPsec** (camada de rede; AH autentica, ESP cifra; modos transporte e túnel). **SSL/TLS VPN** (OpenVPN, por UDP ou TCP). Site-to-site × acesso remoto.
- **Wi-Fi:** WPA2 (AES-CCMP) e **WPA3** (SAE, substitui o PSK); **WEP** é inseguro. 2,4 GHz alcança mais; 5 GHz é mais rápido e tem mais canais.

### 5. Língua Portuguesa (COREN-PR)

- Leia o **comando** antes do texto: a Quadrix pede reescrita "sem prejuízo da correção e do sentido".
- Substituição de conectivo: veja se **mantém a relação** (causa, concessão, conclusão) e a **regência**.
- Pronome relativo: retome o termo certo; "onde" só para lugar.
- Crase: a + a; antes de palavra masculina, verbo ou pronome que não aceita artigo, **não** há crase.

### 6. Na fonte oficial

- **RFC 1918** ([rfc-editor.org/rfc/rfc1918](https://www.rfc-editor.org/rfc/rfc1918)): reserva as três faixas privadas acima, que não são roteadas na internet.
- **RFC 8200** ([rfc-editor.org/rfc/rfc8200](https://www.rfc-editor.org/rfc/rfc8200)): especificação do IPv6; endereços de 128 bits e cabeçalho com extensões. **RFC 4291** (arquitetura de endereçamento IPv6): não há broadcast; a função é feita por multicast.
- **RFC 2131** ([rfc-editor.org/rfc/rfc2131](https://www.rfc-editor.org/rfc/rfc2131)): DHCP, com as mensagens DHCPDISCOVER, DHCPOFFER, DHCPREQUEST e DHCPACK.
- **RFC 9293** ([rfc-editor.org/rfc/rfc9293](https://www.rfc-editor.org/rfc/rfc9293)): especificação atual do TCP (substituiu a RFC 793 em 2022), com o three-way handshake.
- **RFC 1034/1035**: DNS. **IEEE 802.1Q**: VLAN. **Wi-Fi Alliance**: WPA3 com SAE.
