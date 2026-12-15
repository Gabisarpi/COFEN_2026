# Padrão de resposta + espelho de correção — Discursiva de 13/12/2026 (DNS, CFN 2024)

> **Só abra depois de entregar o texto.** Este arquivo é o "gabarito" da discursiva.

## Como a Quadrix corrige

| Critério | O que vale | Faixa |
|---|---|---|
| **CAC** — conteúdo (apresentação e conteúdo) | Cada aspecto pedido (a, b, c) | 0 a 3 |
| **OT** — organização do texto | Introdução, desenvolvimento por aspecto, conclusão; coesão entre parágrafos | 0 a 3 |
| **DLP** — domínio da língua | Ortografia, acentuação, concordância, regência, pontuação | 0 a 3 |

**Nota = [(CAC × 7) + (OT × 1,5) + (DLP × 1,5)] ÷ 3**, de 0 a 10. Mínimo para aprovação: **5,00**. O conteúdo pesa 7 de 10: errar ou pular um aspecto custa caro.

## Espelho do conteúdo (o que cada aspecto precisa ter para pontuar)

| Aspecto | Para pontuar, o texto deve dizer… | Pontos de CAC |
|---|---|---|
| **a) Funcionamento** | DNS é hierárquico e distribuído; traduz nome legível em endereço IP; o cliente pergunta ao servidor **recursivo**, que consulta outros servidores (raiz → TLD → autoritativo) e devolve o IP; o navegador então se conecta ao servidor. | 1,0 |
| **b) Tipos de servidor** | **Recursivo** (resolver): intermediário, faz as consultas em nome do cliente. **Autoritativo**: tem os registros definitivos do domínio (A, MX, CNAME) e dá a resposta final. **Raiz**: topo da hierarquia, não tem os registros, encaminha para os TLDs; 13 conjuntos no mundo. | 1,0 |
| **c) Segurança** | **Duas** vulnerabilidades (ex.: **envenenamento de cache / DNS spoofing** e **DDoS** contra servidores DNS) **e** mitigação para cada uma (ex.: **DNSSEC**; redundância, distribuição geográfica, CDN/anycast, limitação de taxa). | 1,0 |

Faltou uma das duas vulnerabilidades ou a mitigação? O aspecto c) pontua parcialmente.

## Padrão definitivo de resposta da Quadrix (CFN 2024)

Quanto ao o funcionamento básico do DNS, destacando o processo de resolução de nomes de domínio e as interações entre cliente e servidor DNS, é preciso mencionar, pelo menos, o seguinte: o DNS funciona como um sistema hierárquico e distribuído que mapeia nomes de domínio legíveis por humanos, como www.exemplo.com, para endereços IP numéricos, como 192.168.1.1. Quando um usuário insere um nome de domínio em seu navegador, uma consulta DNS é iniciada. O cliente (dispositivo do usuário) envia essa solicitação para um servidor DNS recursivo. Esse servidor consulta outros servidores DNS para resolver o nome de domínio e retorna o endereço IP correspondente ao cliente. O processo envolve várias etapas, que podem incluir consultas a servidores de domínio raiz, servidores TLD (Top-Level Domain) e servidores autoritativos, até que o nome seja resolvido. Após o processo, o endereço IP retornado permite que o navegador se conecte ao servidor da web correspondente.

Em relação à diferença dos principais tipos de servidores DNS, espera-se que o candidato mencione o servidor DNS Recursivo – também conhecido como "resolver". Esse servidor atua como intermediário entre o cliente e outros servidores DNS. Ele realiza a maior parte do trabalho de busca por informações, realizando consultas em nome do cliente até encontrar a resposta correta (ou uma mensagem de erro, caso o domínio não exista). Servidor DNS Autoritativo: esse servidor contém as informações definitivas sobre um domínio específico, incluindo os registros DNS (por exemplo, A, MX e CNAME). Ele é responsável por fornecer a resposta final para consultas

relacionadas a um domínio específico. Servidor DNS Raiz: o servidor DNS raiz é o ponto inicial do sistema hierárquico do DNS. Ele não contém registros DNS diretamente, mas redireciona a consulta para os servidores TLD, que, posteriormente, encaminham para servidores autoritativos. Existem 13 conjuntos de servidores raiz distribuídos globalmente.

Com relação aos desafios de segurança enfrentados pelo DNS, o texto deve mencionar, pelo menos, que o DNS enfrenta diversos desafios de segurança, com destaque para as vulnerabilidades que podem ser exploradas por atacantes. Duas das principais ameaças são: 1 - DNS Spoofing (ou Cache Poisoning), vulnerabilidade na qual um invasor insere informações falsas em um cache DNS, fazendo com que futuras consultas retornem endereços IP incorretos. Com isso, os usuários podem ser redirecionados para sites falsos ou maliciosos sem perceber. Uma estratégia eficaz é implementar DNSSEC (Domain Name System Security Extensions), que adiciona autenticação criptográfica às respostas DNS, garantindo que as consultas não sejam adulteradas; e 2 - Ataques DDoS (Distributed Denial of Service) em servidores DNS, nos quais servidores DNS são sobrecarregados com uma quantidade massiva de consultas simultâneas, o que pode derrubá-los e deixar os serviços indisponíveis. Para mitigar esse risco, é recomendado o uso de arquiteturas de alta disponibilidade, como a distribuição de servidores DNS em diferentes geografias e o uso de redes de entrega de conteúdo (CDNs) para absorver o tráfego excessivo.

Brasília/DF, 21 de janeiro de 2025. INSTITUTO QUADRIX
