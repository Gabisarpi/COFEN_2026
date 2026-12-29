# Resumo aprofundado — 21/12 · Recuperação de dados (recovery) e a discursiva de backup + temas do bloco técnico: nuvem, VDI, QoS e manutenção

> **Prova:** discursiva (tema real do CRQ-RS 2026) e P3 (infraestrutura e redes).
> **Fontes oficiais usadas:** padrão definitivo de resposta da Quadrix, discursiva do CRQ-RS 2026 (acervo do repositório); NIST SP 800-34 Rev. 1 (contingência); NIST SP 800-145, *The NIST Definition of Cloud Computing* ([csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/145/final)); RFC 1633 (IntServ) e RFC 2475 (DiffServ); CERT.br, fascículo Backup; ABNT NBR 5462 (confiabilidade e manutenibilidade: terminologia de manutenção).
> **Ligação:** a base (tipos de backup, 3-2-1, RPO e RTO) está no resumo de **18/12**.

## 1. Recuperação (recovery) passo a passo

Este roteiro segue o padrão de resposta da Quadrix para um incidente com **corrupção de dados** e **falha de armazenamento**:

1. **Conter** o incidente: interromper alterações no ambiente afetado para não propagar a corrupção.
2. **Avaliar** a extensão: quais bases, arquivos e serviços foram atingidos e desde quando.
3. **Escolher o ponto de recuperação íntegro** mais recente (anterior à corrupção).
4. **Restaurar em ambiente controlado** (homologação), não direto em produção: banco de dados, arquivos e dependências.
5. **Aplicar incrementais e logs de transação**, na ordem correta, para reduzir a perda (*point-in-time recovery*).
6. **Verificar a integridade e a consistência**: integridade referencial, conciliação de registros e totais de controle, testes funcionais e de acesso.
7. **Liberar a produção de forma controlada**, com monitoramento.
8. **Documentar** tudo e fazer a análise pós-incidente (lições aprendidas, causa raiz, ajuste do plano).

## 2. Medidas para um ambiente de backup confiável

| Técnicas | Administrativas |
|---|---|
| monitoramento automatizado dos jobs e **alertas** de falha | **política formal** de backup, retenção e recuperação, com **responsáveis** |
| cópia **offline ou imutável**; cópia **fora do local** | definição de **RPO e RTO** a partir da **BIA** |
| **criptografia** das cópias; **credenciais segregadas** e **MFA** no console de backup | **testes periódicos de restauração** e **exercícios** do plano de recuperação |
| **redundância** de equipamentos e repositórios | **gestão de mudanças** (atualizações com backup antes e plano de retorno) |
| proteção física das mídias | **capacitação** da equipe e documentação |

- **Frase que a banca valoriza:** a **redundância** melhora a disponibilidade, mas **não substitui o backup**, porque **replica também dados corrompidos**.

## 3. Como responder uma discursiva de estudo de caso

- **Estudo de caso** = aplicar ao **órgão** e ao **incidente** do enunciado. Cite o conselho e a situação, não só defina conceitos.
- **Um parágrafo por aspecto**, na ordem pedida. Se o comando diz "**pelo menos três** práticas", dê **três ou mais**, **nomeadas**.
- **Critérios:** nota = [(CAC × 7) + (OT × 1,5) + (DLP × 1,5)] ÷ 3; o **conteúdo** vale 70%.
- **Frases prontas:**
  - "A periodicidade das cópias deve decorrer do limite aceitável de perda de dados (RPO) definido para cada sistema."
  - "Antes do retorno à produção, devem ser verificadas a integridade e a consistência referencial dos registros restaurados."
  - "A redundância de equipamentos melhora a disponibilidade, mas não substitui o backup, pois replica também dados corrompidos."

## 4. Computação em nuvem (NIST SP 800-145)

**Cinco características essenciais:** autoatendimento **sob demanda** · **amplo acesso** pela rede · **agrupamento de recursos** (*pooling*, multi-inquilino) · **elasticidade** rápida · **serviço medido** (paga pelo uso).

| Modelo de serviço | O provedor entrega | O cliente gerencia | Exemplos |
|---|---|---|---|
| **IaaS** | infraestrutura: servidores virtuais, rede, armazenamento | **sistema operacional**, middleware, aplicações, dados | Amazon EC2, máquinas virtuais do Azure |
| **PaaS** | plataforma pronta para rodar aplicações | **aplicações e dados** | Azure App Service, Google App Engine |
| **SaaS** | a **aplicação** pronta | só o uso e as configurações | Microsoft 365, Google Workspace |

**Modelos de implantação:** **pública** · **privada** · **comunitária** · **híbrida**.

- **Responsabilidade compartilhada:** o provedor cuida da segurança **da** nuvem (infraestrutura física); o cliente, da segurança **na** nuvem (dados, identidades, configuração). Quanto mais perto de SaaS, menos o cliente gerencia, mas **dados e acessos** são sempre dele.
- **Escala vertical** (máquina maior) × **horizontal** (mais máquinas).

## 5. VDI e virtualização de desktops

- **VDI** (*Virtual Desktop Infrastructure*): os desktops rodam como **máquinas virtuais no datacenter**, e o usuário acessa por um cliente leve ou navegador (protocolos RDP, PCoIP, Blast).
- **Vantagens:** gestão **centralizada**, dados **não ficam** no dispositivo, rápida recuperação.
- **Degradação de desempenho** em VDI costuma vir de **gargalo no servidor ou no armazenamento** (IOPS, especialmente nas "tempestades de boot e de login") ou na **rede** (latência), e não do cliente leve.
- **Persistente** (cada usuário tem o seu desktop) × **não persistente** (volta ao modelo a cada sessão).

## 6. QoS (qualidade de serviço)

- **QoS** prioriza tráfego sensível (voz, vídeo) sobre o menos sensível (download), controlando **largura de banda, atraso (latência), variação do atraso (jitter) e perda**.
- **IntServ** (RFC 1633): **reserva** recursos por **fluxo**, com sinalização **RSVP**; garante, mas **não escala** em redes grandes.
- **DiffServ** (RFC 2475): **marca** os pacotes em **classes** (campo **DSCP** no cabeçalho IP) e cada roteador trata a classe; **escala bem** e é o usado na prática.
- **WAN:** latência, jitter e perda pesam mais que a banda para voz e vídeo.

## 7. Manutenção de equipamentos

| Tipo | Quando |
|---|---|
| **Corretiva** | **depois da falha**, para restaurar o funcionamento |
| **Preventiva** | em **intervalos programados** (tempo ou uso), antes da falha |
| **Preditiva** | com base no **monitoramento da condição** (temperatura, vibração, SMART dos discos, tendências), intervindo quando os indicadores mostram que a falha se aproxima |

- **Análise de tendências** acompanha mudanças **graduais** ao longo do tempo para antecipar falhas.
- Um bom plano de preventiva define **intervalos**, **responsáveis**, **checklists** e **registros**.
- **Integração monitoramento + chamados** (por exemplo, Zabbix abrindo chamado no GLPI) automatiza a resposta a eventos críticos.

## 8. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| restaurar direto em produção é o mais rápido e indicado | restaurar em **ambiente controlado** e validar |
| a redundância de storage dispensa o backup | **não dispensa** |
| no IaaS o provedor gerencia o sistema operacional | o **cliente** gerencia o SO |
| no SaaS o cliente não tem responsabilidade de segurança | **dados e acessos** são do cliente |
| IntServ escala bem em redes grandes | quem escala é o **DiffServ** |
| a degradação em VDI vem dos clientes leves | em geral vem de **servidor, storage ou rede** |
| manutenção preventiva é feita após a falha | isso é a **corretiva** |

## 9. Quadro de memorização

- **Recovery:** conter → avaliar → ponto íntegro → restaurar em homologação → logs → verificar → liberar → documentar.
- **Nuvem:** 5 características · **IaaS (SO é seu) · PaaS (app é seu) · SaaS (só uso)** · 4 implantações.
- **VDI:** desktop no datacenter; gargalo é **storage/rede**.
- **IntServ reserva (não escala) · DiffServ marca (escala).**
- **Corretiva depois · preventiva programada · preditiva pela condição.**

## Fontes

- Instituto Quadrix, padrão definitivo de resposta da discursiva do CRQ-RS 2026 (acervo do repositório).
- NIST SP 800-145: <https://csrc.nist.gov/pubs/sp/800/145/final>; NIST SP 800-34 Rev. 1: <https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final>
- RFC 1633 (IntServ) e RFC 2475 (DiffServ): <https://www.rfc-editor.org>
- CERT.br, fascículo Backup: <https://cartilha.cert.br/fasciculos/>
- ABNT NBR 5462 (confiabilidade e mantenabilidade: terminologia).
