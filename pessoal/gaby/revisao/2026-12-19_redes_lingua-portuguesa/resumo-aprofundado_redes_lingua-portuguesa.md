# Resumo aprofundado — 19/12 · Redes de computadores (OSI, TCP/IP, IPv6, DNS, DHCP, VLAN, NAT, VPN, Wi-Fi) + Língua Portuguesa

> **Prova:** P3 (redes, bloco comum aos cargos de TI) e P1 (Língua Portuguesa).
> **Fontes oficiais usadas:** ISO/IEC 7498-1 (modelo OSI); RFC 9293 (TCP), RFC 768 (UDP), RFC 791 (IPv4), RFC 8200 e RFC 4291 (IPv6), RFC 1918 (faixas privadas), RFC 2131 (DHCP), RFC 1034/1035 (DNS), RFC 4301 a 4303 (IPsec); IEEE 802.1Q (VLAN), IEEE 802.11 (Wi-Fi), Wi-Fi Alliance (WPA3). Todas as RFCs em [rfc-editor.org](https://www.rfc-editor.org).
> **Língua Portuguesa:** o conteúdo de gramática está no resumo de **16/12**; aqui ficam só as dicas específicas do COREN-PR.

## 1. Modelo OSI × TCP/IP

| # | Camada OSI | Função | Unidade | Exemplos | Equipamento |
|---|---|---|---|---|---|
| 7 | Aplicação | serviço ao usuário | dados | HTTP, DNS, DHCP, SMTP, FTP, SSH | — |
| 6 | Apresentação | formato, codificação, criptografia, compressão | dados | TLS (didaticamente), JPEG, ASCII | — |
| 5 | Sessão | abre, mantém e encerra diálogos | dados | RPC, NetBIOS | — |
| 4 | Transporte | comunicação **fim a fim**, **portas**, controle de fluxo | **segmento** (TCP) / datagrama (UDP) | TCP, UDP | — |
| 3 | Rede | **endereçamento lógico** e **roteamento** | **pacote** | IP, ICMP, IPsec | **roteador**, switch L3 |
| 2 | Enlace | **quadro**, endereço **MAC**, detecção de erros | **quadro** | Ethernet, 802.11, ARP (entre 2 e 3), PPP | **switch**, bridge |
| 1 | Física | bits no meio | **bit** | cabos, fibra, rádio | **hub**, repetidor |

- **TCP/IP** tem 4 camadas: **aplicação** (OSI 5–7) · **transporte** · **internet** · **acesso à rede** (OSI 1–2).
- **Encapsulamento:** cada camada acrescenta seu cabeçalho ao descer; o receptor retira ao subir.

## 2. TCP × UDP

| | **TCP** (RFC 9293) | **UDP** (RFC 768) |
|---|---|---|
| Conexão | **orientado a conexão**: *three-way handshake* **SYN → SYN-ACK → ACK** | **sem conexão** |
| Confiabilidade | confirmação (ACK), retransmissão, **ordenação**, controle de fluxo (janela) e de congestionamento | **sem garantia** de entrega ou ordem |
| Cabeçalho | 20 bytes (mínimo) | **8 bytes** |
| Uso | web, e-mail, transferência de arquivos, SSH | DNS (consultas), DHCP, VoIP, streaming, SNMP |

- **Encerramento do TCP:** **FIN → ACK**, de cada lado (quatro segmentos, em geral). **RST** aborta a conexão.

## 3. IPv4, IPv6 e endereços especiais

- **IPv4:** 32 bits; sub-redes e faixas privadas no resumo de **01/12**.
- **IPv6** (RFC 8200 e 4291): **128 bits**, em hexadecimal, 8 grupos de 16 bits; zeros à esquerda podem ser omitidos e **um** bloco de zeros seguidos vira **"::"** (só uma vez).
- **Sem broadcast:** usa **multicast** e **anycast** (além de unicast).
- **Cabeçalho base fixo de 40 bytes**, com cabeçalhos de **extensão**; **sem checksum** no cabeçalho; **fragmentação só na origem** (roteadores não fragmentam).
- **NDP** (descoberta de vizinhos, sobre ICMPv6) substitui o **ARP**.
- **Autoconfiguração** sem estado (**SLAAC**) ou com DHCPv6.
- Tipos de endereço: **global unicast** (2000::/3), **link-local** (**fe80::/10**), **unique local** (fc00::/7, equivalente às privadas), **loopback ::1**, **multicast ff00::/8**.

## 4. DNS e DHCP

- **DNS:** nome → IP; **UDP 53** nas consultas e **TCP 53** em transferências de zona. Registros e segurança no resumo de **13/12**.
- **DHCP** (RFC 2131): distribui **IP, máscara, gateway e DNS**. **DORA**: **D**iscover (broadcast do cliente) → **O**ffer → **R**equest → **A**ck. **UDP 67** servidor, **68** cliente. Em outra sub-rede, precisa de **agente de retransmissão** (*DHCP relay*, *ip helper*).
- Se o DHCP falhar, o Windows assume um endereço **APIPA** (169.254.0.0/16).

## 5. VLAN e NAT

- **VLAN** (IEEE **802.1Q**): divide um switch em redes **lógicas** separadas; cada VLAN é um **domínio de broadcast**. Benefícios: segmentação, segurança, organização.
- **Porta de acesso** pertence a uma VLAN; **porta tronco** (*trunk*) leva várias VLANs com **tag** de 4 bytes (ID de 12 bits: até 4.094 VLANs úteis). **VLAN nativa** trafega **sem tag** no tronco.
- **Entre VLANs, só com roteamento** (roteador ou **switch de camada 3**).
- **NAT:** traduz endereços **privados** para **públicos**. **PAT / NAT overload:** muitos privados em **um** público, diferenciados pela **porta**. **NAT estático:** um para um (para publicar um servidor).
- O NAT **economiza IPv4** e esconde a rede interna, mas **não é firewall**.

## 6. VPN

- **VPN:** túnel **cifrado** sobre rede pública. **Site a site** (liga redes) × **acesso remoto** (liga um usuário).
- **IPsec** (camada de **rede**, RFC 4301): **AH** autentica e garante **integridade** (sem cifrar); **ESP** **cifra** e pode autenticar. **Modo transporte** protege só a carga útil (fim a fim); **modo túnel** encapsula o pacote inteiro (entre gateways). **IKE** negocia as chaves.
- **SSL/TLS VPN:** **OpenVPN** (por UDP ou TCP), VPN pelo navegador. **WireGuard:** moderno, leve, sobre UDP.

## 7. Redes sem fio (IEEE 802.11)

| Padrão | Nome comercial | Faixas |
|---|---|---|
| 802.11n | Wi-Fi 4 | 2,4 e 5 GHz |
| 802.11ac | Wi-Fi 5 | 5 GHz |
| 802.11ax | Wi-Fi 6 / 6E | 2,4, 5 e (6E) 6 GHz |
| 802.11be | Wi-Fi 7 | 2,4, 5 e 6 GHz |

- **2,4 GHz:** **alcance maior**, atravessa melhor paredes, **menos canais** e mais interferência. **5 GHz:** **mais velocidade** e mais canais, alcance menor.
- **Segurança:** **WEP** é **inseguro**; **WPA2** usa **AES-CCMP**; **WPA3** substitui a chave pré-compartilhada (PSK) por **SAE**, mais resistente a ataque de dicionário. **Enterprise** autentica cada usuário por **802.1X/RADIUS**.
- **CSMA/CA** (evita colisões) no Wi-Fi × **CSMA/CD** (detecta) na Ethernet antiga.

## 8. Língua Portuguesa: o que o COREN-PR cobrou

- Textos de **saúde e sociedade**, com itens de **compreensão**, **reescrita** e **gramática no texto**.
- Erros frequentes: aceitar reescrita que **muda o sentido**; aceitar "**onde**" para algo que não é lugar; trocar **conectivo** por outro de relação diferente; tirar a vírgula de oração **explicativa**.
- Revise o resumo de 16/12 (concordância, crase, pontuação, redação oficial).

## 9. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| o switch atua na camada 3 | switch comum é **camada 2**; roteador, **3** |
| o UDP garante a entrega ordenada | isso é o **TCP** |
| o IPv6 usa broadcast para descobrir vizinhos | **não tem broadcast**; usa **multicast** (NDP) |
| roteadores fragmentam pacotes IPv6 | só a **origem** fragmenta |
| o cliente DHCP usa a porta 67 | servidor **67**, cliente **68** |
| hosts em VLANs diferentes se falam sem roteamento | precisa de **roteador ou switch L3** |
| 172.32.0.1 é endereço privado | a faixa vai de **172.16 a 172.31** |
| no IPsec, o AH cifra o pacote | **AH autentica**; **ESP cifra** |
| o WPA3 mantém o PSK | troca por **SAE** |
| 2,4 GHz é mais rápida que 5 GHz | **5 GHz** é mais rápida; 2,4 alcança mais |

## 10. Quadro de memorização

- **F-E-R-T-S-A-A** (física, enlace, rede, transporte, sessão, apresentação, aplicação): **hub 1 · switch 2 · roteador 3**.
- **TCP:** SYN, SYN-ACK, ACK · **UDP:** 8 bytes, sem garantia.
- **IPv6:** 128 bits · "::" uma vez · sem broadcast · fe80 link-local · ::1 loopback.
- **DORA, 67/68, relay.** **VLAN = domínio de broadcast; entre VLANs, rota.**
- **PAT: muitos para um, pela porta.** **AH autentica, ESP cifra; túnel × transporte.**
- **WEP não · WPA2 AES · WPA3 SAE.**

## Fontes

- RFC 9293 (TCP), 768 (UDP), 791 (IPv4), 8200 e 4291 (IPv6), 1918, 2131 (DHCP), 4301–4303 (IPsec): <https://www.rfc-editor.org>
- IEEE 802.1Q e IEEE 802.11: <https://standards.ieee.org>
- Wi-Fi Alliance, *WPA3 Specification*: <https://www.wi-fi.org/discover-wi-fi/security>
- ISO/IEC 7498-1 (modelo de referência OSI).
