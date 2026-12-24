# Flashcards — Backup e continuidade (18/12/2026)

Fonte para o NotebookLM · COFEN 2026 · Cargo 407 Analista de TIC · banca Quadrix.

## Como usar no NotebookLM

1. Adicione este arquivo como fonte (no mesmo notebook do áudio do dia ou num notebook só de flashcards).
2. Na lista de fontes, deixe marcada só esta. No painel **Studio**, clique no lápis/“Personalizar” de **Flashcards** e cole o prompt abaixo.
3. Gere. Para treinar no formato da prova, gere também um **Teste/Quiz** com o mesmo prompt trocando “flashcards” por “itens certo/errado”.

**Prompt:**
> Crie exatamente 15 flashcards em português do Brasil, um para cada par PERGUNTA/RESPOSTA desta fonte, mantendo o texto da resposta sem acrescentar informação. Dificuldade: difícil.

---

### Cartão 1

**PERGUNTA:** Backup incremental

**RESPOSTA:** Copia o que mudou desde o último backup de qualquer tipo; restaura com completo + todos os incrementais.

### Cartão 2

**PERGUNTA:** Backup diferencial

**RESPOSTA:** Copia o que mudou desde o último completo; restaura com completo + último diferencial.

### Cartão 3

**PERGUNTA:** Regra 3-2-1

**RESPOSTA:** 3 cópias, 2 mídias diferentes, 1 fora do local.

### Cartão 4

**PERGUNTA:** RAID e replicação × backup

**RESPOSTA:** Replicam também exclusões e corrupção: não substituem backup.

### Cartão 5

**PERGUNTA:** RPO

**RESPOSTA:** Quanto dado se pode perder; define a frequência do backup.

### Cartão 6

**PERGUNTA:** RTO

**RESPOSTA:** Em quanto tempo o serviço tem de voltar; define a estratégia de recuperação.

### Cartão 7

**PERGUNTA:** BIA

**RESPOSTA:** Análise de impacto no negócio: processos críticos, impactos e RTO/RPO. Vem antes da estratégia.

### Cartão 8

**PERGUNTA:** PCN × PRD

**RESPOSTA:** PCN mantém o negócio; PRD (DRP) recupera a TI.

### Cartão 9

**PERGUNTA:** Alta disponibilidade

**RESPOSTA:** Redundância + failover automático + sem ponto único de falha.

### Cartão 10

**PERGUNTA:** Hipervisor tipo 1 × tipo 2

**RESPOSTA:** Tipo 1 roda direto no hardware (ESXi, Hyper-V); tipo 2 sobre um SO (VirtualBox).

### Cartão 11

**PERGUNTA:** Snapshot × backup

**RESPOSTA:** Snapshot fica no mesmo storage: não é backup.

### Cartão 12

**PERGUNTA:** NAS × SAN

**RESPOSTA:** NAS: arquivos (NFS, SMB). SAN: blocos em rede dedicada (FC, iSCSI).

### Cartão 13

**PERGUNTA:** Implantação big bang × fases × paralela

**RESPOSTA:** Tudo de uma vez; por módulo; antigo e novo juntos por um tempo.

### Cartão 14

**PERGUNTA:** Cutover

**RESPOSTA:** Momento da virada: janela, backup antes, rollback, validação e comunicação.

### Cartão 15

**PERGUNTA:** CERT.br: backup

**RESPOSTA:** Duas cópias em locais diferentes, mídia desconectada, testar de tempos em tempos e criptografar.
