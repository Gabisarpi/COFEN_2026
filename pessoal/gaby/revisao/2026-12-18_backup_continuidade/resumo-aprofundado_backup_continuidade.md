# Resumo aprofundado — 18/12 · Infraestrutura 2: backup, continuidade de negócios, alta disponibilidade, virtualização, armazenamento e migração

> **Prova:** P3 (infraestrutura e segurança) e discursiva (o tema da discursiva real do CRQ-RS 2026, feita em 21/12).
> **Fontes oficiais usadas:** CERT.br, *Cartilha de Segurança para Internet*, fascículo **Backup** ([cartilha.cert.br/fasciculos](https://cartilha.cert.br/fasciculos/)); NIST SP 800-34 Rev. 1, *Contingency Planning Guide for Federal Information Systems* ([csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)); ABNT NBR ISO 22301 (continuidade de negócios); ABNT NBR ISO/IEC 27002:2022 (controles de backup e de continuidade); documentação VMware, Microsoft Hyper-V e Proxmox.

## 1. Por que este assunto cai

Backup e continuidade aparecem em quase toda prova de suporte da Quadrix e são o centro da **discursiva real do CRQ-RS 2026** (backup e recovery). O edital do 407 cita "backup e continuidade" em segurança e "preservação da informação" nas atribuições.

## 2. Backup: tipos

| Tipo | Copia | Para restaurar | Espaço e tempo |
|---|---|---|---|
| **Completo** (*full*) | **tudo** | só ele | maior e mais lento; restauração mais rápida |
| **Incremental** | o que mudou desde o **último backup de qualquer tipo** | completo + **todos** os incrementais, **em ordem** | cada cópia é pequena; restauração mais lenta |
| **Diferencial** | o que mudou desde o **último completo** | completo + **o último** diferencial | cresce a cada dia até o próximo completo |

- **Sintético** (*synthetic full*): monta um completo a partir do último completo + incrementais, sem reler a produção.
- **Snapshot:** cópia instantânea do estado de um volume ou VM; fica no **mesmo armazenamento**, por isso **não é backup** sozinho.
- **Retenção e versionamento:** quantas cópias e por quanto tempo (por exemplo, diárias por 30 dias, mensais por 1 ano), para recuperar versões anteriores à corrupção.

## 3. Boas práticas

- **Regra 3-2-1:** **3 cópias** dos dados, em **2 mídias** diferentes, **1 fora** do local (*offsite*). Variante atual **3-2-1-1-0**: mais uma cópia **offline ou imutável** e **zero** erros no teste de restauração.
- **Cópia isolada** (*air gap*) ou **imutável** protege contra **ransomware**, que também cifra os backups acessíveis pela rede.
- **Teste de restauração** periódico: backup que nunca foi restaurado não é garantia.
- **Criptografia** das cópias e **controle de acesso** com credenciais separadas das de produção.
- **Monitoramento** dos jobs, com alerta de falha.
- **Replicação, RAID e espelhamento não substituem backup:** replicam também a **exclusão** e a **corrupção**.

### O que diz o CERT.br (fascículo Backup)

Trechos curtos, literais, da cartilha:

- manter ao menos **duas cópias**, em **locais diferentes** ("uma na nuvem e outra em pen drive");
- "**Não deixe as mídias conectadas o tempo todo**";
- "**de tempos em tempos, acessar seus backups evita surpresas**" (é o teste de restauração);
- "**Habilite criptografia sempre que possível**";
- definir a **frequência** de acordo com a necessidade e com o quanto os dados mudam.

O fascículo **não** fala em 3-2-1 nem em completo, incremental e diferencial: esses conceitos vêm da literatura técnica e caem na Quadrix.

## 4. Continuidade: RPO, RTO, BIA, PCN e PRD

| Conceito | Pergunta | Define |
|---|---|---|
| **RPO** (*Recovery Point Objective*) | quanto **dado** posso perder? | a **frequência** do backup ou da replicação. RPO de 1 h = cópia ao menos de hora em hora |
| **RTO** (*Recovery Time Objective*) | em quanto **tempo** o serviço tem de voltar? | a **estratégia** de recuperação e o investimento |
| **MTPD / MTD** | tempo máximo tolerável de parada | o limite além do qual o impacto é inaceitável; o RTO tem de ser **menor** |

- **BIA** (análise de impacto no negócio): identifica **processos críticos**, o **impacto** da parada ao longo do tempo e define **RTO e RPO**. Vem **antes** da escolha da estratégia (NIST SP 800-34; ISO 22301).
- **Análise de riscos:** ameaças, vulnerabilidades e probabilidade, junto com a BIA.
- **PCN** (plano de continuidade de negócios): mantém as **funções do negócio** durante a crise. **PRD/DRP** (plano de recuperação de desastres): recupera a **TI** depois do desastre. **Plano de resposta a incidentes**: trata o incidente de segurança.
- **Sites de contingência:** **quente** (*hot*, pronto, RTO de minutos ou horas; caro), **morno** (*warm*, parcialmente equipado), **frio** (*cold*, só o espaço; barato e lento).
- **Testes e exercícios** (NIST SP 800-34): revisão de mesa (*tabletop*), simulação, teste funcional, teste completo. Plano não testado não vale.

## 5. Alta disponibilidade

- **Disponibilidade** = tempo em funcionamento ÷ tempo total. **99,9%** ≈ 8,8 h de parada por ano; **99,99%** ≈ 53 min.
- **Alta disponibilidade:** **redundância** + **failover** automático + eliminar **ponto único de falha** (fonte, link, switch, servidor, storage).
- **Cluster ativo-ativo:** todos os nós atendem e dividem a carga. **Ativo-passivo:** um nó fica em espera e assume na falha.
- **Balanceador de carga:** distribui requisições e faz **health check** para tirar nós com falha.
- **Alta disponibilidade ≠ backup ≠ continuidade:** HA reduz paradas por falha de componente; backup recupera dados; PCN cobre o negócio como um todo.

## 6. Virtualização e armazenamento

- **Hipervisor tipo 1** (*bare metal*): roda direto no hardware: VMware ESXi, Microsoft Hyper-V, **KVM** (base do Proxmox VE). **Tipo 2** (hospedado): roda sobre um sistema operacional: VirtualBox, VMware Workstation.
- **Contêiner** (Docker) **compartilha o kernel** do host; VM tem **sistema operacional próprio**. Contêiner é mais leve; VM isola mais.
- **Migração a quente** (vMotion, live migration): move a VM entre hosts sem desligar.

| | **DAS** | **NAS** | **SAN** |
|---|---|---|---|
| O que é | disco ligado direto ao servidor | armazenamento de **arquivos** pela rede | rede dedicada de armazenamento em **blocos** |
| Protocolos | SATA, SAS | **NFS**, **SMB/CIFS** | **Fibre Channel**, **iSCSI** |
| Como o servidor vê | disco local | pasta compartilhada | **disco local** (LUN) |

## 7. Implantação e migração de sistemas

- **Big bang:** troca tudo de uma vez: rápido, **risco concentrado**.
- **Em fases** (por módulo ou por unidade): risco **diluído**, mais demorado.
- **Paralela:** antigo e novo operam **juntos** por um tempo: o **mais seguro** e o **mais caro**.
- **Piloto:** um grupo ou uma unidade primeiro.
- **Cutover** (a virada): exige **janela** combinada, **backup antes**, plano de **rollback**, **validação** depois (integridade e conciliação dos dados) e **comunicação** aos usuários.
- **Migração de dados:** extração, transformação, carga e **conferência** (contagens, totais de controle, amostragem).

## 8. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| o incremental copia o que mudou desde o último completo | isso é o **diferencial** |
| para restaurar incrementais basta o último | completo + **todos**, em ordem |
| RAID 1 dispensa o backup | **não dispensa** |
| o RPO é o tempo para restabelecer o serviço | isso é o **RTO**; RPO é **perda de dados** |
| a BIA vem depois da estratégia | vem **antes** |
| snapshot substitui backup | fica no mesmo storage: **não substitui** |
| NAS entrega blocos | NAS = **arquivos**; SAN = **blocos** |
| VirtualBox é hipervisor tipo 1 | é **tipo 2** |
| a implantação paralela é a mais barata | é a **mais segura** e a **mais cara** |
| deixar a mídia de backup conectada é boa prática (CERT.br) | a cartilha recomenda **desconectar** |

## 9. Quadro de memorização

- **Incremental = desde o último qualquer · diferencial = desde o último completo.**
- **3-2-1 (+1 offline, 0 erros).** Teste a restauração.
- **RPO = dados (frequência) · RTO = tempo (estratégia) · BIA antes de tudo.**
- **PCN = negócio · PRD = TI.** Site **quente, morno, frio**.
- **Tipo 1 no metal · tipo 2 sobre o SO · contêiner divide o kernel.**
- **NAS = arquivo (NFS/SMB) · SAN = bloco (FC/iSCSI).**
- Migração: **big bang (rápido, arriscado) · fases · paralela (segura, cara)**; cutover com **rollback**.

## Fontes

- CERT.br, *Cartilha de Segurança para Internet*, fascículo Backup: <https://cartilha.cert.br/fasciculos/>
- NIST SP 800-34 Rev. 1: <https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final>
- ABNT NBR ISO 22301 (sistemas de gestão de continuidade de negócios); ABNT NBR ISO/IEC 27002:2022.
- VMware vSphere, Microsoft Hyper-V e Proxmox VE: documentação oficial de cada produto.
