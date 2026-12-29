# Revisão — 26/12/2026 (sábado) — Fundamentos de TI + Raciocínio lógico

**Tags:** `esp.tic.fundamentos` · `basicos.rlm`  
**PDF:** `pessoal/gaby/revisao/2026-12-26_fundamentos-de-ti_rlm/folha-de-estudo_fundamentos-de-ti_rlm.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_fundamentos-de-ti_rlm.pdf`, na mesma pasta)  
**Resumo aprofundado:** `pessoal/gaby/revisao/2026-12-26_fundamentos-de-ti_rlm/resumo-aprofundado_fundamentos-de-ti_rlm.pdf` (mais completo que esta folha, com as fontes oficiais)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-26_fundamentos-de-ti_rlm.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-26_fundamentos-de-ti_rlm_anki.tsv` (Anki/Quizlet) e `2026-12-26_fundamentos-de-ti_rlm_notebooklm.md`  
**Caderno C/E (48 itens, 46 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-26_fundamentos-de-ti_rlm/` · [abrir](https://claude.ai/artifact/S4XukDEQiLKuwyM3UmR3za)  
**Fonte oficial:** NIST SP 800-145; Linux man-pages; Tanenbaum; Stallings.

## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki |
| 0:15–0:50 | Ler as seções 1 a 3 |
| 0:50–2:15 | Caderno: F1, F2 e F3 (27 itens) |
| 2:15–2:30 | Pausa |
| 2:30–3:00 | Ler a seção 4 com papel e lápis |
| 3:00–4:15 | Caderno: M1 a M7 (21 itens), fazendo a conta antes de marcar |
| 4:15–5:00 | "Teste-se" · gabarito · erros · baixar o resultado · flashcards |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 1, 2 e 4 · núcleos F2, M1 e M6 · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora do horário, quando puder):** no **NotebookLM**, crie o notebook "Fundamentos + RLM — 26/12", adicione a fonte `2026-12-26_fundamentos-de-ti_rlm.md` (pasta `audio/notebooklm/`) e, se quiser, o PDF do resumo aprofundado; gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Aprofundar** | `resumo-aprofundado_fundamentos-de-ti_rlm.pdf` | Leia as partes em que a folha não bastou |
| 4 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 26/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 5 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_fundamentos-de-ti_rlm.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 6 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 7 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 26/12 → nota | Uma frase por erro |
| 8 | **Marcar Feito** | Painel → card de 26/12 → **Feito** | Corrija as horas se precisar |
| 9 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-26_fundamentos-de-ti_rlm_anki.tsv` · NotebookLM: fonte `2026-12-26_fundamentos-de-ti_rlm_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** fundamentos é o **bloco 1** da P3 e cai em toda prova de TI da Quadrix; RLM dá pontos nos básicos com método. São **46 itens reais**.

## 1. Arquitetura de computadores

- **Binário:** 1 + 1 = 10 (vai 1). Confira convertendo para decimal.
- **Hierarquia de memória:** registradores → cache **L1** (menor e mais rápida) → L2 → L3 → RAM → disco. A cache guarda **cópias** dos dados mais usados; **não** aumenta a RAM.
- **RISC** (instruções simples, tamanho fixo, muitos registradores; ARM) × **CISC** (instruções complexas, várias operações por instrução; x86). **Os dois usam pipeline.**
- **Barramento síncrono:** clock comum. **Assíncrono:** handshaking. **PCIe:** serial, alta velocidade (vídeo, SSD NVMe).
- **HD** é magnético; **SSD** é flash.

## 2. Sistemas operacionais e Linux

- **Processo** (espaço de memória próprio) × **thread** (dentro do processo; **compartilha** memória e recursos; tem pilha e registradores próprios).
- **Escalonador de curto prazo:** escolhe da fila de **prontos** quem usa a CPU.
- **Memória virtual:** tradução pela **MMU** com a **tabela de páginas**, que fica na **RAM** (o **TLB** é a cache das traduções). O SO continua gerenciando.
- **Chamada de sistema:** o jeito de o processo pedir serviço ao kernel. **Interrupção:** o dispositivo avisa a CPU, que executa a rotina do driver.
- **Linux:** dispositivos em **/dev**; só o **root** muda o dono; `head -n 20` (primeiras linhas), `tail` (últimas), `tac` (ao contrário), `touch` (data), `sed` (edita texto), `crontab -e` (agenda; campos *min hora dia mês dia-semana*), `tar -c` cria e `tar -x` extrai.

## 3. Nuvem, virtualização e IoT

- **IaaS** (o cliente cuida do SO) · **PaaS** (plataforma de desenvolvimento e execução) · **SaaS** (aplicação pronta; o **provedor** atualiza).
- **NIST:** 5 características (sob demanda, amplo acesso, agrupamento, **elasticidade**, serviço medido).
- **Hipervisor tipo 1** (no hardware) × **tipo 2** (sobre um SO: VirtualBox).
- **IoT:** objetos com sensores conectados que coletam e trocam dados.

## 4. Raciocínio lógico: métodos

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

## 5. Na fonte oficial

- **NIST SP 800-145** ([csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/145/final)): definição de nuvem, 5 características, 3 modelos de serviço e 4 de implantação.
- **Linux man-pages** ([man7.org](https://man7.org/linux/man-pages/)): `head`, `tail`, `tac`, `touch`, `sed`, `crontab`, `tar`, `chown`, `chmod`.
- Arquitetura e SO: Tanenbaum (*Sistemas operacionais modernos*; *Organização estruturada de computadores*) e Stallings (*Arquitetura e organização de computadores*).

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | A cache L1 é maior e mais lenta que a L3. |
| 2 | A cache amplia a capacidade da RAM. |
| 3 | A arquitetura RISC não usa pipeline. |
| 4 | O barramento assíncrono usa handshaking. |
| 5 | Threads do mesmo processo compartilham o espaço de endereçamento. |
| 6 | A tabela de páginas fica só nos registradores da CPU. |
| 7 | No Linux, o usuário com permissão de escrita pode mudar o dono do arquivo. |
| 8 | O comando tac altera a data de modificação. |
| 9 | No SaaS, o provedor atualiza a aplicação. |
| 10 | VirtualBox é hipervisor tipo 1. |
| 11 | Três dados numerados de 0 a 5 têm 125 resultados. |
| 12 | C(6, 3) = 20. |
| 13 | Com 6 nichos, há 61 formas de acender pelo menos uma tocha. |
| 14 | P(A ou B) = P(A) + P(B) − P(A e B). |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| | | | |

## Amanhã

**27/12 (domingo):** bloco técnico de 40 C/E (BD, eng. de software, fundamentos) em modo prova + discursiva real do CRP-SP (otimização de consultas).
