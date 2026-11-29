# Fonte NotebookLM — 29/11/2026 — Regimento Interno do Cofen (Res. 726/2023) + organograma (Res. 751/2024) + RAID

Concurso: COFEN 2026 · Quadrix C/E · **Cargo 407 Analista de TIC**.
Objetivo: áudio para tempo ocioso (~25–35 min em **2 Audio Overviews**: A, Regimento e organograma, ~20 min; B, RAID, ~10 min). Bônus, não substitui o bloco de estudo.

## Como gerar no NotebookLM

1. Crie o notebook `Regimento + organograma + RAID — 29/11/2026` e faça upload **deste arquivo** (se quiser, também do PDF da folha do dia em `pessoal/gaby/revisao/`).
2. Studio → **Audio Overview** → *Personalizar* → cole o **Prompt A** → gerar.
3. Repita com o **Prompt B**.
4. Opcional: Studio → **Flashcards** / **Quiz** com o **Prompt C**.

**Prompt A (Regimento Interno do Cofen e organograma):**
> Em português do Brasil, explique só a PARTE A desta fonte para uma candidata ao concurso do COFEN (banca Quadrix, itens certo/errado). Formato: conceito → exemplo curto → uma pegadinha no estilo Quadrix lida em voz alta → resposta certo/errado com o motivo. Enfatize: os cinco órgãos do Sistema e a natureza de cada um (Plenário deliberativo e soberano, Diretoria executiva, Assembleia de Presidentes consultiva e propositiva); personalidade jurídica e autonomia de cada conselho; composição do Plenário e da Diretoria (seis membros), reunião mensal da Diretoria com maioria absoluta, vedação de acúmulo de mandatos, cinco faltas; competências do Plenário (Tribunal Superior de Ética, orçamento, cargos e salários, Resolução exclusiva) × Diretoria × Presidência (ad referendum, voto de qualidade); quóruns (instalação por maioria absoluta, deliberação por maioria simples, 2/3 para alterar o Regimento e intervir); recurso em 15 dias sem efeito suspensivo; no organograma, Controladoria-Geral sob o Plenário e o resto sob a Diretoria, e a estrutura do Departamento de TIC. Não invente artigo de lei, prazo ou número fora da fonte.

**Prompt B (RAID 0, 1, 5, 6 e 10):**
> Em português do Brasil, explique só a PARTE B desta fonte, no mesmo formato. Enfatize: como cada nível funciona, mínimo de discos, quantas falhas tolera e a conta de capacidade útil; por que RAID não substitui backup. Termine com uma rodada rápida de 8 afirmações certo/errado.

**Prompt C (quiz/flashcards):**
> Gere 20 itens certo/errado no estilo Quadrix sobre esta fonte: assertivas curtas, com troca de uma palavra da lei ou da norma (prazo, competência, “deverá” × “poderá”), meia-verdade e alguns itens certos contraintuitivos. Mostre o gabarito com justificativa curta.

---

## Contexto para o modelo

Português do Brasil. Tom: professor de concurso, objetivo e técnico. Formato: definição → exemplo → item C/E → gabarito + motivo.

---

## PARTE A — Regimento Interno do Cofen e organograma

**Mapa da semana:** Lei 5.905 **cria** os conselhos → Decreto 94.406 diz **quem faz o quê** na enfermagem → Res. 507 **pune o empregado** do conselho → hoje: o **Regimento** diz **como o Cofen funciona e decide**, e o **organograma** mostra **onde cada setor fica** (inclusive a TI).

### 1. Regimento: natureza e órgãos do Sistema

- A **Res. 726/2023** aprovou o Regimento em vigor e **revogou a 421/2012**. Foi alterada depois pelas Res. 745/2024 e 762/2024.
- **Natureza:** autarquias federais que regulam, normatizam, disciplinam e fiscalizam a enfermagem. **Cada conselho** tem **personalidade jurídica de direito público** e **autonomia** (administrativa, financeira, patrimonial, orçamentária e política). Os Corens são **vinculados e subordinados** ao Cofen, que supervisiona a **legalidade**.
- **5 órgãos do Sistema:** Plenário do Cofen · Plenários dos Corens · **Assembleia de Delegados Regionais** (elege o Cofen) · **Assembleia de Presidentes** · **Assembleia Geral** dos Corens (os inscritos votam).

| Órgão | Natureza |
|---|---|
| Plenário do Cofen | **Deliberativo e soberano** |
| Diretoria | **Executiva** |
| Assembleia de Presidentes (presidida pelo presidente do Cofen) | **Consultiva e propositiva** |

**Lei × Regimento:** a Lei 5.905 diz "em seu conjunto, uma autarquia" (sua âncora de 27/11). O Regimento detalha que cada conselho tem personalidade e autonomia próprias. Leia o comando para saber qual norma está sendo cobrada.

### 2. Regimento: Plenário e Diretoria

| Ponto | Regra |
|---|---|
| Plenário do Cofen | 9 efetivos + 9 suplentes, enfermeiros, eleitos pela Assembleia de Delegados Regionais |
| Mandato | 3 anos, honorífico, **uma** reeleição consecutiva |
| Acúmulo | **Vedado** mandato no Cofen e num Coren ao mesmo tempo (salvo designação do Plenário do Cofen) |
| Diretoria do Cofen | **6** membros (presidente, vice, 1º e 2º secretários, 1º e 2º tesoureiros), eleitos pelo Plenário entre os efetivos |
| Reunião da Diretoria | **Mensal**, quórum de **maioria absoluta** |
| Diretoria do Coren | Presidente, secretário, tesoureiro; com **13 ou mais** efetivos pode ter vice, 2º secretário e 2º tesoureiro |
| Extinção do mandato | Inscrição cancelada ou suspensa · condenação definitiva com perda do cargo · **5 faltas** sem justificativa no ano civil · renúncia |
| Coren | 5 a 21 efetivos, **sempre ímpar**, 3/5 enfermeiros e 2/5 técnicos e/ou auxiliares |

### 3. Regimento: quem decide o quê

| Plenário | Diretoria | Presidência |
|---|---|---|
| **Tribunal Superior de Ética**; recursos; processos de conselheiros | **Administra**: gestão financeira, administrativa, orçamentária | **Convoca e preside**; **voto de qualidade** |
| **Orçamento**, créditos e **contas**; homologa orçamentos dos Corens | Prepara plano plurianual e estratégico para o Plenário | **Ad referendum** na urgência, com homologação depois |
| **Criar e extinguir cargos, fixar salários** | Cria **Grupos de Trabalho** | Representa o Cofen **judicial e extrajudicialmente** |
| Câmaras Técnicas e Comissões; convênios, contratos, **venda de imóveis** | Julga recurso de **empregado** contra pena da Presidência | Finanças com o 1º tesoureiro; penas a empregados |
| **Elege a Diretoria**; resolve casos omissos | | Convoca as Assembleias de Delegados e de Presidentes |

- **Instrumentos:** **Resolução** = competência **exclusiva do Plenário** · **Decisão** = demais deliberações · **Acórdão** = decisões éticas do Cofen como Tribunal Superior de Ética.

### 4. Regimento: reuniões, quóruns, recursos e intervenção

| Situação | Regra |
|---|---|
| Instalar a reunião do Plenário | **Maioria absoluta** dos conselheiros |
| Reunião ordinária | **Mensal** |
| Reunião extraordinária | Pela Presidência ou a pedido de **2/3** |
| Deliberar | **Maioria simples** (50% + 1 dos presentes); presidente vota e **desempata** |
| Alterar o Regimento · intervenção em Coren | **2/3** dos membros |
| Suplentes | **Voz sem voto** |
| Pedido de reconsideração · recurso contra decisão de Coren | **15 dias**, em regra **sem efeito suspensivo** |
| Certidões | Gratuitas, em até **15 dias** |
| Corens adequarem seus regimentos | **240 dias** |

- **Intervenção** em Coren: excepcional e temporária, depois de esgotadas as vias administrativas (descumprimento reiterado, improbidade, dívidas há mais de 2 anos, falta de repasse de cotas).
- **Pessoal:** concurso público, regime **CLT**.

### 5. Res. 751/2024: o organograma (onde fica a TI)

| Subordinação | Unidades |
|---|---|
| **Plenário** | **Controladoria-Geral** (Divisão de Controle Interno + Divisão de Auditoria Interna) · Assessoria das Câmaras Técnicas |
| **Diretoria** | Gabinete da Presidência · assessorias · Comissão Permanente de Licitação · **Corregedoria-Geral** · **Ouvidoria-Geral** · **Procuradoria-Geral** · departamentos Financeiro, de Educação Corporativa, de Gestão do Exercício Profissional, Administrativo, **de TIC** e Técnico de Contratações · Centro de Documentação e Memória |

**A TI do Cofen:** **Departamento de Tecnologia da Informação e Comunicação** (subordinado à Diretoria) → **Divisão de Modernização Tecnológica** → setores de **Sistemas Corporativos**, **Contratações e Soluções de TIC**, **Infraestrutura Tecnológica** e **Tecnologia para Atividades Finalísticas**.

- A 751 criou **63** unidades; as atribuições estão no **Caderno de Atribuições**. Ela já foi alterada pelas Res. 780/2025 e 794/2025; esta folha usa a redação de 2024, que é a citada no edital.

#### Pares que a banca troca

| A banca escreve | A norma diz |
|---|---|
| Assembleia de Presidentes é deliberativa e soberana | É **consultiva e propositiva**; soberano é o **Plenário do Cofen** |
| Corens sem personalidade jurídica | **Cada conselho** tem personalidade e autonomia |
| Pode acumular mandato no Cofen e no Coren | **Vedado** (salvo designação do Plenário do Cofen) |
| Diretoria se reúne por trimestre | **Mensal**, com maioria absoluta |
| Diretoria cria cargos e fixa salários | **Plenário** |
| Diretoria ou Presidência edita Resolução | **Exclusivo do Plenário** |
| Plenário instala com 2/3 | **Maioria absoluta**; 2/3 é para alterar o Regimento e intervir |
| Recurso em 30 dias, com efeito suspensivo | **15 dias**, **sem** efeito suspensivo |
| Ouvidoria ligada ao Plenário | **Diretoria** (no Plenário só Controladoria e Assessoria das Câmaras Técnicas) |
| TI ligada à Presidência | **Diretoria** |

#### Ganchos de memória

- **Plenário manda, Diretoria executa, Presidente representa e age na urgência.**
- **Quem controla a Diretoria responde ao Plenário** (Controladoria).
- **2/3 só para mexer na regra do jogo** (Regimento) **ou intervir num Coren**.
- **15 dias e sem suspender:** recurso e reconsideração.
- **DTIC → 1 divisão → 4 setores** (Sistemas, Contratações, Infraestrutura, Finalísticas).

## PARTE B — RAID 0, 1, 5, 6 e 10

### 6. P3 do dia — RAID 0, 1, 5, 6 e 10

| Nível | Como funciona | Mínimo | Tolera | Capacidade útil (n discos de D) |
|---|---|---|---|---|
| RAID 0 | Distribuição (striping), **sem redundância** | 2 | 0 | n × D |
| RAID 1 | **Espelhamento** | 2 | 1 (no par) | D |
| RAID 5 | Paridade **simples** distribuída | 3 | **1** | (n − 1) × D |
| RAID 6 | Paridade **dupla** distribuída | 4 | **2** | (n − 2) × D |
| RAID 10 | Pares espelhados + distribuição | 4 | 1 por par | n × D ÷ 2 |

- **Conta pronta** (4 discos de 2 TB): RAID 0 = 8 TB · RAID 5 = 6 TB · RAID 6 = 4 TB · RAID 10 = 4 TB.
- **RAID não é backup:** protege contra falha de disco, não contra exclusão, corrupção ou ransomware (grava o erro em todos os discos). Ligação com ontem: 3-2-1 continua valendo.

**Gancho:** **RAID 0 = zero redundância** · **5 aguenta 1, 6 aguenta 2** · **10 = metade do espaço**.
