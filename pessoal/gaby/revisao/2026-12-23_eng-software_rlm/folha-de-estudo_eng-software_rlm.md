# Revisão — 23/12/2026 (quarta) — Engenharia de software + Raciocínio lógico

**Tags:** `esp.tic.engsw` · `basicos.rlm`  
**PDF:** `pessoal/gaby/revisao/2026-12-23_eng-software_rlm/folha-de-estudo_eng-software_rlm.pdf` (gabarito do "Teste-se": `gabarito-do-teste-se_eng-software_rlm.pdf`, na mesma pasta)  
**Áudio:** `pessoal/gaby/audio/notebooklm/2026-12-23_eng-software_rlm.md`  
**Flashcards:** `pessoal/gaby/flashcards/2026-12-23_eng-software_rlm_anki.tsv` (Anki/Quizlet) e `2026-12-23_eng-software_rlm_notebooklm.md`  
**Caderno C/E (44 itens, 41 reais da Quadrix):** `pessoal/gaby/simulados/gerados/2026-12-23_eng-software_rlm/` · [abrir](https://claude.ai/artifact/3GtWWEHp9UcRysgyr1bq5B)  
**Fonte oficial:** ISTQB CTFL 4.0, OMG UML 2.5.1, Fielding (REST), Official Kanban Guide, SWEBOK v4, documentação do Git.



## Roteiro do dia (5 h)

| Tempo | O quê |
|-------|-------|
| 0:00–0:15 | **Revisão espaçada:** Anki |
| 0:15–1:00 | Ler as seções 1 a 5 e 7 |
| 1:00–2:15 | Caderno: E1 a E5 (25 itens) |
| 2:15–2:30 | Pausa |
| 2:30–3:00 | Ler a seção 6 (RLM) com papel e lápis |
| 3:00–4:00 | Caderno: L1 a L6 (19 itens), fazendo as contas antes de responder |
| 4:00–5:00 | "Teste-se" · gabarito · erros · baixar o resultado · flashcards |

**Dia mínimo (se faltar tempo, ~1 h):** Anki · seções 2, 3 e 6 · núcleos E2, E3, L1 e L4 · caderno · Teste-se.

Na dúvida real, deixe em branco: na Quadrix, cada erro anula um acerto.

## Passo a passo do dia (o que fazer, em ordem, e onde)

**Antes (fora das 2 h, quando puder):** no **NotebookLM**, crie o notebook "Eng. software + RLM — 23/12", adicione a fonte `2026-12-23_eng-software_rlm.md` (pasta `audio/notebooklm/`) e gere os áudios em **Studio → Resumo em áudio → Personalizar**, colando o Prompt A e depois o Prompt B.

| # | Passo | Onde | Como |
|---|-------|------|------|
| 1 | **Revisão espaçada** (10 min) | Anki | Responda de cabeça antes de virar |
| 2 | **Ler a folha** | Este PDF | Sublinhe listas, números e "quem faz o quê" |
| 3 | **Caderno** | [Painel](https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a) → card de 23/12 → link do caderno | Marque C, E ou branco **e** a confiança; leia a resolução logo depois |
| 4 | **Teste-se** | Fim deste PDF + `gabarito-do-teste-se_eng-software_rlm.pdf` | Responda num papel, sem olhar a folha; depois confira |
| 5 | **Baixar o resultado do caderno** | Caderno → **Baixar arquivo** | Me diga "salve meu resultado" |
| 6 | **Âncoras dos erros** + placar do Teste-se | Painel → card de 23/12 → nota | Uma frase por erro |
| 7 | **Marcar Feito** | Painel → card de 23/12 → **Feito** | Corrija as horas se precisar |
| 8 | **Importar os flashcards** | Anki: *Arquivo → Importar* `2026-12-23_eng-software_rlm_anki.tsv` · NotebookLM: fonte `2026-12-23_eng-software_rlm_notebooklm.md` → Studio → Flashcards → Personalizar | Só importar; a revisão é no dia seguinte |

**Por que hoje importa:** engenharia de software cai em toda prova de TI da Quadrix, e RLM vale pontos nos básicos com itens que se resolvem por método. São **41 itens reais**.

## 1. Processos: cascata e Kanban

- **Cascata:** fases em sequência; mudar requisito no fim custa **caro**.
- **Kanban:** visualizar o fluxo · **limitar o WIP por coluna** (expõe gargalos) · medir (lead time, vazão, **CFD**). Não tem sprints nem papéis obrigatórios.

## 2. Requisitos e UML

- **Funcional:** o que o sistema faz. **Não funcional:** como (desempenho, segurança, usabilidade, restrições). "Responder em 3 s" é **não funcional**.
- **UML** é de **modelagem**, não de programação. Casos de uso: atores e serviços, sem a lógica interna. Atividades: fluxo de um processo. Classes: estrutura. Sequência: mensagens no tempo.

## 3. Testes

- **Caixa-preta:** pela especificação. **Caixa-branca:** pela estrutura do código.
- **Unitário:** unidade isolada; **dublês** (mock, stub) são boa prática.
- ISTQB: testar **cedo** barateia; testes mostram **presença** de defeitos, não ausência; teste exaustivo é impossível.

## 4. SOA, ESB e REST

- **SOA:** serviços **fracamente acoplados** e reutilizáveis. **ESB:** media, roteia, transforma (acaba com o ponto a ponto).
- **REST:** recursos por **URI**, métodos HTTP padrão (interface uniforme), **stateless** (o servidor não guarda a sessão).

## 5. Git e POO

- `commit` = repositório **local** · `push` = remoto. GitLab = Git + CI/CD + issues + permissões.
- **Encapsulamento** esconde a implementação · **herança** recebe da classe mãe · **polimorfismo** = mesma chamada, comportamento diferente.

## 6. Raciocínio lógico

- **P → Q:** falso só em V → F. Negação: **P e não Q**. Equivalente: **não Q → não P** e **não P ou Q**.
- "Todo A é D" + "x é A" ⇒ x é D. "y é D" não diz se y é A.
- Verdade/mentira: suponha e procure contradição. "X mente" ⇒ quem fala e X são de tipos opostos.
- Média, mediana (n par: média dos dois centrais), moda (pode ser bimodal), amplitude (maior − menor).
- Independentes: multiplique. Exatamente um em dois: 2·p·(1−p). Pelo menos um: 1 − (1−p)ⁿ.
- PA: aₙ = a₁ + (n−1)·r · Sₙ = n·(a₁ + aₙ)/2.

## 7. Na fonte oficial

- **ISTQB CTFL 4.0** ([istqb.org](https://www.istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/)): os **sete princípios** do teste (presença de defeitos, exaustivo impossível, teste antecipado, agrupamento de defeitos, paradoxo do pesticida, depende do contexto, falácia da ausência de erros).
- **OMG, UML 2.5.1** ([omg.org/spec/UML](https://www.omg.org/spec/UML/)): linguagem para **especificar, visualizar, construir e documentar** artefatos de sistemas.
- **Fielding (2000), cap. 5** ([dissertação](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)): restrições do REST, entre elas cliente-servidor, **stateless**, cache e **interface uniforme**.
- **The Official Kanban Guide** ([kanban.university](https://kanban.university/kanban-guide/)): visualizar, **limitar o WIP**, gerenciar ativamente os itens em andamento e melhorar o fluxo.
- **SWEBOK v4 (IEEE)**: requisitos funcionais × não funcionais e o custo crescente da mudança.
- **Documentação do Git** ([git-scm.com/docs](https://git-scm.com/docs)): `git commit` grava no repositório local; `git push` atualiza as referências remotas.

## Teste-se (C/E em uma linha) — gabarito no PDF separado

| # | Afirmação |
|---|---|
| 1 | Na cascata, mudar requisitos em fases avançadas custa pouco. |
| 2 | No Kanban, o limite de WIP evidencia gargalos. |
| 3 | Tempo de resposta máximo é requisito funcional. |
| 4 | UML é linguagem de programação. |
| 5 | Testes unitários podem usar mocks. |
| 6 | Testes bem planejados provam a ausência de defeitos. |
| 7 | No ESB, os serviços se comunicam ponto a ponto. |
| 8 | O REST é stateless. |
| 9 | O git commit envia as alterações ao remoto. |
| 10 | A negação de 'Se P, então Q' é 'P e não Q'. |
| 11 | Um conjunto bimodal não tem moda. |
| 12 | Em dois eventos independentes com p = 0,2, a chance de exatamente um é 16%. |

## Meus erros do dia

| Item/tema | Eu marquei | Certo | Âncora (1 frase) |
|-----------|------------|-------|------------------|
| | | | |

## Amanhã

**24/12 (quinta):** Língua Portuguesa + Inglês + P3 Scrum.
