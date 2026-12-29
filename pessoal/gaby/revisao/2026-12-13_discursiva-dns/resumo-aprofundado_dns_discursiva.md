# Resumo aprofundado — 13/12 · DNS + como escrever a discursiva da Quadrix

> **Prova:** P3 (redes e segurança) e **discursiva** (20 a 30 linhas, 10 pontos).
> **Fontes oficiais usadas:** RFC 1034 e RFC 1035 (DNS); RFC 4033 a 4035 (DNSSEC); RFC 7858 (DNS sobre TLS) e RFC 8484 (DNS sobre HTTPS); IANA, *Root Servers* ([iana.org](https://www.iana.org/domains/root/servers)); CERT.br, recomendações sobre servidores DNS recursivos abertos; edital do concurso (critérios da discursiva); padrão definitivo de resposta da Quadrix (CFN 2024).

## 1. Por que este assunto cai

DNS é base de toda a infraestrutura e foi o tema de uma discursiva real da Quadrix (CFN 2024, cargo 407 de suporte). Na objetiva, cai em redes (portas, registros) e em segurança (envenenamento de cache, DNSSEC).

## 2. Como o DNS funciona

- O DNS (*Domain Name System*) é um banco de dados **hierárquico e distribuído** que traduz **nomes** (www.cofen.gov.br) em **endereços IP** e outras informações (RFC 1034 e 1035).
- **Hierarquia:** **raiz** (".") → **domínios de topo** (TLD: .br, .com, .org) → domínios de segundo nível (gov.br) → subdomínios (cofen.gov.br) → hosts (www).
- **Zona:** parte do espaço de nomes sob responsabilidade de um conjunto de servidores autoritativos.

### Resolução de um nome, passo a passo

1. O navegador pede o IP de www.cofen.gov.br ao **resolvedor** do sistema (*stub resolver*), que consulta o **servidor recursivo** configurado (o da rede ou do provedor).
2. Se o recursivo tiver a resposta em **cache** (dentro do **TTL**), responde na hora.
3. Senão, pergunta a um **servidor raiz**, que indica os servidores do **.br**.
4. Os servidores do .br indicam os de **gov.br**, que indicam os **autoritativos** de **cofen.gov.br**.
5. O **autoritativo** devolve o registro A ou AAAA.
6. O recursivo **guarda em cache** e responde ao cliente.

- **Consulta recursiva:** o cliente pede a resposta completa ao recursivo. **Consulta iterativa:** o recursivo pergunta servidor a servidor e recebe **referências** (indicações) até chegar ao autoritativo.

### Tipos de servidor

| Tipo | Papel |
|---|---|
| **Recursivo** (*resolver*) | faz a busca completa em nome do cliente e mantém **cache** |
| **Autoritativo** | tem a resposta **oficial** de uma zona; pode ser **primário** (onde a zona é editada) ou **secundário** (cópia obtida por transferência de zona) |
| **Raiz** | topo da hierarquia; **não** responde o IP final, indica os servidores dos TLDs. Há **13 identidades** de servidores raiz (letras **A a M**), operadas por 12 organizações, com mais de mil instâncias espalhadas pelo mundo por **anycast** |
| **TLD** | responde pelos domínios de topo (.br é administrado pelo **NIC.br/Registro.br**) |

### Registros (*resource records*)

| Registro | Para quê |
|---|---|
| **A** / **AAAA** | nome → IPv4 / IPv6 |
| **CNAME** | apelido para outro nome |
| **MX** | servidor de **e-mail** do domínio (com prioridade) |
| **NS** | servidores **autoritativos** da zona |
| **PTR** | **reverso**: IP → nome |
| **SOA** | início de autoridade: servidor primário, e-mail do responsável, **número de série**, tempos de atualização |
| **TXT** | texto livre; usado em **SPF**, **DKIM** e **DMARC** (segurança de e-mail) |
| **SRV** | localização de serviços (o **Active Directory** depende deles) |

- **Portas:** **UDP 53** para consultas comuns; **TCP 53** para **transferência de zona** (AXFR completa, IXFR incremental) e respostas grandes.

## 3. Segurança do DNS: ataques e mitigação

| Ameaça | O que é | Mitigação |
|---|---|---|
| **Envenenamento de cache** (*cache poisoning*, *DNS spoofing*) | o atacante injeta resposta falsa no cache do recursivo; usuários vão para site falso | **DNSSEC** (assinatura digital das respostas, RFC 4033–4035); portas de origem e IDs de consulta aleatórios; software atualizado |
| **DDoS** contra servidores DNS | excesso de consultas derruba o serviço | redundância geográfica, **anycast**, limitação de taxa (*rate limiting*), serviços de mitigação |
| **Amplificação** (com recursivo aberto) | atacante usa recursivos **abertos** para multiplicar tráfego contra uma vítima | **não deixar recursivo aberto** à internet (recomendação do **CERT.br**); limitar recursão à rede interna |
| **Transferência de zona indevida** | qualquer um copia a zona e mapeia a rede | restringir AXFR aos **secundários autorizados** (ACL, TSIG) |
| **Sequestro de domínio** | alteração do registro no registrador | MFA na conta do registrador, bloqueio de transferência |
| **Tunelamento DNS** | exfiltração de dados dentro de consultas DNS | monitorar volume e padrões de consultas; DNS corporativo obrigatório |
| **Espionagem das consultas** | consultas em texto claro revelam hábitos | **DoT** (DNS sobre TLS, porta **853**, RFC 7858) ou **DoH** (DNS sobre HTTPS, porta **443**, RFC 8484) |

- **DNSSEC garante autenticidade e integridade** da resposta, **não** confidencialidade. Quem cifra a consulta é DoT/DoH.
- **DNS dividido** (*split DNS*): visão interna e visão externa diferentes, para não expor nomes internos.

## 4. Como escrever a discursiva da Quadrix

**Critérios do edital:** nota = **[(CAC × 7) + (OT × 1,5) + (DLP × 1,5)] ÷ 3**, cada critério de 0 a 3. **CAC** = conteúdo e atendimento ao comando; **OT** = organização textual; **DLP** = domínio da língua. O conteúdo vale **70%**. Para aprovação, nota ≥ **5,00**. Texto de **20 a 30 linhas**; o que passar de 30 não é lido.

### Esqueleto que funciona

| Parágrafo | Linhas | Conteúdo |
|---|---|---|
| Introdução | 3–4 | o que é o tema e por que importa, sem copiar o texto motivador |
| Aspecto a) | 6–7 | exatamente o que foi pedido, com o termo técnico certo |
| Aspecto b) | 6–7 | se o enunciado lista itens (recursivo, autoritativo, raiz), fale de **cada um** |
| Aspecto c) | 6–8 | se pede "pelo menos duas", dê **duas**, nomeadas, com **uma mitigação para cada** |
| Conclusão | 2–3 | retome a ideia central, sem informação nova |

**Conectivos:** *Inicialmente · Quanto a · No que se refere a · Além disso · Por outro lado · Diante disso · Portanto.*

### O que tira ponto

- escrever em **tópicos** ou com setas;
- **pular um pedido** ou atender só metade ("duas vulnerabilidades" e citar uma);
- copiar o texto motivador;
- sair dos limites de linhas;
- sigla sem explicação na primeira vez: escreva **DNSSEC (extensões de segurança do DNS)**;
- erros de acentuação, crase, concordância e vírgula (pesam no DLP).

### Frase pronta (adapte)

"O DNS funciona como um sistema hierárquico e distribuído que converte nomes de domínio em endereços IP. Quando o usuário digita um endereço, o cliente consulta um servidor recursivo, que, caso não tenha a resposta em cache, percorre a hierarquia, a partir dos servidores raiz e de domínio de topo, até obter do servidor autoritativo o registro correspondente."

## 5. Como a Quadrix cobra (objetiva)

| A banca escreve | O certo |
|---|---|
| o servidor raiz responde o IP final | **indica** os servidores do TLD |
| o DNS usa apenas UDP | **UDP e TCP** (transferência de zona e respostas grandes) |
| MX aponta o servidor web | aponta o servidor de **e-mail** |
| PTR converte nome em IP | **IP em nome** (reverso) |
| DNSSEC cifra as consultas | **assina** as respostas (autenticidade e integridade) |
| existem 13 servidores raiz físicos | 13 **identidades** (A a M), com centenas de instâncias por anycast |
| servidor recursivo aberto é boa prática | aumenta o risco de **amplificação**; deve ser restrito |

## 6. Quadro de memorização

- **Raiz → TLD → autoritativo**, com o **recursivo** fazendo o caminho e guardando em **cache** pelo TTL.
- **A/AAAA** IP · **CNAME** apelido · **MX** e-mail · **NS** autoritativos · **PTR** reverso · **SOA** autoridade · **TXT** SPF/DKIM/DMARC.
- **53 UDP** consulta · **53 TCP** zona · **853** DoT · **443** DoH.
- **DNSSEC assina, não cifra.**
- Discursiva: **um parágrafo por pedido, com o número exato de exemplos pedidos.**

## Fontes

- RFC 1034 e RFC 1035 (DNS): <https://www.rfc-editor.org/rfc/rfc1034>, <https://www.rfc-editor.org/rfc/rfc1035>
- RFC 4033, 4034 e 4035 (DNSSEC); RFC 7858 (DoT); RFC 8484 (DoH): <https://www.rfc-editor.org>
- IANA, *Root Servers*: <https://www.iana.org/domains/root/servers>
- CERT.br, recomendações para servidores DNS: <https://www.cert.br/docs/>
- Instituto Quadrix, padrão definitivo de resposta da discursiva do CFN 2024 (acervo do repositório).
