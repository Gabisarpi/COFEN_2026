# Revisão — 17/12/2026 (quinta) — Infraestrutura 1: servidores, monitoramento e gestão de ativos

**Tags:** `esp.tic.infra` · `esp.tic.fundamentos`  
**PDF:** `pessoal/gaby/revisao/2026-12-17_servidores_gestao-de-ativos/folha-de-estudo_servidores_gestao-de-ativos.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_servidores_gestao-de-ativos.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-17_servidores_gestao-de-ativos.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-17_servidores_gestao-de-ativos_anki.tsv` (Anki/Quizlet) e `2026-12-17_servidores_gestao-de-ativos_notebooklm.md`  
**Caderno C/E (33 itens, 33 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-17_servidores_gestao-de-ativos/` · [abrir](https://claude.ai/artifact/L61phSQY1TXxKnBAi8iVY6)  
**Fonte oficial:** Microsoft Learn (AD DS, GPO); documentação Red Hat e Debian; ISO/IEC 19770.



## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki (o que vencer hoje) |
| 0:15–1:00 | Ler as seções 1 a 5 desta folha |
| 1:00–2:00 | Caderno: núcleos W1 (Windows e AD) e L1 (Linux), 14 itens |
| 2:00–2:15 | Pausa |
| 2:15–3:30 | Caderno: núcleos S1 (serviços), M1 (monitoramento) e A1 (ativos), 19 itens |
| 3:30–4:00 | "Teste-se" · gabarito · "Meus erros do dia" · baixar o resultado |
| 4:00–5:00 | **Revisar** pelo filtro "Para revisar" do caderno de hoje e importar os flashcards |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 1, 2 e 5 · núcleos W1, L1 e A1 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "Servidores e ativos — 17/12", adicione a fonte `2026-12-17_servidores_gestao-de-ativos.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 17/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_servidores_gestao-de-ativos.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 17/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 17/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-17_servidores_gestao-de-ativos_anki.tsv` · NotebookLM: fonte `2026-12-17_servidores_gestao-de-ativos_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** infraestrutura é o coração do 407 (o cargo é de suporte e infraestrutura): hoje são **33 itens reais** de 8 provas Quadrix, quase todos de cargos de suporte. Os itens cobram o comando certo para a distribuição certa e absolutos como 'elimina' e 'exclusivamente'.

## 1. Windows Server e Active Directory

- **AD DS:** diretório do Windows; centraliza autenticação e autorização de usuários e computadores do **domínio**.
- **OU:** organiza objetos, **delega** administração e recebe GPOs, **sem criar outro domínio**.
- **GPO:** políticas centralizadas (senha, bloqueio de conta, restrição de software).
- **Replicação** entre controladores de domínio = consistência e tolerância a falhas.
- **AD depende de DNS** (registros SRV). Samba como DC AD também precisa de DNS.
- **Server Core:** sem interface gráfica, **menos** superfície de ataque, **mas continua** recebendo patches.

## 2. Administração de servidores Linux

| | Debian/Ubuntu | Red Hat/Rocky/Fedora |
|---|---|---|
| Pacotes | `apt` | `dnf` (antigo `yum`) |
| Serviços | `systemctl start/stop/restart/enable/status` | idem |

- **SELinux:** *enforcing* **bloqueia**; *permissive* **só registra**. Não são equivalentes.
- **ext4** tem **journaling** (ext2 não).
- `/home` = arquivos dos usuários · `/lib`, `/usr/lib` = bibliotecas · `/etc` = configurações.
- `chmod` permissões · `chown` dono · `chgrp` grupo · `mkfs.ext4` formata uma partição já criada.

## 3. Serviços de rede: Samba, Apache, DHCP

- **Samba:** SMB/CIFS no Linux; compartilha arquivos e impressoras com Windows. Modos: *standalone* (isolado), **membro de domínio** (autentica no AD), controlador de domínio AD.
- **Apache:** MPMs (*prefork*, *worker*, *event*) afetam memória, concorrência e desempenho.
- **HTTPS** protege o canal; **não** dispensa firewall, permissões e hardening.
- **DHCP:** camada de **aplicação**, UDP 67 (servidor) / 68 (cliente).

## 4. Monitoramento

- **Zabbix:** agente, SNMP, IPMI, JMX, HTTP… (não só SNMP). **Triggers** = condições de alerta.
- **Nagios:** plugins personalizáveis; checagens ativas e passivas.
- **SNMP:** gerente consulta (GET); **trap** = agente avisa sozinho, assíncrono. **MIB** = o que pode ser lido.
- **Syslog** junta logs; **SIEM** normaliza, correlaciona e alerta. Coletar não basta.
- **Black-box:** de fora (ping, tempo de resposta). **White-box:** métricas internas (CPU, memória).

## 5. Gestão de ativos de TI e documentação

- Abrange **hardware, software (licenças) e serviços (nuvem, contratos)**, não só o patrimônio físico.
- **Ciclo de vida:** planejamento → aquisição → implantação → operação/manutenção → descarte (com **sanitização** de mídias).
- **ISO/IEC 19770** = gestão de ativos de **software** (SAM).
- **BYOL:** levar para a nuvem licenças **já compradas**.
- **Classificar ativos** por sensibilidade, criticidade e valor.
- **Documentação** (topologia, IPs, backup, firmware) **não é opcional**.

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | O AD DS centraliza a autenticação no domínio. |
| 2 | Delegar administração no AD exige criar um domínio novo. |
| 3 | O Server Core dispensa atualizações de segurança. |
| 4 | O Active Directory funciona sem DNS. |
| 5 | No Ubuntu, atualiza-se com dnf. |
| 6 | SELinux em modo permissive bloqueia acessos indevidos. |
| 7 | O ext4 tem journaling. |
| 8 | chgrp muda o grupo de um arquivo. |
| 9 | Para integrar ao AD, o Samba deve ser standalone. |
| 10 | HTTPS dispensa firewall e hardening. |
| 11 | O Zabbix monitora só por SNMP. |
| 12 | Trap SNMP é enviada pelo agente sem consulta prévia. |
| 13 | BYOL obriga a comprar novas licenças do provedor. |
| 14 | Gestão de ativos de TI inclui licenças e serviços em nuvem. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| Teste-se 4 · AD funciona sem DNS | C | **E** | O AD depende do DNS para localizar os controladores de domínio. |
| Teste-se 7 · ext4 tem journaling | E | **C** | ext3 e ext4 têm journaling; o ext2 não. |
| Teste-se 8 · chgrp muda o grupo | E | **C** | chown = dono · chgrp = grupo · chmod = permissões. |

**Teste-se:** 11/14 (anotado no painel). Caderno marcado como feito, sem arquivo de resultado.

## Amanhã

**18/12 (sexta):** Infraestrutura 2: implantação, migração, backup (tipos, 3-2-1, RPO/RTO) e continuidade.
