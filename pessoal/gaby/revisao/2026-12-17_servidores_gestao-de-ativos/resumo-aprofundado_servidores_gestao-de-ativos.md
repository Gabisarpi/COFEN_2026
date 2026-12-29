# Resumo aprofundado — 17/12 · Infraestrutura 1: servidores Windows e Linux, serviços de rede, monitoramento e gestão de ativos de TI

> **Prova:** P3 (infraestrutura, bloco que mais pesa no 407; sistemas operacionais; gestão de ativos).
> **Fontes oficiais usadas:** Microsoft Learn (Active Directory Domain Services, Group Policy, Server Core) ([learn.microsoft.com](https://learn.microsoft.com/windows-server/identity/ad-ds/)); Red Hat Enterprise Linux Documentation (systemd, dnf, SELinux) ([docs.redhat.com](https://docs.redhat.com)); Debian Administrator's Handbook (apt); documentação do Samba e do Apache HTTP Server; RFC 2131 (DHCP); RFC 3411 a 3418 (SNMP); ISO/IEC 19770-1 (gestão de ativos de software); ITIL 4, práticas de gerenciamento de ativos e de configuração.

## 1. Por que este assunto cai

O 407 é cargo de **infraestrutura**, e a Quadrix cobra o administrador de sistemas do dia a dia: domínio Windows, comandos e serviços Linux, compartilhamento de arquivos, monitoramento e o controle do parque (inventário, licenças, descarte).

## 2. Windows Server e Active Directory

- **AD DS** (*Active Directory Domain Services*): serviço de **diretório** que guarda objetos (usuários, computadores, grupos) e centraliza **autenticação e autorização** no **domínio**. Usa **Kerberos** para autenticação e **LDAP** para consulta.
- **Estrutura lógica:** **floresta** (fronteira de segurança, pode ter várias árvores) → **árvore** (domínios com espaço de nomes contíguo) → **domínio** → **unidades organizacionais (OU)**.
- **OU:** organiza objetos, permite **delegar** a administração e **vincular GPOs**, **sem criar outro domínio**.
- **GPO** (*Group Policy Object*): aplica configurações de forma centralizada (política de senha, bloqueio de conta, restrição de software, mapeamento de unidades). Ordem de aplicação: **local → site → domínio → OU** (LSDOU); a última aplicada prevalece, salvo "imposição".
- **Controladores de domínio** replicam o AD entre si (**multimestre**): consistência e tolerância a falhas. Funções **FSMO** são exceções de mestre único.
- **O AD depende do DNS:** os clientes acham os controladores de domínio por registros **SRV**.
- **Grupos:** de **segurança** (dão permissões) × de **distribuição** (só e-mail). Escopos: domínio local, global e universal.
- **Server Core:** instalação **sem interface gráfica**; menos componentes, **menor superfície de ataque** e menos atualizações, mas **continua** recebendo patches.
- **Permissões NTFS × compartilhamento:** quando as duas se aplicam pela rede, vale a **mais restritiva**.

## 3. Administração de servidores Linux

| Tarefa | Debian/Ubuntu | Red Hat/Rocky/Fedora |
|---|---|---|
| Pacotes | `apt` (pacotes .deb) | `dnf` (antigo `yum`; pacotes .rpm) |
| Serviços (systemd) | `systemctl start / stop / restart / enable / status` | idem |
| Logs do systemd | `journalctl` | idem |

- **Permissões:** `chmod` (permissões; 755 = rwxr-xr-x), `chown` (dono), `chgrp` (grupo). Ordem: **dono, grupo, outros**; r = 4, w = 2, x = 1.
- **Diretórios:** `/etc` configurações · `/home` usuários · `/var` dados variáveis e **logs** (`/var/log`) · `/bin` e `/usr/bin` executáveis · `/lib` bibliotecas · `/tmp` temporários · `/root` do superusuário.
- **SELinux:** controle de acesso **obrigatório** (MAC). Modos: **enforcing** (aplica e **bloqueia**), **permissive** (só **registra**), disabled.
- **Sistemas de arquivos:** **ext3** e **ext4** têm **journaling** (o ext2 não); **XFS** é o padrão do Red Hat. `mkfs.ext4` formata uma partição **já criada** (a partição se cria com `fdisk` ou `parted`).
- **Processos:** `ps`, `top`, `kill`; `cron` agenda tarefas; `sudo` executa como outro usuário com registro.
- **SSH** (porta 22): acesso remoto cifrado; boa prática é usar **chave pública** e desabilitar login direto de root.

## 4. Serviços de rede

- **Samba:** implementa **SMB/CIFS** no Linux para compartilhar arquivos e impressoras com Windows. Papéis: **standalone**, **membro de domínio** (autentica no AD) e **controlador de domínio AD**. Como DC, também precisa de **DNS**.
- **Apache HTTP Server:** **MPMs** (*prefork*, *worker*, *event*) definem como os processos e threads atendem as conexões e afetam memória e concorrência. **Nginx** é alternativa baseada em eventos, muito usada como **proxy reverso**.
- **HTTPS** protege o **canal** (TLS), mas **não** substitui firewall, permissões e hardening.
- **DHCP** (RFC 2131): camada de **aplicação**, **UDP 67** (servidor) e **68** (cliente); processo **DORA** (Discover, Offer, Request, Ack); **reserva** associa IP fixo a um MAC; **escopo** é a faixa de endereços.

## 5. Monitoramento

- **SNMP:** o **gerente** consulta (GET) e altera (SET) os **agentes**; o agente envia **trap** (aviso assíncrono, sem ser consultado); a **MIB** descreve o que pode ser lido. Portas **UDP 161** (consultas) e **162** (traps). O **SNMPv3** traz **autenticação e criptografia**; v1 e v2c usam *community* em texto claro.
- **Zabbix:** coleta por **agente**, SNMP, IPMI, JMX, HTTP e outros; **triggers** definem as condições de alerta.
- **Nagios:** monitora hosts e serviços por **plugins** personalizáveis; checagens **ativas** e **passivas**.
- **Syslog** (UDP 514) **centraliza** logs; **SIEM** **normaliza, correlaciona** e gera alertas. Só coletar não basta.
- **Black-box:** observa o serviço de fora (ping, tempo de resposta). **White-box:** métricas internas (CPU, memória, filas).

## 6. Gestão de ativos de TI

- **Escopo:** **hardware**, **software** (licenças) e **serviços** (nuvem, contratos, garantias), não só o patrimônio físico.
- **Ciclo de vida:** planejamento → aquisição → implantação → operação e manutenção → **descarte**. No descarte, **sanitização** das mídias (sobrescrita, desmagnetização ou destruição física), conforme a política de segurança e a LGPD.
- **Inventário** automatizado (agentes, varredura de rede) + **CMDB** (base de dados de gerenciamento de configuração), que registra os **itens de configuração** e seus **relacionamentos** (ITIL, gerenciamento de configuração de serviço).
- **Ativo × item de configuração:** gestão de **ativos** olha **valor, custo, contrato e ciclo de vida**; gestão de **configuração** olha **como os componentes se relacionam** para entregar o serviço.
- **ISO/IEC 19770:** família sobre **gestão de ativos de software** (SAM) e de TI; a parte 1 traz requisitos do sistema de gestão.
- **Licenciamento:** por usuário, por dispositivo, por núcleo, por assinatura. **BYOL** (*bring your own license*): levar para a nuvem licenças **já adquiridas**.
- **Classificação de ativos** por sensibilidade, criticidade e valor (ISO/IEC 27002, controles de inventário e de classificação).
- **Documentação** (topologia, endereçamento, procedimentos de backup, versões de firmware) **não é opcional**: sem ela não há continuidade nem auditoria.

## 7. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| delegar a administração no AD exige criar um domínio | usa-se **OU** |
| o Server Core dispensa atualizações | reduz, **não elimina** |
| o AD funciona sem DNS | **depende** do DNS (registros SRV) |
| no Ubuntu se instala com `dnf` | Ubuntu usa **`apt`** |
| SELinux em permissive bloqueia acessos | só **registra**; quem bloqueia é o **enforcing** |
| o ext2 tem journaling | **ext3, ext4** e XFS têm |
| para integrar ao AD, o Samba deve ser standalone | deve ser **membro de domínio** |
| HTTPS dispensa firewall | segurança é **em camadas** |
| o Zabbix monitora apenas por SNMP | agente, SNMP, IPMI, JMX, HTTP… |
| a trap é uma consulta do gerente | é **aviso espontâneo** do agente |
| gestão de ativos de TI é só o patrimônio físico | inclui **licenças e serviços** |
| HD de descarte pode ser doado após formatação simples | exige **sanitização** |

## 8. Quadro de memorização

- **Floresta > árvore > domínio > OU.** OU **delega** e recebe **GPO**; GPO aplica em **L-S-D-OU**.
- **AD = Kerberos + LDAP + DNS (SRV).**
- **apt** (Debian) × **dnf** (Red Hat) · **systemctl** · **journalctl**.
- **chmod 7-5-5 = rwx r-x r-x.** SELinux: **enforcing bloqueia, permissive anota.**
- **SNMP 161/162 · trap é espontânea · v3 cifra.** Syslog **514**.
- Ativos: **hardware + software + serviços**, do **planejamento ao descarte com sanitização**.

## Fontes

- Microsoft Learn, *Active Directory Domain Services Overview* e *Group Policy*: <https://learn.microsoft.com/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview>
- Red Hat, *Red Hat Enterprise Linux 9 Documentation*: <https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9>
- Debian, *The Debian Administrator's Handbook*: <https://www.debian.org/doc/manuals/debian-handbook/>
- Samba: <https://www.samba.org/samba/docs/>; Apache HTTP Server, *Multi-Processing Modules*: <https://httpd.apache.org/docs/2.4/mpm.html>
- RFC 2131 (DHCP); RFC 3411 a 3418 (SNMPv3): <https://www.rfc-editor.org>
- ISO/IEC 19770-1 (gestão de ativos de TI e software).
