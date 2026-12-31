# Revisão — 18/12/2026 (sexta) — Infraestrutura 2: backup, continuidade, alta disponibilidade e migração

**Tags:** `esp.tic.infra` · `esp.tic.seguranca`  
**PDF:** `pessoal/gaby/revisao/2026-12-18_backup_continuidade/folha-de-estudo_backup_continuidade.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_backup_continuidade.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-18_backup_continuidade.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-18_backup_continuidade_anki.tsv` (Anki/Quizlet) e `2026-12-18_backup_continuidade_notebooklm.md`  
**Caderno C/E (28 itens, 19 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-18_backup_continuidade/` · [abrir](https://claude.ai/artifact/GobaWEDdirgd8a1WqZkhba)  
**Fonte oficial:** CERT.br (fascículo Backup), NIST SP 800-34 Rev. 1, ABNT NBR ISO 22301.



## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki |
| 0:15–1:00 | Ler as seções 1 a 5 desta folha (a 5 traz as fontes oficiais) |
| 1:00–2:00 | Caderno: núcleos B1 (backup) e B2 (RPO/RTO/BIA) |
| 2:00–2:15 | Pausa |
| 2:15–3:15 | Caderno: núcleos B3 a B6 |
| 3:15–3:45 | "Teste-se" · gabarito · "Meus erros do dia" · baixar o resultado |
| 3:45–5:00 | **Revisar** pelo filtro "Para revisar" e importar os flashcards |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 1 e 2 · núcleos B1 e B2 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "Backup e continuidade — 18/12", adicione a fonte `2026-12-18_backup_continuidade.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 18/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_backup_continuidade.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 18/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 18/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-18_backup_continuidade_anki.tsv` · NotebookLM: fonte `2026-12-18_backup_continuidade_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** backup e continuidade caem em quase toda prova de suporte da Quadrix e são o tema da discursiva real do CRQ-RS 2026, que você vai escrever em 21/12. Hoje é a base dela.

## 1. Backup: tipos e boas práticas

| Tipo | Copia | Restaurar exige |
|---|---|---|
| **Completo** | tudo | só ele |
| **Incremental** | o que mudou desde o **último backup de qualquer tipo** | completo + **todos** os incrementais, em ordem |
| **Diferencial** | o que mudou desde o **último completo** | completo + **o último** diferencial |

- **3-2-1:** 3 cópias, em 2 mídias diferentes, 1 fora do local (offsite). Variante atual: 3-2-1-1-0 (uma **offline/imutável**, zero erros no teste).
- **Backup não testado não é backup:** restaurar periodicamente.
- **Replicação/RAID ≠ backup:** replicam também a exclusão e a corrupção.
- Cópia **criptografada** e com **acesso restrito**; uma cópia **desconectada** protege contra ransomware.

## 2. RPO, RTO, BIA e PCN

- **RPO** (*recovery point objective*): quanto **dado** posso perder → define a **frequência** do backup. RPO de 1 h = backup ao menos de hora em hora.
- **RTO** (*recovery time objective*): em quanto **tempo** o serviço tem de voltar → define a **estratégia** de recuperação (site quente, morno, frio).
- **BIA** (análise de impacto no negócio): identifica processos críticos, impactos da parada e define RTO/RPO. Vem **antes** da estratégia.
- **PCN** (plano de continuidade de negócios) mantém o negócio; **PRD/DRP** (recuperação de desastres) recupera a **TI**. Plano sem **teste** periódico não vale.

## 3. Alta disponibilidade, virtualização e armazenamento

- **Alta disponibilidade:** redundância + **failover** automático + eliminar ponto único de falha. Cluster ativo-ativo divide carga; ativo-passivo deixa um nó em espera.
- **Hipervisor tipo 1** (bare metal: ESXi, Hyper-V, Proxmox/KVM) × **tipo 2** (sobre um SO: VirtualBox). **Snapshot não é backup** (fica no mesmo storage).
- **NAS:** arquivos pela rede (NFS, SMB). **SAN:** **blocos** em rede dedicada (Fibre Channel, iSCSI); o servidor enxerga como disco local.

## 4. Implantação e migração (cutover)

- **Big bang:** troca tudo de uma vez (rápido, arriscado). **Em fases:** por módulo ou unidade. **Paralela:** antigo e novo juntos por um tempo (seguro, caro).
- **Cutover:** o momento da virada. Exige plano de **rollback**, janela combinada, backup antes, validação depois e comunicação aos usuários.

## 5. Na fonte oficial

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

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | O backup incremental copia o que mudou desde o último backup completo. |
| 2 | Para restaurar com diferenciais, bastam o último completo e o último diferencial. |
| 3 | RAID 1 dispensa o backup. |
| 4 | O RPO determina a frequência dos backups. |
| 5 | O RTO é a quantidade máxima de dados que se pode perder. |
| 6 | A BIA vem depois da escolha da estratégia de recuperação. |
| 7 | Um snapshot de VM substitui o backup. |
| 8 | Na SAN, o servidor acessa blocos como se fossem disco local. |
| 9 | A implantação paralela mantém os dois sistemas operando por um período. |
| 10 | Um cutover dispensa plano de rollback se houver backup. |
| 11 | Segundo o CERT.br, deixar a mídia de backup sempre conectada é uma boa prática. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| Teste-se 1 · incremental "desde o último completo" | C | **E** | Incremental = desde o último backup de **qualquer** tipo; "desde o último completo" é o diferencial. |
| Caderno B1-3 · CERT.br: 2 cópias, locais diferentes, mídia desconectada (certeza) | E | **C** | Backup desconectado é o que o ransomware não alcança. |
| Caderno B3-2 · synchronous_commit = off | C | **E** | "off" confirma **antes** de gravar o WAL: mais rápido, pode perder as últimas transações. |
| Caderno B4-3 · PCI passthrough compartilhado entre VMs | C | **E** | Passthrough entrega a placa a **uma** VM; compartilhar exige SR-IOV. |
| Caderno B4-5 · KVM com SO convidado completo, mais pesado que LXC | E | **C** | VM tem kernel próprio; contêiner usa o kernel do host. |
| RPO × RTO (frágil) | — | — | **RPO olha para trás** (quanto dado perco → frequência do backup); **RTO olha para frente** (quanto tempo fico fora → arquitetura de recuperação). |
| NAS × SAN (pediu aprofundamento) | — | — | NAS = **arquivos** pela rede (NFS/SMB), compartilhado; SAN = **blocos** em rede dedicada (FC/iSCSI), o servidor vê como disco local. |

**Caderno:** 24/28 (líquido +20) · 1 erro com certeza · 9 acertos na dúvida. **Quiz do NotebookLM:** 10/12 (errou 1 e 12). O Teste-se desta folha (11 itens) ainda vai ser refeito.

## Amanhã

**19/12 (sábado):** Redes (OSI, TCP/IP, IPv6, VLAN, NAT, VPN, Wi-Fi) + Língua Portuguesa (COREN-PR).
