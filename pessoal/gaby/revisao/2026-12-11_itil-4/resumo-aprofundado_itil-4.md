# Resumo aprofundado — 11/12 · ITIL 4 (gerenciamento de serviços de TI)

> **Prova:** P3 (governança e gestão de serviços de TI).
> **Fontes oficiais usadas:** AXELOS/PeopleCert, *ITIL Foundation: ITIL 4 Edition* (2019) e glossário oficial do ITIL 4; para comparação, *ITIL 2011* (ciclo de vida). As publicações ITIL são pagas; as definições abaixo estão parafraseadas.
> **Ligação com outros dias:** incidente × problema × requisição (27/11) e SLA × OLA × UC (10/12).

## 1. Por que este assunto cai

O cargo 407 inclui suporte ao Sistema Cofen/Corens e supervisão de processos de TIC. A Quadrix cobra ITIL em quase toda prova de TI de conselho, com itens de definição e de "qual prática cuida disso". Muitos itens ainda usam a terminologia do **ITIL v3/2011** (processos, ciclo de vida), por isso é preciso saber as duas.

## 2. Conceitos-chave

| Conceito | Definição (ITIL 4) |
|---|---|
| **Serviço** | meio de permitir a **cocriação de valor**, facilitando resultados que o cliente quer alcançar **sem** que ele tenha de gerenciar custos e riscos específicos |
| **Valor** | benefícios, utilidade e importância percebidos; é **cocriado** entre provedor e consumidor |
| **Utilidade** | o que o serviço faz: **adequado ao propósito** (*fit for purpose*) |
| **Garantia** | como o serviço funciona: **adequado ao uso** (*fit for use*): disponibilidade, capacidade, segurança, continuidade |
| **Resultado** (*outcome*) × **saída** (*output*) | resultado é o que o cliente obtém; saída é o que a atividade produz |
| **Patrocinador, cliente, usuário** | quem paga, quem define os requisitos, quem usa |

## 3. Sistema de valor de serviço (SVS)

O **SVS** mostra como os componentes trabalham juntos para transformar **oportunidade e demanda** em **valor**. Tem **cinco componentes**:

1. **Princípios orientadores**;
2. **Governança**;
3. **Cadeia de valor de serviço**;
4. **Práticas**;
5. **Melhoria contínua**.

### Cadeia de valor de serviço: 6 atividades

**Planejar · Melhorar · Engajar · Desenho e transição · Obter/construir · Entregar e suportar.**

- Não é uma sequência fixa: as atividades se combinam em **fluxos de valor** diferentes conforme o cenário.
- **Engajar** é a interface com as partes interessadas externas; **entregar e suportar** garante que os serviços funcionem conforme o acordado.

## 4. Quatro dimensões do gerenciamento de serviço

| Dimensão | Pergunta |
|---|---|
| **Organizações e pessoas** | quem usa, quem opera, que cultura, papéis e competências? |
| **Informação e tecnologia** | que informação, software, dados e infraestrutura? |
| **Parceiros e fornecedores** | quem de fora participa e como? |
| **Fluxos de valor e processos** | como o trabalho anda da demanda ao valor? |

Fatores externos que afetam as quatro: político, econômico, social, tecnológico, legal e ambiental (**PESTLE**).

## 5. Sete princípios orientadores

1. **Foco no valor**;
2. **Comece de onde você está** (aproveite o que já funciona antes de recomeçar do zero);
3. **Progrida iterativamente com feedback**;
4. **Colabore e promova visibilidade**;
5. **Pense e trabalhe holisticamente**;
6. **Mantenha simples e prático**;
7. **Otimize e automatize** (primeiro otimize, depois automatize).

## 6. Práticas (34)

O ITIL 4 tem **34 práticas**: **14 de gerenciamento geral**, **17 de gerenciamento de serviço** e **3 de gerenciamento técnico**. As que mais caem:

| Prática | Propósito (resumido) |
|---|---|
| **Gerenciamento de incidente** | minimizar o impacto negativo **restaurando** a operação normal o mais rápido possível |
| **Gerenciamento de problema** | reduzir a probabilidade e o impacto de incidentes, identificando **causas** reais e potenciais, gerenciando **soluções de contorno** e **erros conhecidos** |
| **Gerenciamento de requisição de serviço** | atender requisições **pré-definidas** de forma eficaz e amigável |
| **Central de serviço** (*service desk*) | capturar a demanda de incidentes e requisições; **ponto único de contato** com os usuários |
| **Habilitação de mudança** (*change enablement*) | maximizar o número de **mudanças bem-sucedidas**, avaliando riscos, autorizando e gerenciando o cronograma |
| **Gerenciamento de nível de serviço** | definir metas claras baseadas no negócio e acompanhar a entrega (SLA) |
| **Monitoramento e gerenciamento de evento** | observar sistematicamente serviços e componentes e registrar e reportar mudanças de estado (**eventos**) |
| **Gerenciamento de configuração de serviço** | manter informação precisa sobre os **itens de configuração** (IC) e suas relações (CMDB) |
| **Gerenciamento de ativo de TI** | planejar e gerenciar o **ciclo de vida completo** dos ativos de TI (custo, risco, conformidade) |
| **Gerenciamento de liberação** e **de implantação** | disponibilizar serviços novos ou alterados (liberação) e mover componentes para os ambientes (implantação) |
| **Melhoria contínua** | alinhar práticas e serviços às necessidades em mudança, com o modelo de melhoria contínua |
| **Gerenciamento de segurança da informação** | proteger a informação (confidencialidade, integridade, disponibilidade, autenticação e não repúdio) |
| **Gerenciamento de conhecimento** | manter e melhorar o uso eficaz e conveniente da informação e do conhecimento |

### Tipos de mudança

| Tipo | O que é | Exemplo |
|---|---|---|
| **Padrão** | baixo risco, bem entendida, **pré-autorizada**; feita sem nova avaliação | criar conta de e-mail para servidor novo |
| **Normal** | precisa ser **agendada, avaliada e autorizada** pela autoridade de mudança | migrar o banco de dados do sistema de inscrições |
| **Emergencial** | precisa ser implementada **o quanto antes**; autorização acelerada | corrigir vulnerabilidade que está sendo explorada |

### Central de serviço e níveis de suporte

- **Ponto único de contato**; recebe incidentes **e** requisições; também comunica mudanças e coleta feedback.
- **1º nível:** atende, registra, classifica, resolve o simples (scripts, base de conhecimento). **2º nível:** especialistas internos (logs, reconfiguração). **3º nível:** desenvolvedores, especialistas e **fornecedores**.
- **Escalonamento funcional** (para outro nível técnico) × **hierárquico** (para a gestão).

## 7. ITIL v3/2011 × ITIL 4

| ITIL v3 / 2011 | ITIL 4 |
|---|---|
| **ciclo de vida** em 5 estágios: **estratégia → desenho → transição → operação → melhoria contínua** de serviço | **SVS** e **cadeia de valor** |
| **26 processos** e **4 funções** (central de serviço, gerenciamento técnico, de aplicação e de operações de TI) | **34 práticas** |
| "Gerenciamento de mudança" | "**Habilitação** de mudança" |

- **Operação de serviço (v3):** dia a dia, entregar e suportar nos níveis acordados; abriga incidentes, problemas, requisições, eventos e acesso.

## 8. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| o valor é entregue pelo provedor ao cliente | é **cocriado** |
| a cadeia de valor segue ordem fixa | atividades **flexíveis**, combinadas em fluxos de valor |
| "comece do zero" é princípio do ITIL 4 | "**comece de onde você está**" |
| automatize e depois otimize | **otimize e automatize**, nessa ordem |
| mudança padrão exige aprovação do comitê a cada vez | é **pré-autorizada** |
| a central de serviço só registra falhas críticas | registra **incidentes e requisições** |
| incidente e problema são sinônimos | incidente é a **interrupção**; problema é a **causa** |
| o ITIL 4 é organizado em 5 estágios de ciclo de vida | isso é o **v3/2011**; o ITIL 4 usa o SVS |

## 9. Quadro de memorização

- **SVS = 5:** princípios · governança · cadeia de valor · práticas · melhoria contínua.
- **Cadeia = 6:** planejar · melhorar · engajar · desenho e transição · obter/construir · entregar e suportar.
- **4 dimensões:** pessoas · tecnologia · fornecedores · fluxos.
- **7 princípios:** valor · onde está · iterativo · colabore · holístico · simples · otimize e automatize.
- **34 práticas = 14 + 17 + 3.**
- Mudança: **padrão pré-autorizada · normal avaliada · emergencial acelerada.**

## Fontes

- AXELOS/PeopleCert, *ITIL Foundation: ITIL 4 Edition* (2019) e *ITIL 4 Glossary*: <https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1>
- AXELOS, *ITIL Service Operation* (2011), para a comparação com a versão anterior.
