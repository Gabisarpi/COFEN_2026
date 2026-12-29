# Resumo aprofundado — 25/12 · Testes de software (níveis, tipos, técnicas e processo) + revisão de LGPD e Lei 9.784

> **Prova:** P3 (engenharia de software: testes) e P2 (LGPD e processo administrativo).
> **Fontes oficiais usadas:** ISTQB, *Certified Tester Foundation Level Syllabus* v4.0 (2023) ([istqb.org](https://www.istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/)); IEEE Computer Society, *SWEBOK v4*, área de teste de software; ISO/IEC/IEEE 29119 (processos e documentação de teste); Lei nº 13.709/2018 ([Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)); Lei nº 9.784/1999 ([Planalto](https://www.planalto.gov.br/ccivil_03/leis/l9784.htm)).
> **Ligação:** princípios de teste e caixa-preta × caixa-branca no resumo de 23/12; LGPD completa em 02/12; Lei 9.784 completa em 01/12.

## 1. Por que testar e os conceitos básicos

- **Erro** (engano humano) → **defeito** (*bug*, falha no código ou no documento) → **falha** (comportamento errado em execução). Nem todo defeito vira falha.
- **Verificação:** o produto está de acordo com a especificação? ("construímos certo?"). **Validação:** atende à necessidade do usuário? ("construímos a coisa certa?").
- **Teste × depuração:** testar **revela** falhas; depurar (*debugging*) **localiza e corrige** o defeito.
- **Garantia da qualidade** (processo, prevenção) × **controle de qualidade** (produto, detecção; o teste é uma forma de controle).

## 2. Os sete princípios (ISTQB)

1. O teste mostra a **presença** de defeitos, não a ausência.
2. Teste **exaustivo** é impossível (exceto em casos triviais): priorize por **risco**.
3. **Teste antecipado** (*shift left*) economiza tempo e dinheiro.
4. Os defeitos se **agrupam** (poucos módulos concentram a maioria).
5. Os testes se **desgastam** (paradoxo do pesticida): repetir os mesmos casos deixa de achar defeitos novos.
6. O teste **depende do contexto** (um sistema médico × um site institucional).
7. **Falácia da ausência de defeitos:** sistema sem defeitos ainda pode não atender ao usuário.

## 3. Níveis de teste

| Nível | Objeto | Base de teste | Quem | Ambiente |
|---|---|---|---|---|
| **Componente** (unitário) | função, classe, módulo isolado | projeto detalhado, código | **desenvolvedores**; muitas vezes com **TDD** | dublês (**mock, stub, driver**) substituem dependências |
| **Integração de componentes** | **interfaces** entre componentes | arquitetura, diagramas de sequência | desenvolvedores | integração contínua |
| **Integração de sistemas** | interfaces com **outros sistemas** e serviços externos (APIs) | contratos de interface | testadores | ambiente próximo da produção |
| **Sistema** | o sistema inteiro, **de ponta a ponta** | **requisitos** funcionais e não funcionais | **equipe de teste independente** | ambiente de teste representativo |
| **Aceitação** | se atende ao **negócio** e está pronto para uso | requisitos de negócio, contratos, normas | **usuários, clientes, operadores** | ambiente do usuário ou de homologação |

**Tipos de aceitação:** do **usuário** (UAT) · **operacional** (backup, recuperação, manutenção) · **contratual** e **regulatória** (cumpre o contrato ou a lei?) · **alfa** (no ambiente do **fornecedor**) · **beta** (no ambiente do **usuário**).

**Estratégias de integração:** **incremental** (de cima para baixo, com *stubs*; de baixo para cima, com *drivers*) × **big bang** (tudo de uma vez, difícil localizar o defeito).

**Modelo em V:** cada fase de desenvolvimento tem um nível de teste correspondente (requisitos ↔ aceitação; projeto do sistema ↔ sistema; arquitetura ↔ integração; projeto detalhado ↔ componente). Os testes são **planejados cedo**, em paralelo.

**Pirâmide de testes:** muitos testes **unitários** (rápidos e baratos) na base, menos de **integração/serviço** no meio e poucos de **interface/ponta a ponta** no topo.

## 4. Tipos de teste

| Tipo | O que avalia |
|---|---|
| **Funcional** | **o que** o sistema faz |
| **Não funcional** | **como** faz: desempenho, carga, estresse, usabilidade, segurança, compatibilidade, confiabilidade, portabilidade (ISO/IEC 25010) |
| **Caixa-branca** (estrutural) | a estrutura interna (cobertura de comandos e de decisões) |
| **De confirmação** (reteste) | se o **defeito corrigido** foi mesmo corrigido |
| **De regressão** | se a mudança causou **efeitos indesejados** em partes que funcionavam; forte candidato à **automação** |

- **Teste de carga** (comportamento com a carga esperada) × **estresse** (além do limite, até quebrar) × **desempenho** (tempo de resposta, vazão).
- **Teste de fumaça** (*smoke test*): verificação rápida de que o essencial funciona antes de testes mais profundos.

## 5. Teste estático × dinâmico

- **Estático:** examina o produto **sem executar** o código: revisões (informal, acompanhamento, revisão técnica, **inspeção**, a mais formal) e **análise estática** por ferramenta (complexidade, padrões de código, vulnerabilidades). Pode ser feito em **requisitos** e documentos, antes de existir código.
- **Dinâmico:** **executa** o software.

## 6. Técnicas de projeto de teste

- **Caixa-preta:** **partição de equivalência** (um valor por classe válida ou inválida) · **análise de valor-limite** (testar nas bordas: para idade de 18 a 60, testar 17, 18, 60, 61) · **tabela de decisão** (combinações de condições) · **transição de estados**.
- **Caixa-branca:** cobertura de **comandos** (cada linha executada) e de **decisões** (cada saída verdadeira e falsa). 100% de decisões garante 100% de comandos, mas o contrário não.
- **Baseadas na experiência:** suposição de erro, teste **exploratório**, listas de verificação.

## 7. Processo de teste e abordagens ágeis

- **Atividades:** planejamento → monitoramento e controle → análise → modelagem → implementação → execução → conclusão.
- **TDD** (desenvolvimento guiado por testes): escrever o teste → vê-lo falhar → escrever o código mínimo → refatorar. **BDD:** cenários em linguagem do negócio (Dado / Quando / Então). **ATDD:** critérios de aceitação viram testes.
- **DevOps e CI/CD:** testes automatizados rodam a cada *commit*; falha na regressão bloqueia a entrega.

## 8. Revisão de LGPD e Lei 9.784 (pontos novos do caderno)

**LGPD**

- **Alcance (art. 3º):** qualquer operação de tratamento por pessoa **natural ou jurídica**, de direito **público ou privado**, realizada no Brasil, que vise oferta de bens ou serviços no Brasil ou cujos dados tenham sido coletados no Brasil.
- **Finalidade** (propósitos legítimos, específicos, explícitos e informados) · **adequação** (compatibilidade com as finalidades) · **necessidade** (mínimo necessário).
- **Término do tratamento (art. 15)** e **eliminação (art. 16):** os dados são eliminados após o término, **autorizada a conservação** para: **cumprimento de obrigação legal ou regulatória** do controlador; estudo por órgão de pesquisa (anonimizado sempre que possível); transferência a terceiro, respeitada a lei; uso exclusivo do controlador, vedado o acesso por terceiro, desde que **anonimizados**.
- **Transferência internacional (art. 33):** permitida, entre outras hipóteses, para países ou organismos com **grau de proteção adequado**, com garantias contratuais, com consentimento específico e destacado, para cooperação jurídica internacional, para proteger a vida, entre outras.
- **ANPD:** fiscaliza agentes **públicos e privados**; desde 2026, **Agência** Nacional de Proteção de Dados (Lei 15.352/2026).

**Lei 9.784**

- **Forma (art. 22):** os atos **não dependem de forma determinada**, salvo **exigência legal**; devem ser escritos, em vernáculo, com data, local e assinatura; reconhecimento de firma só em caso de **dúvida de autenticidade**; autenticação de documentos pelo próprio órgão.
- **Intimação (art. 26):** com antecedência mínima de **3 dias úteis**; de interessados **indeterminados, desconhecidos ou com domicílio indefinido**, por **publicação oficial** (§ 4º); a intimação irregular é suprida pelo **comparecimento** do administrado (§ 5º).
- **Alegações finais (art. 44):** até **10 dias** depois de encerrada a instrução.
- **Impedimento (art. 18)** × **suspeição (art. 20):** participar (o servidor, o cônjuge, companheiro ou parente até o 3º grau) como **perito, testemunha ou representante** = **impedimento**; **amizade íntima ou inimizade notória** = **suspeição**.
- **Contraditório e ampla defesa:** princípios do art. 2º e garantia da Constituição (art. 5º, LV) em todo processo administrativo com litigantes ou acusados.

## 9. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| o teste de integração testa cada função isoladamente | isso é o **componente**; integração testa **interfaces** |
| a aceitação é feita pelos desenvolvedores para achar defeitos de código | é feita por **usuários e clientes** para validar o **negócio** |
| o teste de sistema cobre só requisitos funcionais | cobre **funcionais e não funcionais** |
| regressão = reexecutar só o teste do defeito | isso é **confirmação** |
| teste alfa ocorre no cliente | **alfa no fornecedor**, beta no usuário |
| unitários dispensam automação | são os **mais automatizados** |
| teste estático exige executar o código | **não executa** |
| eliminar dados é absoluto, sem exceção | o **art. 16** permite conservar |
| a Administração pode exigir forma sem lei | **forma livre**, salvo lei |
| cônjuge testemunha = suspeição | **impedimento** |

## 10. Quadro de memorização

- **Componente → integração → sistema → aceitação**; no V, cada fase tem seu teste.
- **Integração = interfaces · sistema = requisitos · aceitação = negócio.**
- **Alfa em casa (fornecedor) · beta na rua (usuário).**
- **Confirmação = sumiu o defeito? · regressão = quebrou outra coisa?**
- **Estático não executa · dinâmico executa.** **Valor-limite: teste nas bordas.**
- **LGPD art. 16: pode conservar por obrigação legal.** **Lei 9.784 art. 22: forma livre, salvo lei.**

## Fontes

- ISTQB, *Certified Tester Foundation Level Syllabus* v4.0: <https://www.istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/>
- IEEE Computer Society, *SWEBOK Guide* v4.0, capítulo de teste de software: <https://www.computer.org/education/bodies-of-knowledge/software-engineering>
- ISO/IEC/IEEE 29119 (teste de software) e ISO/IEC 25010 (modelo de qualidade).
- Lei nº 13.709/2018: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>
- Lei nº 9.784/1999: <https://www.planalto.gov.br/ccivil_03/leis/l9784.htm>
