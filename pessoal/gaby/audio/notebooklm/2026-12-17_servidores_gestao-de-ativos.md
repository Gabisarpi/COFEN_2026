# Fonte NotebookLM — 17/12/2026 — Infraestrutura 1: servidores, monitoramento e gestão de ativos

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~30–35 min em **2 Audio Overviews**: A, servidores, ~18 min; B, monitoramento e ativos, ~15 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Servidores e gestão de ativos — 17/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Servidores Windows e Linux):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: Active Directory com o exemplo de um conselho com regionais (domínio, OU, GPO, replicação, dependência de DNS), Server Core, apt × dnf, systemctl, SELinux enforcing × permissive, journaling do ext4, diretórios do Linux e chmod/chown/chgrp, Samba e seus modos, MPMs do Apache, HTTPS como uma camada só e DHCP na camada de aplicação. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Monitoramento e gestão de ativos):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: Zabbix (coleta e triggers), Nagios (plugins), SNMP com GET, trap e MIB, Syslog × SIEM, black-box × white-box, o escopo da gestão de ativos de TI, ciclo de vida com sanitização, ISO 19770, BYOL e por que a documentação não é opcional. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Servidores Windows e Linux

**Por que hoje importa:** infraestrutura é o coração do 407 (o cargo é de suporte e infraestrutura): hoje são **33 itens reais** de 8 provas Quadrix, quase todos de cargos de suporte. Os itens cobram o comando certo para a distribuição certa e absolutos como 'elimina' e 'exclusivamente'.

### 1. Windows Server e Active Directory

- **AD DS:** diretório do Windows; centraliza autenticação e autorização de usuários e computadores do **domínio**.
- **OU:** organiza objetos, **delega** administração e recebe GPOs, **sem criar outro domínio**.
- **GPO:** políticas centralizadas (senha, bloqueio de conta, restrição de software).
- **Replicação** entre controladores de domínio = consistência e tolerância a falhas.
- **AD depende de DNS** (registros SRV). Samba como DC AD também precisa de DNS.
- **Server Core:** sem interface gráfica, **menos** superfície de ataque, **mas continua** recebendo patches.

### 2. Administração de servidores Linux

| | Debian/Ubuntu | Red Hat/Rocky/Fedora |
|---|---|---|
| Pacotes | `apt` | `dnf` (antigo `yum`) |
| Serviços | `systemctl start/stop/restart/enable/status` | idem |

- **SELinux:** *enforcing* **bloqueia**; *permissive* **só registra**. Não são equivalentes.
- **ext4** tem **journaling** (ext2 não).
- `/home` = arquivos dos usuários · `/lib`, `/usr/lib` = bibliotecas · `/etc` = configurações.
- `chmod` permissões · `chown` dono · `chgrp` grupo · `mkfs.ext4` formata uma partição já criada.

### 3. Serviços de rede: Samba, Apache, DHCP

- **Samba:** SMB/CIFS no Linux; compartilha arquivos e impressoras com Windows. Modos: *standalone* (isolado), **membro de domínio** (autentica no AD), controlador de domínio AD.
- **Apache:** MPMs (*prefork*, *worker*, *event*) afetam memória, concorrência e desempenho.
- **HTTPS** protege o canal; **não** dispensa firewall, permissões e hardening.
- **DHCP:** camada de **aplicação**, UDP 67 (servidor) / 68 (cliente).

## PARTE B — Monitoramento e gestão de ativos

### 4. Monitoramento

- **Zabbix:** agente, SNMP, IPMI, JMX, HTTP… (não só SNMP). **Triggers** = condições de alerta.
- **Nagios:** plugins personalizáveis; checagens ativas e passivas.
- **SNMP:** gerente consulta (GET); **trap** = agente avisa sozinho, assíncrono. **MIB** = o que pode ser lido.
- **Syslog** junta logs; **SIEM** normaliza, correlaciona e alerta. Coletar não basta.
- **Black-box:** de fora (ping, tempo de resposta). **White-box:** métricas internas (CPU, memória).

### 5. Gestão de ativos de TI e documentação

- Abrange **hardware, software (licenças) e serviços (nuvem, contratos)**, não só o patrimônio físico.
- **Ciclo de vida:** planejamento → aquisição → implantação → operação/manutenção → descarte (com **sanitização** de mídias).
- **ISO/IEC 19770** = gestão de ativos de **software** (SAM).
- **BYOL:** levar para a nuvem licenças **já compradas**.
- **Classificar ativos** por sensibilidade, criticidade e valor.
- **Documentação** (topologia, IPs, backup, firmware) **não é opcional**.
