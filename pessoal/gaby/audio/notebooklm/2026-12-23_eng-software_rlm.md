# Fonte NotebookLM — 23/12/2026 — Engenharia de software + Raciocínio lógico

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~30 min em **2 Audio Overviews**: A, engenharia de software, ~16 min; B, arquitetura, POO e RLM, ~14 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Eng. software + RLM — 23/12/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Engenharia de software):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: cascata e o custo da mudança, Kanban com WIP e CFD, requisito funcional × não funcional com exemplos do Cofen, para que servem os diagramas UML, caixa-preta × caixa-branca, dublês em teste unitário e os princípios do ISTQB. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (SOA, REST, Git, POO e raciocínio lógico):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: SOA e ESB, as restrições do REST, git commit × push, os pilares da orientação a objetos, negação e equivalência do condicional, verdade e mentira, média, mediana e moda, probabilidade de eventos independentes e PA. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Engenharia de software

**Por que hoje importa:** engenharia de software cai em toda prova de TI da Quadrix, e RLM vale pontos nos básicos com itens que se resolvem por método. São **41 itens reais**.

### 1. Processos: cascata e Kanban

- **Cascata:** fases em sequência; mudar requisito no fim custa **caro**.
- **Kanban:** visualizar o fluxo · **limitar o WIP por coluna** (expõe gargalos) · medir (lead time, vazão, **CFD**). Não tem sprints nem papéis obrigatórios.

### 2. Requisitos e UML

- **Funcional:** o que o sistema faz. **Não funcional:** como (desempenho, segurança, usabilidade, restrições). "Responder em 3 s" é **não funcional**.
- **UML** é de **modelagem**, não de programação. Casos de uso: atores e serviços, sem a lógica interna. Atividades: fluxo de um processo. Classes: estrutura. Sequência: mensagens no tempo.

### 3. Testes

- **Caixa-preta:** pela especificação. **Caixa-branca:** pela estrutura do código.
- **Unitário:** unidade isolada; **dublês** (mock, stub) são boa prática.
- ISTQB: testar **cedo** barateia; testes mostram **presença** de defeitos, não ausência; teste exaustivo é impossível.

## PARTE B — SOA, REST, Git, POO e raciocínio lógico

### 4. SOA, ESB e REST

- **SOA:** serviços **fracamente acoplados** e reutilizáveis. **ESB:** media, roteia, transforma (acaba com o ponto a ponto).
- **REST:** recursos por **URI**, métodos HTTP padrão (interface uniforme), **stateless** (o servidor não guarda a sessão).

### 5. Git e POO

- `commit` = repositório **local** · `push` = remoto. GitLab = Git + CI/CD + issues + permissões.
- **Encapsulamento** esconde a implementação · **herança** recebe da classe mãe · **polimorfismo** = mesma chamada, comportamento diferente.

### 6. Raciocínio lógico

- **P → Q:** falso só em V → F. Negação: **P e não Q**. Equivalente: **não Q → não P** e **não P ou Q**.
- "Todo A é D" + "x é A" ⇒ x é D. "y é D" não diz se y é A.
- Verdade/mentira: suponha e procure contradição. "X mente" ⇒ quem fala e X são de tipos opostos.
- Média, mediana (n par: média dos dois centrais), moda (pode ser bimodal), amplitude (maior − menor).
- Independentes: multiplique. Exatamente um em dois: 2·p·(1−p). Pelo menos um: 1 − (1−p)ⁿ.
- PA: aₙ = a₁ + (n−1)·r · Sₙ = n·(a₁ + aₙ)/2.

### 7. Na fonte oficial

- **ISTQB CTFL 4.0** ([istqb.org](https://www.istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/)): os **sete princípios** do teste (presença de defeitos, exaustivo impossível, teste antecipado, agrupamento de defeitos, paradoxo do pesticida, depende do contexto, falácia da ausência de erros).
- **OMG, UML 2.5.1** ([omg.org/spec/UML](https://www.omg.org/spec/UML/)): linguagem para **especificar, visualizar, construir e documentar** artefatos de sistemas.
- **Fielding (2000), cap. 5** ([dissertação](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)): restrições do REST, entre elas cliente-servidor, **stateless**, cache e **interface uniforme**.
- **The Official Kanban Guide** ([kanban.university](https://kanban.university/kanban-guide/)): visualizar, **limitar o WIP**, gerenciar ativamente os itens em andamento e melhorar o fluxo.
- **SWEBOK v4 (IEEE)**: requisitos funcionais × não funcionais e o custo crescente da mudança.
- **Documentação do Git** ([git-scm.com/docs](https://git-scm.com/docs)): `git commit` grava no repositório local; `git push` atualiza as referências remotas.
