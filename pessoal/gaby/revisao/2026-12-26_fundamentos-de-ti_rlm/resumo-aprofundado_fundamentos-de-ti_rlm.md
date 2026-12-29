# Resumo aprofundado — 26/12 · Fundamentos de TI (arquitetura, hardware, sistemas operacionais, Windows e Linux, internet, nuvem) + Raciocínio lógico-matemático

> **Prova:** P3 (bloco 1, fundamentos de TI) e P1 (raciocínio lógico-matemático).
> **Fontes:** Andrew S. Tanenbaum, *Organização estruturada de computadores* e *Sistemas operacionais modernos*; William Stallings, *Arquitetura e organização de computadores*; Linux man-pages ([man7.org](https://man7.org/linux/man-pages/)); Microsoft Learn (Windows); NIST SP 800-145 ([csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/145/final)); ITU-T Y.2060 (IoT); gabaritos definitivos da Quadrix.

## 1. Sistemas de numeração

| Decimal | Binário | Hexadecimal |
|---|---|---|
| 10 | 1010 | A |
| 15 | 1111 | F |
| 16 | 1 0000 | 10 |
| 255 | 1111 1111 | FF |

- **Binário → decimal:** some as potências de 2 das posições com 1 (10001101 = 128 + 8 + 4 + 1 = 141).
- **Decimal → binário:** divisões sucessivas por 2, lendo os restos de baixo para cima.
- **Hexadecimal:** cada dígito = 4 bits (FF = 1111 1111). Usado em endereços MAC e IPv6.
- **Soma binária:** 1 + 1 = 10; 1 + 1 + 1 = 11.
- **Unidades:** bit · byte = 8 bits · KB, MB, GB, TB. **Complemento de dois** representa negativos (inverta os bits e some 1).

## 2. Arquitetura de computadores

- **Modelo de von Neumann:** CPU (unidade de controle + ULA + registradores), memória que guarda **dados e instruções**, entrada e saída, ligados por **barramentos** (dados, endereços e controle).
- **Ciclo de instrução:** busca → decodificação → execução (→ escrita do resultado). **Pipeline** sobrepõe as etapas de instruções diferentes.
- **Hierarquia de memória:**

| Nível | Tamanho | Velocidade | Volátil |
|---|---|---|---|
| Registradores | bytes | a mais rápida | sim |
| Cache L1 (por núcleo) | dezenas de KB | muito rápida | sim |
| Cache L2 / L3 (L3 compartilhada) | MB | rápida | sim |
| RAM | GB | média | sim |
| SSD / HD | TB | lenta | **não** |

- **Cache** explora a **localidade** (temporal: o que foi usado será usado de novo; espacial: o vizinho também). **Acerto** (*hit*) × **falha** (*miss*). Guarda **cópias**: não aumenta a RAM.
- **ROM / firmware** (BIOS, **UEFI**) inicializa a máquina.

| **RISC** | **CISC** |
|---|---|
| conjunto **reduzido** de instruções simples | conjunto **complexo**, instruções multifuncionais |
| tamanho **fixo**, uma por ciclo | tamanho **variável**, vários ciclos |
| muitos registradores; só *load/store* acessa a memória | instruções acessam a memória diretamente |
| ARM, RISC-V | x86 (Intel, AMD) |

**Os dois usam pipeline.** Processadores x86 atuais traduzem instruções CISC em micro-operações internas parecidas com RISC.

- **Multinúcleo** (vários núcleos no chip) · **hyper-threading** (duas threads por núcleo) · **GPU** (milhares de núcleos simples, paralelismo).
- **Barramentos:** **síncrono** (clock comum) × **assíncrono** (**handshaking**). **PCIe:** serial, ponto a ponto, em pistas (x1, x4, x16): placas de vídeo, **SSD NVMe**, placas de rede. **USB:** periféricos, *hot-plug*. **SATA:** discos.
- **Armazenamento:** **HD** (pratos magnéticos, partes móveis) × **SSD** (memória **flash**, sem partes móveis, muito mais rápido; NVMe pelo PCIe).
- **E/S:** **polling** (a CPU pergunta) × **interrupção** (o dispositivo avisa) × **DMA** (o dispositivo transfere direto para a memória, sem ocupar a CPU).

## 3. Sistemas operacionais

- **Funções:** gerenciar processos, memória, arquivos, E/S e segurança; oferecer interface (chamadas de sistema) aos programas.
- **Modo usuário × modo kernel:** o código do usuário não acessa o hardware diretamente; pede ao kernel por **chamadas de sistema** (*fork, exec, open, read, write*).
- **Kernel monolítico** (Linux: tudo no kernel, com módulos) × **micronúcleo** (o mínimo no kernel) × **híbrido** (Windows NT).

**Processos e threads**

- **Estados:** novo → pronto → executando → bloqueado (esperando E/S) → pronto … → terminado.
- **Processo:** espaço de endereçamento **próprio**. **Thread:** compartilha código, dados globais e arquivos com as outras threads do processo; tem **pilha, registradores e contador de programa** próprios. Criar thread é mais barato que criar processo.
- **Escalonadores:** longo prazo (quem entra na memória) · **curto prazo** (quem usa a CPU agora, da fila de prontos) · médio prazo (suspende e retoma, *swapping*).
- **Algoritmos:** FIFO, SJF (menor job primeiro), **Round Robin** (fatia de tempo, *quantum*), por prioridade. **Preemptivo** (o SO tira a CPU) × não preemptivo.
- **Deadlock:** quatro condições simultâneas (exclusão mútua, posse e espera, não preempção, espera circular).

**Memória**

- **Memória virtual:** cada processo vê um espaço de endereços próprio; a **MMU** traduz endereços lógicos em físicos usando a **tabela de páginas**, que fica na **RAM**; o **TLB** guarda as traduções recentes.
- **Paginação** (blocos de tamanho fixo) e **falta de página** (a página está no disco e é trazida). **Swap:** área em disco para páginas. *Thrashing:* o sistema passa mais tempo trocando páginas que executando.

**Arquivos**

- **Linux:** ext4 (com *journaling*), XFS, Btrfs. **Windows:** NTFS (permissões, *journaling*), FAT32 e exFAT (pendrives). **Partição** (MBR até 2 TB e 4 primárias; **GPT**, discos grandes, com UEFI) e **formatação** (cria o sistema de arquivos).

## 4. Linux e Windows na prática

| Comando Linux | Faz |
|---|---|
| `ls`, `cd`, `pwd`, `mkdir`, `rm`, `cp`, `mv` | arquivos e diretórios |
| `cat` / `tac` | mostra o arquivo / mostra de trás para frente |
| `head -n 20` / `tail -n 20` / `tail -f` | primeiras linhas / últimas / acompanha o log |
| `touch` | cria arquivo vazio ou atualiza a data |
| `grep` | procura texto |
| `sed` | edita fluxo de texto (substituições) |
| `chmod` / `chown` | permissões / dono (dono só o **root** muda) |
| `ps`, `top`, `kill` | processos |
| `df` / `du` | espaço em disco / tamanho de diretórios |
| `crontab -e` | agenda: `min hora dia mês dia-semana comando` |
| `tar -czf` / `tar -xzf` | cria / extrai arquivo compactado |

- **Tudo é arquivo:** dispositivos em `/dev`, informações do kernel em `/proc`.
- **Windows:** PowerShell e cmd; **Gerenciador de Tarefas**; **Agendador de Tarefas** (equivalente ao cron); **Visualizador de Eventos** (logs); **Registro** (configurações); **NTFS** com permissões herdadas; contas e grupos locais ou do **Active Directory** (resumo de 17/12).
- **macOS:** baseado em Unix; o Terminal usa **zsh** (antes bash), não o cmd do Windows.

## 5. Internet, intranet e nuvem

- **Internet:** rede pública mundial. **Intranet:** rede **privada** da organização, com as mesmas tecnologias (HTTP, navegador), para uso interno. **Extranet:** parte da intranet aberta a parceiros externos autorizados.
- **Nuvem (NIST SP 800-145):** 5 características (autoatendimento **sob demanda**, **amplo acesso** à rede, **agrupamento** de recursos multi-inquilino, **elasticidade** rápida, serviço **medido**); 3 modelos de serviço (IaaS, PaaS, SaaS); 4 de implantação (pública, privada, comunitária, híbrida).

| Modelo | O cliente gerencia | Exemplos |
|---|---|---|
| IaaS | SO, middleware, aplicações, dados | Amazon EC2, máquinas virtuais do Azure |
| PaaS | aplicações e dados | Azure App Service, Google App Engine |
| SaaS | uso e configurações | Microsoft 365, Google Workspace |

- **Virtualização:** hipervisor **tipo 1** (bare metal: VMware ESXi, Microsoft Hyper-V, KVM) × **tipo 2** (sobre um SO: VirtualBox, VMware Workstation). **Contêiner** compartilha o kernel do host.
- **IoT:** objetos com sensores e atuadores conectados que coletam e trocam dados (saúde, indústria, agricultura, cidades); preocupações: segurança, atualização, privacidade.
- **Edge computing:** processa perto da fonte dos dados, reduzindo latência.

## 6. Raciocínio lógico-matemático: métodos e exemplos resolvidos

**Conjuntos.** n(A ∪ B ∪ C) = n(A) + n(B) + n(C) − n(A∩B) − n(A∩C) − n(B∩C) + n(A∩B∩C).
*Exemplo (CREF-11):* 420 = 189 + 231 + 98 − S → S = 98; razão 4:2:1 → 56, 28 e 14; só inovação = 98 − 28 − 14 = 56.

**Sistemas de equações.** Acertos + erros = 42; 5a − 3e = 106 → a = 29, e = 13.

**Razão e proporção.** Litros = distância ÷ rendimento; empate de custos = custo ÷ litros do outro combustível. **Regra de três** direta e inversa.

**Porcentagem.** Aumento de x% = × (1 + x/100); desconto = × (1 − x/100); aumentos sucessivos **multiplicam** (+10% e +10% = +21%).

**Contagem.**

| Situação | Fórmula | Exemplo |
|---|---|---|
| Etapas independentes | **multiplica** | 3 dados de 6 faces = 216 |
| Ordenar n objetos | **n!** | 8 jogos = 40.320 |
| Escolher p de n, **ordem importa** (arranjo) | n! ÷ (n − p)! | presidente e vice entre 10 = 90 |
| Escolher p de n, **ordem não importa** (combinação) | n! ÷ [p!(n − p)!] | 3 tochas entre 6 = 20 |
| Cada item com 2 estados | 2ⁿ | 6 tochas = 64 |
| Soluções inteiras ≥ 0 de x₁ + … + xₖ = n | C(n + k − 1, k − 1) | a + b + c = 3 → C(5, 2) = 10 |

**Probabilidade.**

- P = favoráveis ÷ possíveis. **Complementar:** P(não A) = 1 − P(A). "**Pelo menos um**" = 1 − P(nenhum).
- **União:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B) (no exemplo dos jogos: 1/8 + 1/8 − 1/56 = 13/56).
- **Sem reposição:** o total diminui (segunda tentativa: 1/9).
- **Independentes:** multiplica. **Condicional:** P(A | B) = P(A ∩ B) ÷ P(B).
- **Atenção aos limites:** "superior a 70%" não inclui 70%.

## 7. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| a cache é armazenamento externo que aumenta a RAM | memória interna rápida, guarda **cópias** |
| RISC não usa pipeline | usa |
| CISC não executa várias operações num comando | é justamente o que ele faz |
| HD usa flash | HD é **magnético**; SSD é flash |
| threads copiam o espaço de endereçamento | **compartilham** |
| a tabela de páginas fica nos registradores | na **RAM** (TLB é a cache) |
| quem tem escrita pode mudar o dono | só o **root** |
| no Linux é proibido associar dispositivos a /dev | dispositivos **são** arquivos em /dev |
| tac altera a data | **touch** altera; tac inverte a ordem das linhas |
| PaaS é só infraestrutura | isso é **IaaS** |
| no SaaS o cliente atualiza | o **provedor** atualiza |
| 3 dados de 0 a 5 = 125 resultados | **216** |
| pelo menos uma de 6 tochas = 61 | **63** |

## 8. Quadro de memorização

- **L1 < L2 < L3 < RAM < disco** em tamanho; o contrário em velocidade.
- **RISC simples e fixo; CISC complexo e variável; pipeline nos dois.**
- **Síncrono = clock; assíncrono = handshaking.** **Polling pergunta; interrupção avisa; DMA transfere sozinho.**
- **Thread divide a casa; processo tem casa própria.** **Tabela de páginas na RAM; TLB é atalho.**
- **head primeiras · tail últimas · tac ao contrário · touch data · chown só root · cron = min hora dia mês semana.**
- **IaaS: SO é seu · PaaS: app é seu · SaaS: só o uso.**
- **Ordem importa → arranjo; não importa → combinação; 2 estados → 2ⁿ; união → tira a interseção.**

## Fontes

- Tanenbaum, A. S. *Organização estruturada de computadores*; *Sistemas operacionais modernos*.
- Stallings, W. *Arquitetura e organização de computadores*.
- Linux man-pages: <https://man7.org/linux/man-pages/>
- Microsoft Learn, documentação do Windows: <https://learn.microsoft.com/windows/>
- NIST SP 800-145, *The NIST Definition of Cloud Computing*: <https://csrc.nist.gov/pubs/sp/800/145/final>
- ITU-T Y.2060, *Overview of the Internet of Things*.
- Instituto Quadrix, gabaritos definitivos (CREF-11 2026, CREFITO-17 2026, CRF-PR 2025, CRO-SP 2025, COFFITO 2023, CFN 2024, COREN-PR 2024, CRP-SP 2025).
