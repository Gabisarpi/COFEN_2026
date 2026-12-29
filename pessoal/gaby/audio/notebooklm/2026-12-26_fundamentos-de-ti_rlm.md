# Fonte NotebookLM — 26/12/2026 (sábado) — Fundamentos de TI + Raciocínio lógico

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~30 min em **2 Audio Overviews**). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Fundamentos + RLM — 26/12` e faça upload **deste arquivo** (e, se quiser, do PDF do resumo aprofundado do dia em `pessoal/gaby/revisao/2026-12-26_fundamentos-de-ti_rlm/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Arquitetura e sistemas operacionais):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: soma binária, hierarquia de memória e cache, RISC × CISC, barramentos, PCIe, HD × SSD, processo × thread, escalonador, memória virtual e TLB, chamadas de sistema, interrupções e os comandos Linux head, tail, tac, touch, sed, crontab e tar. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (Nuvem e raciocínio lógico):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: IaaS × PaaS × SaaS, características do NIST, hipervisor tipo 1 × 2, IoT e os métodos de conjuntos, sistemas, proporção, probabilidade, permutação e combinação. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Arquitetura e sistemas operacionais

**Por que hoje importa:** fundamentos é o **bloco 1** da P3 e cai em toda prova de TI da Quadrix; RLM dá pontos nos básicos com método. São **46 itens reais**.

### 1. Arquitetura de computadores

- **Binário:** 1 + 1 = 10 (vai 1). Confira convertendo para decimal.
- **Hierarquia de memória:** registradores → cache **L1** (menor e mais rápida) → L2 → L3 → RAM → disco. A cache guarda **cópias** dos dados mais usados; **não** aumenta a RAM.
- **RISC** (instruções simples, tamanho fixo, muitos registradores; ARM) × **CISC** (instruções complexas, várias operações por instrução; x86). **Os dois usam pipeline.**
- **Barramento síncrono:** clock comum. **Assíncrono:** handshaking. **PCIe:** serial, alta velocidade (vídeo, SSD NVMe).
- **HD** é magnético; **SSD** é flash.

### 2. Sistemas operacionais e Linux

- **Processo** (espaço de memória próprio) × **thread** (dentro do processo; **compartilha** memória e recursos; tem pilha e registradores próprios).
- **Escalonador de curto prazo:** escolhe da fila de **prontos** quem usa a CPU.
- **Memória virtual:** tradução pela **MMU** com a **tabela de páginas**, que fica na **RAM** (o **TLB** é a cache das traduções). O SO continua gerenciando.
- **Chamada de sistema:** o jeito de o processo pedir serviço ao kernel. **Interrupção:** o dispositivo avisa a CPU, que executa a rotina do driver.
- **Linux:** dispositivos em **/dev**; só o **root** muda o dono; `head -n 20` (primeiras linhas), `tail` (últimas), `tac` (ao contrário), `touch` (data), `sed` (edita texto), `crontab -e` (agenda; campos *min hora dia mês dia-semana*), `tar -c` cria e `tar -x` extrai.

## PARTE B — Nuvem e raciocínio lógico

### 3. Nuvem, virtualização e IoT

- **IaaS** (o cliente cuida do SO) · **PaaS** (plataforma de desenvolvimento e execução) · **SaaS** (aplicação pronta; o **provedor** atualiza).
- **NIST:** 5 características (sob demanda, amplo acesso, agrupamento, **elasticidade**, serviço medido).
- **Hipervisor tipo 1** (no hardware) × **tipo 2** (sobre um SO: VirtualBox).
- **IoT:** objetos com sensores conectados que coletam e trocam dados.

### 4. Raciocínio lógico: métodos

| Tipo | Método |
|---|---|
| **Três conjuntos** | n(A ∪ B ∪ C) = soma − interseções duplas + tripla |
| **Pontuação** | sistema: acertos + erros = total; pontos = 5a − 3e |
| **Proporção** | litros = distância ÷ rendimento; custo = litros × preço |
| **Probabilidade sem reposição** | o total cai a cada retirada; "superior a" exclui o valor exato |
| **Princípio multiplicativo** | 3 dados de 6 faces = 216 (0 a 5 também são 6 faces) |
| **Permutação** | n! (8! = 40.320) |
| **União de eventos** | P(A ∪ B) = P(A) + P(B) − P(A ∩ B) |
| **Combinação** | C(n, p) = n! ÷ [p!(n − p)!]; pelo menos um = 2ⁿ − 1 |

### 5. Na fonte oficial

- **NIST SP 800-145** ([csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/145/final)): definição de nuvem, 5 características, 3 modelos de serviço e 4 de implantação.
- **Linux man-pages** ([man7.org](https://man7.org/linux/man-pages/)): `head`, `tail`, `tac`, `touch`, `sed`, `crontab`, `tar`, `chown`, `chmod`.
- Arquitetura e SO: Tanenbaum (*Sistemas operacionais modernos*; *Organização estruturada de computadores*) e Stallings (*Arquitetura e organização de computadores*).
