# Resumo aprofundado — 23/12 · Engenharia de software (processos, requisitos, UML, testes, arquitetura, Git, orientação a objetos) + Raciocínio lógico-matemático

> **Prova:** P3 (engenharia de software) e P1 (raciocínio lógico e matemática).
> **Fontes oficiais usadas:** IEEE Computer Society, *SWEBOK v4* ([computer.org](https://www.computer.org/education/bodies-of-knowledge/software-engineering)); ISTQB, programa *Certified Tester Foundation Level* 4.0 ([istqb.org](https://www.istqb.org)); OMG, especificação **UML 2.5.1** ([omg.org/spec/UML](https://www.omg.org/spec/UML/)); *The Official Kanban Guide* (Kanban University); Fielding (2000), cap. 5, estilo REST; documentação oficial do Git ([git-scm.com/docs](https://git-scm.com/docs)). Scrum está no resumo de **14/12**.

## 1. Processos de software

| Modelo | Ideia | Ponto forte | Ponto fraco |
|---|---|---|---|
| **Cascata** | fases em sequência: requisitos → projeto → implementação → testes → implantação | previsível, documentado | **mudança tardia custa caro** |
| **Incremental** | entrega em partes funcionais | valor cedo | precisa de arquitetura estável |
| **Espiral** (Boehm) | ciclos guiados por **análise de riscos** | trata risco | complexo |
| **Prototipação** | protótipo para esclarecer requisitos | reduz incerteza | protótipo vira produto sem qualidade |
| **Ágil** (Scrum, XP, Kanban) | iterações curtas, feedback contínuo | adapta-se à mudança | exige cliente próximo |

- **Manifesto Ágil** (2001): **indivíduos e interações** mais que processos e ferramentas; **software em funcionamento** mais que documentação abrangente; **colaboração com o cliente** mais que negociação de contratos; **responder a mudanças** mais que seguir um plano. Os itens da direita **também têm valor**.
- **XP:** programação em par, TDD, integração contínua, refatoração, pequenas entregas. **Não tem Scrum Master** (isso é do Scrum).
- **Kanban:** **visualizar** o fluxo, **limitar o WIP** (trabalho em andamento) **por coluna**, gerenciar o fluxo e melhorar. **CFD** (diagrama de fluxo cumulativo) mostra gargalos e tendências. **Não** prescreve sprints nem papéis.
- **DevOps e CI/CD:** integração contínua (cada mudança é integrada e testada automaticamente), entrega e implantação contínuas.

## 2. Requisitos

| Tipo | Pergunta | Exemplo |
|---|---|---|
| **Funcional** | **o que** o sistema faz | emitir certidão de regularidade |
| **Não funcional** | **como**: qualidade e restrições | responder em até 3 s; acessibilidade; aderência à LGPD; disponibilidade de 99,5% |

- **Engenharia de requisitos:** elicitação (entrevistas, workshops, observação, prototipação) → análise → especificação → **validação** → gerenciamento de mudanças (com **rastreabilidade**).
- **Histórias de usuário** (ágil): "Como [papel], quero [ação], para [benefício]", com **critérios de aceitação**.

## 3. UML 2.5.1 (OMG)

UML é linguagem de **modelagem** (especificar, visualizar, construir e documentar sistemas), **não** de programação.

| Estruturais | Comportamentais |
|---|---|
| **classes**, objetos, componentes, **implantação**, pacotes | **casos de uso**, **atividades**, máquina de **estados** |
| | de interação: **sequência**, comunicação, tempo, visão geral |

- **Casos de uso:** **atores** externos e os **serviços** que o sistema lhes oferece, sem a lógica interna. Relações **include** (sempre executa) e **extend** (opcional, condicional).
- **Atividades:** **fluxo de controle** de um processo, com decisões e paralelismo (parecido com fluxograma).
- **Sequência:** troca de **mensagens** entre objetos ao longo do **tempo**.
- **Classes:** atributos, métodos e relações: **associação**, **agregação** (parte pode existir sozinha), **composição** (parte morre com o todo), **herança** (generalização).

## 4. Testes (ISTQB CTFL 4.0)

- **Sete princípios:** testes mostram a **presença** de defeitos, não a ausência · teste **exaustivo é impossível** · **testar cedo** economiza · defeitos se **agrupam** · testes se **desgastam** (paradoxo do pesticida) · teste **depende do contexto** · a **ausência de defeitos é uma falácia** (sistema sem defeito pode não atender ao usuário).
- **Níveis:** **unitário** (componente isolado, com **dublês**: mock, stub) · **integração** · **sistema** · **aceitação** (usuário; alfa e beta).
- **Caixa-preta** (pela especificação: **partição de equivalência**, **valor-limite**, tabela de decisão) × **caixa-branca** (pelo código: cobertura de **comandos** e de **decisões**).
- **Teste de regressão:** confere se a mudança quebrou o que funcionava. **TDD:** escrever o teste antes do código.
- **Verificação** (construímos certo, conforme a especificação?) × **validação** (construímos a coisa certa, conforme a necessidade?).

## 5. Arquitetura e integração

- **SOA:** serviços **fracamente acoplados** e **reutilizáveis**, com contrato definido. **ESB:** barramento que **media, roteia e transforma** mensagens, acabando com o emaranhado ponto a ponto.
- **Microsserviços:** serviços pequenos, implantados de forma independente, cada um com seus dados.
- **REST** (Fielding, 2000): recursos identificados por **URI**; **interface uniforme** (GET lê, POST cria, PUT substitui, PATCH altera parte, DELETE remove); **stateless** (cada requisição traz tudo; o servidor não guarda a sessão); cliente-servidor; cache; sistema em camadas.
- **Códigos HTTP:** **2xx** sucesso (200 OK, 201 Created) · **3xx** redirecionamento · **4xx** erro do **cliente** (400, 401 não autenticado, 403 proibido, 404 não encontrado) · **5xx** erro do **servidor** (500, 503).
- **JSON** (pares chave-valor e listas) e **XML**: formatos de troca de dados.

## 6. Git e orientação a objetos

- **Git** é **distribuído**. `git add` (área de preparação) → `git commit` (grava no repositório **local**) → `git push` (envia ao **remoto**); `git pull` = `fetch` + `merge`. `git branch` e `git merge` para ramificar e juntar.
- **GitLab/GitHub:** repositórios + **CI/CD** + issues + controle de permissões.
- **Orientação a objetos:** **classe** (molde) e **objeto** (instância); **encapsulamento** (esconder a implementação, expor uma interface); **herança** (a filha recebe da mãe); **polimorfismo** (a mesma mensagem, comportamentos diferentes, por **sobrescrita** ou sobrecarga); **abstração**.

## 7. Raciocínio lógico

### Lógica proposicional

| P | Q | P ∧ Q | P ∨ Q | P → Q | P ↔ Q |
|---|---|---|---|---|---|
| V | V | V | V | V | V |
| V | F | F | V | **F** | F |
| F | V | F | V | V | F |
| F | F | F | F | V | V |

- **Negações:** ~(P ∧ Q) ≡ ~P ∨ ~Q · ~(P ∨ Q) ≡ ~P ∧ ~Q (**De Morgan**) · **~(P → Q) ≡ P ∧ ~Q**.
- **Equivalências do condicional:** P → Q ≡ **~Q → ~P** (contrapositiva) ≡ **~P ∨ Q**. A **recíproca** (Q → P) **não** é equivalente.
- **Quantificadores:** negação de "**todo** A é B" = "**algum** A **não** é B"; negação de "**nenhum** A é B" = "**algum** A é B".
- **Verdade e mentira:** suponha e procure contradição; quem diz "X mente" é de tipo **oposto** ao de X.

### Matemática que cai

- **Estatística:** **média** (soma ÷ quantidade) · **mediana** (valor central dos dados **ordenados**; com n par, média dos dois centrais) · **moda** (mais frequente; pode haver duas: **bimodal**) · **amplitude** (maior − menor).
- **Probabilidade:** P = casos favoráveis ÷ possíveis. Independentes: **multiplica**. "**Pelo menos um**" = 1 − P(nenhum). "Exatamente um em dois" = 2 · p · (1 − p).
- **Contagem:** permutação **n!** · arranjo (ordem importa) **n!/(n−p)!** · combinação (ordem não importa) **n!/[p!(n−p)!]**.
- **PA:** aₙ = a₁ + (n − 1)·r · Sₙ = n·(a₁ + aₙ)/2. **PG:** aₙ = a₁·qⁿ⁻¹.
- **Porcentagem:** aumento de x% = multiplicar por (1 + x/100); aumentos sucessivos **multiplicam**, não somam.
- **Conjuntos:** n(A ∪ B) = n(A) + n(B) − n(A ∩ B); com três conjuntos, use o **diagrama de Venn** começando pela interseção dos três.

## 8. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| na cascata, mudança tardia tem impacto reduzido | impacto **alto** |
| o Kanban exige sprints e Scrum Master | **não** prescreve |
| tempo de resposta é requisito funcional | **não funcional** |
| UML é linguagem de programação | **modelagem** |
| teste unitário não pode usar mocks | **pode** e deve isolar |
| bons testes provam a ausência de defeitos | mostram a **presença** |
| no ESB os serviços falam ponto a ponto | pelo **barramento** |
| REST guarda estado no servidor | **stateless** |
| git commit envia ao remoto | commit é **local**; **push** envia |
| polimorfismo é herdar métodos | isso é **herança** |
| negação de "se P, então Q" é "se não P, então não Q" | **P e não Q** |
| conjunto bimodal não tem moda | tem **duas** |

## 9. Quadro de memorização

- **Ágil:** pessoas, software funcionando, colaboração, resposta à mudança.
- **Kanban: visualizar + limitar WIP + medir fluxo (CFD).**
- **Funcional = o quê · não funcional = como.**
- **UML modela.** Casos de uso = atores; atividades = fluxo; sequência = mensagens no tempo.
- **ISTQB: presença, não ausência · exaustivo impossível · teste cedo.**
- **REST stateless · 4xx cliente · 5xx servidor.** **commit local · push remoto.**
- **~(P → Q) = P ∧ ~Q · P → Q = ~Q → ~P.**

## Fontes

- IEEE Computer Society, *SWEBOK Guide* v4.0: <https://www.computer.org/education/bodies-of-knowledge/software-engineering>
- ISTQB, *Certified Tester Foundation Level Syllabus* v4.0: <https://www.istqb.org>
- OMG, *Unified Modeling Language* 2.5.1: <https://www.omg.org/spec/UML/>
- Kanban University, *The Official Kanban Guide*: <https://kanban.university/kanban-guide/>
- Fielding, R. T., *Architectural Styles and the Design of Network-based Software Architectures* (2000), cap. 5: <https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm>
- *Manifesto para Desenvolvimento Ágil de Software*: <https://agilemanifesto.org/iso/ptbr/manifesto.html>
- Git, documentação oficial: <https://git-scm.com/docs>
