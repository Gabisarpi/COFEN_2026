# Fonte NotebookLM — 18/12/2026 — Infraestrutura 2: backup, continuidade, alta disponibilidade e migração

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~30 min em **2 Audio Overviews**: A, backup e continuidade, ~16 min; B, infraestrutura e fontes, ~14 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Backup e continuidade — 18/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Backup e continuidade):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: os três tipos de backup e o que cada um exige para restaurar, a regra 3-2-1, por que RAID não é backup, RPO × RTO com exemplos de um conselho profissional, BIA antes da estratégia, PCN × PRD e testes. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Alta disponibilidade, armazenamento, migração e fontes oficiais):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: alta disponibilidade e failover, hipervisor tipo 1 × 2, snapshot não é backup, NAS × SAN, implantação big bang × fases × paralela, cutover com rollback, e o que dizem a cartilha do CERT.br, o NIST SP 800-34 e a ISO 22301. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Backup e continuidade

**Por que hoje importa:** backup e continuidade caem em quase toda prova de suporte da Quadrix e são o tema da discursiva real do CRQ-RS 2026, que você vai escrever em 21/12. Hoje é a base dela.

### 1. Backup: tipos e boas práticas

| Tipo | Copia | Restaurar exige |
|---|---|---|
| **Completo** | tudo | só ele |
| **Incremental** | o que mudou desde o **último backup de qualquer tipo** | completo + **todos** os incrementais, em ordem |
| **Diferencial** | o que mudou desde o **último completo** | completo + **o último** diferencial |

- **3-2-1:** 3 cópias, em 2 mídias diferentes, 1 fora do local (offsite). Variante atual: 3-2-1-1-0 (uma **offline/imutável**, zero erros no teste).
- **Backup não testado não é backup:** restaurar periodicamente.
- **Replicação/RAID ≠ backup:** replicam também a exclusão e a corrupção.
- Cópia **criptografada** e com **acesso restrito**; uma cópia **desconectada** protege contra ransomware.

### 2. RPO, RTO, BIA e PCN

- **RPO** (*recovery point objective*): quanto **dado** posso perder → define a **frequência** do backup. RPO de 1 h = backup ao menos de hora em hora.
- **RTO** (*recovery time objective*): em quanto **tempo** o serviço tem de voltar → define a **estratégia** de recuperação (site quente, morno, frio).
- **BIA** (análise de impacto no negócio): identifica processos críticos, impactos da parada e define RTO/RPO. Vem **antes** da estratégia.
- **PCN** (plano de continuidade de negócios) mantém o negócio; **PRD/DRP** (recuperação de desastres) recupera a **TI**. Plano sem **teste** periódico não vale.

## PARTE B — Alta disponibilidade, armazenamento, migração e fontes oficiais

### 3. Alta disponibilidade, virtualização e armazenamento

- **Alta disponibilidade:** redundância + **failover** automático + eliminar ponto único de falha. Cluster ativo-ativo divide carga; ativo-passivo deixa um nó em espera.
- **Hipervisor tipo 1** (bare metal: ESXi, Hyper-V, Proxmox/KVM) × **tipo 2** (sobre um SO: VirtualBox). **Snapshot não é backup** (fica no mesmo storage).
- **NAS:** arquivos pela rede (NFS, SMB). **SAN:** **blocos** em rede dedicada (Fibre Channel, iSCSI); o servidor enxerga como disco local.

### 4. Implantação e migração (cutover)

- **Big bang:** troca tudo de uma vez (rápido, arriscado). **Em fases:** por módulo ou unidade. **Paralela:** antigo e novo juntos por um tempo (seguro, caro).
- **Cutover:** o momento da virada. Exige plano de **rollback**, janela combinada, backup antes, validação depois e comunicação aos usuários.

### 5. Na fonte oficial

> **CERT.br, Cartilha de Segurança para Internet, fascículo "Backup"** ([cartilha.cert.br/fasciculos](https://cartilha.cert.br/fasciculos/)). Trechos curtos, literais:
>
> - mantenha ao menos duas cópias, em locais diferentes ("uma na nuvem e outra em pen drive");
> - "Não deixe as mídias conectadas o tempo todo" (protege contra ransomware);
> - "de tempos em tempos, acessar seus backups evita surpresas" (o teste de restauração);
> - "Habilite criptografia sempre que possível".
>
> Observação: o fascículo **não** fala em 3-2-1 nem em completo/incremental/diferencial. Esses vêm da literatura técnica e caem na Quadrix.

- **NIST SP 800-34 Rev. 1** (*Contingency Planning Guide for Federal Information Systems*, [csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)): define a **BIA** como passo que identifica processos críticos e os tempos máximos toleráveis de parada, e o plano de contingência com **testes, treinamento e exercícios**.
- **ABNT NBR ISO 22301** (sistema de gestão de continuidade de negócios): **BIA** e **avaliação de riscos** antes da estratégia; exercícios e testes periódicos. (Norma paga: cite pelo nome e pela ideia, não pelo texto.)
- **Frase pronta para a discursiva:** "A periodicidade do backup decorre do RPO definido na análise de impacto; a estratégia de recuperação decorre do RTO; e ambos só se confirmam com testes periódicos de restauração."
