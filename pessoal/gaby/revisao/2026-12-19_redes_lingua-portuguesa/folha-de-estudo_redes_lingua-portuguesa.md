# Revisão — 19/12/2026 (sábado) — Redes de computadores + Língua Portuguesa

**Tags:** `esp.tic.redes` · `basicos.lp`  
**PDF:** `pessoal/gaby/revisao/2026-12-19_redes_lingua-portuguesa/folha-de-estudo_redes_lingua-portuguesa.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_redes_lingua-portuguesa.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-19_redes_lingua-portuguesa.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-19_redes_lingua-portuguesa_anki.tsv` (Anki/Quizlet) e `2026-12-19_redes_lingua-portuguesa_notebooklm.md`  
**Caderno C/E (39 itens, 39 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-19_redes_lingua-portuguesa/` · [abrir](https://claude.ai/artifact/6BVeZQ8NwGm4GCmsJNc47N)  
**Fonte oficial:** RFC 1918, 2131, 4291, 8200 e 9293; IEEE 802.1Q; Wi-Fi Alliance.



## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki (cartões de 18/12) |
| 0:15–1:00 | Ler as seções 1 a 6 |
| 1:00–2:15 | Caderno: núcleos R1 (OSI) e R2 (TCP, IPv6, DNS, DHCP) |
| 2:15–2:30 | Pausa |
| 2:30–3:30 | Caderno: núcleos R3 (VLAN, NAT) e R4 (VPN, Wi-Fi) |
| 3:30–4:15 | Caderno: LP1 e LP2 (COREN-PR) |
| 4:15–5:00 | "Teste-se" · gabarito · erros · baixar o resultado · flashcards |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 1 a 3 · núcleos R1 e R3 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "Redes + LP — 19/12", adicione a fonte `2026-12-19_redes_lingua-portuguesa.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 19/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_redes_lingua-portuguesa.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 19/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 19/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-19_redes_lingua-portuguesa_anki.tsv` · NotebookLM: fonte `2026-12-19_redes_lingua-portuguesa_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** redes caem em todas as provas de TI da Quadrix, e a LP do COREN-PR é a prova mais próxima da sua (mesmo tipo de texto e de comando). São **39 itens reais**.

## 1. Modelo OSI e TCP/IP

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

## 2. IPv6, DNS e DHCP

- **IPv6:** 128 bits, hexadecimal; **sem broadcast** (usa multicast e anycast); **sem NAT** como regra; cabeçalho base fixo de 40 bytes; fragmentação só na origem.
- **DNS:** nomes → IP; UDP/TCP 53. Registros: A (IPv4), AAAA (IPv6), MX (e-mail), CNAME (apelido), PTR (reverso), NS.
- **DHCP:** distribui IP, máscara, gateway e DNS. DORA: Discover, Offer, Request, Ack. UDP 67 (servidor) e 68 (cliente).

## 3. VLAN e NAT

- **VLAN** (802.1Q): divide um switch em redes lógicas separadas (**domínios de broadcast**). Entre VLANs, só com **roteamento** (roteador ou switch L3). **Trunk** leva várias VLANs com *tag*.
- **NAT:** traduz IPs privados para o público. **PAT/NAT overload:** muitos privados num público, diferenciados pela **porta**.
- **Faixas privadas (RFC 1918):** 10.0.0.0/8 · 172.16.0.0/12 · 192.168.0.0/16.

## 4. VPN e Wi-Fi

- **VPN:** túnel criptografado sobre rede pública. **IPsec** (camada de rede; AH autentica, ESP cifra; modos transporte e túnel). **SSL/TLS VPN** (OpenVPN, por UDP ou TCP). Site-to-site × acesso remoto.
- **Wi-Fi:** WPA2 (AES-CCMP) e **WPA3** (SAE, substitui o PSK); **WEP** é inseguro. 2,4 GHz alcança mais; 5 GHz é mais rápido e tem mais canais.

## 5. Língua Portuguesa (COREN-PR)

- Leia o **comando** antes do texto: a Quadrix pede reescrita "sem prejuízo da correção e do sentido".
- Substituição de conectivo: veja se **mantém a relação** (causa, concessão, conclusão) e a **regência**.
- Pronome relativo: retome o termo certo; "onde" só para lugar.
- Crase: a + a; antes de palavra masculina, verbo ou pronome que não aceita artigo, **não** há crase.

## 6. Na fonte oficial

- **RFC 1918** ([rfc-editor.org/rfc/rfc1918](https://www.rfc-editor.org/rfc/rfc1918)): reserva as três faixas privadas acima, que não são roteadas na internet.
- **RFC 8200** ([rfc-editor.org/rfc/rfc8200](https://www.rfc-editor.org/rfc/rfc8200)): especificação do IPv6; endereços de 128 bits e cabeçalho com extensões. **RFC 4291** (arquitetura de endereçamento IPv6): não há broadcast; a função é feita por multicast.
- **RFC 2131** ([rfc-editor.org/rfc/rfc2131](https://www.rfc-editor.org/rfc/rfc2131)): DHCP, com as mensagens DHCPDISCOVER, DHCPOFFER, DHCPREQUEST e DHCPACK.
- **RFC 9293** ([rfc-editor.org/rfc/rfc9293](https://www.rfc-editor.org/rfc/rfc9293)): especificação atual do TCP (substituiu a RFC 793 em 2022), com o three-way handshake.
- **RFC 1034/1035**: DNS. **IEEE 802.1Q**: VLAN. **Wi-Fi Alliance**: WPA3 com SAE.

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | O roteador atua na camada 3 do modelo OSI. |
| 2 | O UDP garante a entrega ordenada dos segmentos. |
| 3 | O IPv6 usa broadcast para descobrir vizinhos. |
| 4 | O registro AAAA mapeia nome para endereço IPv6. |
| 5 | O cliente DHCP usa a porta UDP 67. |
| 6 | Máquinas em VLANs diferentes se comunicam sem roteamento. |
| 7 | 172.20.10.5 pertence a uma faixa privada. |
| 8 | No IPsec, o AH cifra o conteúdo do pacote. |
| 9 | O WPA3 usa SAE no lugar do PSK. |
| 10 | A rede de 2,4 GHz é mais rápida e tem mais canais que a de 5 GHz. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| | | | |

## Amanhã

**20/12 (domingo):** Segurança da informação (CIDA, criptografia e ICP-Brasil, ataques, MFA, normas ISO e NIST).
