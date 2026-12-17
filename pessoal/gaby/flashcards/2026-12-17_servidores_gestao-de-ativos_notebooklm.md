# Flashcards — Servidores e gestão de ativos (17/12/2026)

Fonte para o NotebookLM · COFEN 2026 · Cargo 407 Analista de TIC · banca Quadrix.

## Como usar no NotebookLM

1. Adicione este arquivo como fonte (no mesmo notebook do áudio do dia ou num notebook só de flashcards).
2. Na lista de fontes, deixe marcada só esta. No painel **Studio**, clique no lápis/“Personalizar” de **Flashcards** e cole o prompt abaixo.
3. Gere. Para treinar no formato da prova, gere também um **Teste/Quiz** com o mesmo prompt trocando “flashcards” por “itens certo/errado”.

**Prompt:**
> Crie exatamente 20 flashcards em português do Brasil, um para cada par PERGUNTA/RESPOSTA desta fonte, mantendo o texto da resposta sem acrescentar informação. Dificuldade: difícil.

---

### Cartão 1

**PERGUNTA:** AD DS

**RESPOSTA:** Serviço de diretório do Windows Server; centraliza autenticação e autorização no domínio.

### Cartão 2

**PERGUNTA:** OU (unidade organizacional)

**RESPOSTA:** Organiza objetos, delega administração e recebe GPOs, dentro do mesmo domínio.

### Cartão 3

**PERGUNTA:** GPO

**RESPOSTA:** Política de grupo: configurações de segurança aplicadas de forma centralizada.

### Cartão 4

**PERGUNTA:** AD e DNS

**RESPOSTA:** O AD depende de DNS (registros SRV) para localizar os controladores de domínio.

### Cartão 5

**PERGUNTA:** Server Core

**RESPOSTA:** Sem interface gráfica: menos superfície de ataque, mas continua precisando de patches.

### Cartão 6

**PERGUNTA:** Gerenciador de pacotes por distribuição

**RESPOSTA:** Debian/Ubuntu: apt. Red Hat/Rocky/Fedora: dnf.

### Cartão 7

**PERGUNTA:** systemctl

**RESPOSTA:** Gerencia serviços no systemd: start, stop, restart, enable, status.

### Cartão 8

**PERGUNTA:** SELinux enforcing × permissive

**RESPOSTA:** Enforcing bloqueia; permissive só registra.

### Cartão 9

**PERGUNTA:** ext4 e journaling

**RESPOSTA:** O ext4 tem journaling (ext2 não).

### Cartão 10

**PERGUNTA:** chmod, chown, chgrp

**RESPOSTA:** Permissões; dono; grupo.

### Cartão 11

**PERGUNTA:** Samba: modos

**RESPOSTA:** Standalone (isolado), membro de domínio (autentica no AD), controlador de domínio AD.

### Cartão 12

**PERGUNTA:** MPMs do Apache

**RESPOSTA:** Prefork, worker, event: definem o modelo de atendimento e afetam memória e concorrência.

### Cartão 13

**PERGUNTA:** Zabbix: coleta e triggers

**RESPOSTA:** Coleta por agente, SNMP, IPMI, JMX, HTTP; triggers definem condições de alerta.

### Cartão 14

**PERGUNTA:** SNMP trap

**RESPOSTA:** Notificação assíncrona do agente ao gerente, sem consulta prévia.

### Cartão 15

**PERGUNTA:** Syslog × SIEM

**RESPOSTA:** Syslog centraliza; SIEM normaliza, correlaciona e gera alertas.

### Cartão 16

**PERGUNTA:** Black-box × white-box

**RESPOSTA:** Black-box: sintomas de fora. White-box: métricas internas.

### Cartão 17

**PERGUNTA:** Escopo da gestão de ativos de TI

**RESPOSTA:** Hardware, software (licenças) e serviços (nuvem, contratos), por todo o ciclo de vida.

### Cartão 18

**PERGUNTA:** Descarte de HDs e SSDs

**RESPOSTA:** Exige sanitização: sobrescrita, desmagnetização ou destruição.

### Cartão 19

**PERGUNTA:** ISO/IEC 19770

**RESPOSTA:** Gestão de ativos de software (SAM).

### Cartão 20

**PERGUNTA:** BYOL

**RESPOSTA:** Reaproveitar na nuvem licenças já adquiridas.
