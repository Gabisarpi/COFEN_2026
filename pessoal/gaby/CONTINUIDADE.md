# Continuidade — Gaby (COFEN 2026 · Cargo 407 Analista de TIC)

Prova: **28/02/2027, tarde** · Banca: Quadrix C/E · `$P = pessoal/gaby/` · `$C = cargos/tic/`

## Ler nesta ordem

1. `REPO.md` + `AGENTS.md`
2. Este arquivo
3. `$C/perfil.md` → `$C/mapa-edital.md` + `$C/resumo-edital.md`
4. Cronograma: `$P/cronograma/` · ledger `$P/cronograma/lacunas.yaml`

## Material do dia (formato fixo, herdado do CGU)

| Peça | Onde |
|------|------|
| Folha de estudo `.md` + `.pdf` e gabarito comentado separado | `revisao/YYYY-MM-DD_tema.*` |
| Itens C/E novos (estilo Quadrix) + reais da banca, gabarito separado, `meta.yaml` | `simulados/gerados/YYYY-MM-DD_tema/` |
| Fonte NotebookLM | `audio/notebooklm/YYYY-MM-DD_tema.md` |
| Flashcards `.tsv` **e** `_notebooklm.md` | `flashcards/` |
| **Resumo aprofundado com fontes oficiais** (`.md` + `.pdf`) — **obrigatório em todo dia de conteúdo** (pedido de 28/12). Regra: **sempre mais aprofundado que a folha de estudo do dia** — cobre **tudo** o que a folha tem e vai além (letra da lei/norma conferida com artigo, jurisprudência e contexto de concurso, exemplos, pegadinhas Quadrix, quadro de memorização, fontes); referência: pelo menos **2× o texto da folha**, 4–8 páginas. Depois, refazer a apostila: `python3 tools/apostila_resumos.py` + wkhtmltopdf | **na pasta do dia**: `revisao/YYYY-MM-DD_tema/resumo-aprofundado_tema.*`; apostila em `resumos/apostila_cofen-2026_cargo-407.pdf` |
| **Página "Material de estudo · COFEN 2026"** (pedido de 31/12: a Gaby não quer buscar material no git) — https://claude.ai/artifact/VQnJoLeXJwZRdu7R8ZXYqf (slug `e611e919-8322-4799-a1c1-90ca601cdd72`, capability downloads). Mostra, por dia, resumo aprofundado, folha, gabarito, padrão/roteiro/correção em abas e baixa PDFs, flashcards e fonte do áudio. **Todo dia novo:** `python3 tools/material_site.py gaby /home/claude/pub/material` e republicar com `publish_files` (slug + base_version, todos os arquivos de `/home/claude/pub/material`). O painel ganha o link sozinho (`plano.py` gera "Material de estudo" para cada pasta de `revisao/`, âncora `#d-AAAA-MM-DD`); depois rodar `plano.py` e republicar o painel. Resumo aprofundado dos dias novos: **8–12 páginas** (pedido de 31/12: "mais aprofundado, sempre baseado em fontes confiáveis, jamais invente nada"). | página por dia via âncora |
| **Resultado automático dos cadernos** (31/12) — o template do caderno grava o YAML no banco do próprio artifact (coleção `resultado`, doc `atual`, campo `yaml`) a cada resposta; caderno novo nasce com capabilities `{downloads:{}, db:{rules:[{path:'resultado',read:'view',write:'owner'}]}}` e o slug vai para `cronograma/cadernos_db.json`. "Salve meu resultado": primeiro `db_list(slug,'resultado')` de cada caderno da lista; Downloads (computador pessoal `dell-da-gabi`, `C:\Users\gabri\Downloads`) só como reserva. | 19/12–28/12 já ligados |
| **Tarefas agendadas** (31/12) — "Material do dia COFEN" (todo dia 01:41, gera o próximo dia do plano que não tem material, atualiza página e painel, push) e "Resumo semanal COFEN" (domingo 07:41, salva resultados novos, balanço em `revisao/semanal/`). | — |

## Estado (2026-11-26) — ONDE PARAMOS

- Repo criado com a estrutura espelhada do CGU_2026.
- Edital resumido em `cargos/tic/resumo-edital.md`; tags em `mapa-edital.md`.
- **Skills adaptadas (26/11):** 10 skills `cofen-*` em `.agents/skills/` (Quadrix, +1/−1 em tudo, 120 itens 40/30/50, discursiva única de 20–30 linhas, tags `esp.tic.*`) + scripts em `tools/`. Builds testados (caderno, flashcards, folha, editor de redação, correção). 
- **27/11: foco só no COFEN** (a inscrição da CGU foi perdida).

- **Acervo montado (26/11):** 7 provas Quadrix C/E de TI (840 assertivas, gabarito definitivo, conferidas contra o PDF) em `acervo/`; heatmap e ranking regenerados; amostra de dificuldade em `cargos/tic/amostra/2026-11-26_amostra_quadrix/`. Prova mais aderente: CREF-11 2026 (blocos iguais aos exclusivos do 407).

- **Acervo ampliado (26/11):** busca no site oficial da Quadrix (23 editais de conselhos triados). Entraram CREFITO-17 2026 (edital no molde do 407, agora a prova mais aderente), CFN 2024 (código 407), CFO 2024 e CRF-PR 2025: 1.320 assertivas em 11 provas. Discursivas: 11 temas reais de TI com o padrão de resposta da banca (`disc.tic` saiu do zero). Detalhes e fontes em `acervo/README.md`.

- **Painel do cronograma publicado (27/11):** https://claude.ai/artifact/8dVvHQNixZauPtCZm7Ta1a (slug `3dc8916f-32b7-45af-80ea-cb344aa5a235`). As marcações (feito/horas/notas) ficam no banco do artifact, coleção `dias/<AAAA-MM-DD>`: ler com `db_list` antes de ajustar o plano. Ao regerar `cronograma.html`, republicar no MESMO slug (o banco é preservado).
- **Cronograma (27/11):** `cronograma/plano.py` → `plano.md` + `cronograma.html`, de 27/11 a 27/02, todos os dias: 2 h até 14/12, 5 h de 15/12 a 03/01, 2 h depois (~245 h). Fase 1: P2 e exclusivos do 407; fase 2: simulado diagnóstico em 15/12 e todo o P3 técnico + P1; fase 3: rotação semanal com simulados em dois dias.

- **28/11 pronto (gerado em 27/11):** caderno https://claude.ai/artifact/98xoFMHYPV8ixkQ2rMkU7e, folha + gabarito, áudio e flashcards de Decreto 94.406 + Res. 507/2016 + backup. Res. 507/2016 = Código de Ética dos Empregados Públicos (não fiscalização); 726/2023 = Regimento Interno do Cofen; 751/2024 = organograma.

- **Regra (28/11, pedido da Gaby):** todo "material do dia" sai com a seção **Passo a passo do dia** na folha (ordem dos materiais e como inserir cada um em cada plataforma: NotebookLM, painel, caderno, Anki) e a mesma orientação resumida na resposta do chat. Modelo em `revisao/_MODELO.md`.

- **Nomes (28/11):** um "nome do dia" igual em todas as pastas (`AAAA-MM-DD_tema_tema`); folha e gabarito em `revisao/<dia>/folha-de-estudo.*` e `gabarito-do-teste-se.*`; flashcards `<dia>_anki.tsv` e `<dia>_notebooklm.md`. Guia em `pessoal/gaby/README.md`.

- **29/11:** material de Regimento (Res. 726/2023) + organograma (Res. 751/2024) + RAID; caderno https://claude.ai/artifact/V23X3FoiV9LKjoY3YAP3Mb.

- **30/11:** material de improbidade + portas; caderno https://claude.ai/artifact/3u8M2pTPKQNnuwNo5SSURq. Resultado de 29/11 ainda não enviado.

- **Regra (01/12, pedido da Gaby):** folha e gabarito com o assunto no nome: `revisao/<dia>/folha-de-estudo_<assunto>.pdf` e `gabarito-do-teste-se_<assunto>.pdf` (`<assunto>` = nome do dia sem a data). Os de 27 a 30/11 ficam como estão.

- **01/12:** material de Lei 9.784 + sub-redes IPv4; caderno https://claude.ai/artifact/UGqDRCdoPkmCHyhnt1fwVQ. Resultados de 29/11 e 30/11 ainda não enviados.

- **Regra (01/12):** material do dia gerado → commit e push direto na `main`, sem perguntar (autorização permanente da Gaby). Demais envios seguem pedindo autorização.

- **29/11 (salvo em 02/12):** caderno 23/25 (+21); Teste-se 12/14; lacunas novas: subordinação no organograma da Res. 751 (alta, 3 erros) e capacidade do RAID 1 (média). Resultado de 30/11 salvo em 03/12: Teste-se 11/14 e caderno 23/26.

- **03/12:** refação de 27/11 salva (L1-3 e L4-3 acertados com certeza → lacunas baixadas para média). 30/11: Teste-se 11/14, 3 lacunas de improbidade (art. 11 sem dano, herdeiro, sanções do art. 12). Caderno de 30/11 salvo depois: 23/26 (+20); lacunas bem de família (alta, certeza), tipo pelo inciso e DHCP 67/68.

- **02/12 (gerado em 03/12):** material de LGPD + criptografia; caderno https://claude.ai/artifact/8qM14KkjKqC3P3p2vL4vaf (27 itens, 22 reais). Gaby está ~2 dias atrás do calendário; resultado de 01/12 salvo em 08/12 (caderno 25/26, Teste-se 12/14; ela pediu reforço de Lei 9.784); 02/12 pendente.

- **08/12 — replanejamento do atraso (aprovado pela Gaby):** 03–07/12 viraram "Recuperação do atraso"; 08/12 = fechar 02/12. Conteúdos deslocados: 14.133 → 09/12; IN SGD 94 (+ P3 SLA × OLA, que era de 03/12) → 10/12; ITIL 4 → 11/12; COBIT + riscos → 12/12; discursiva DNS → 13/12; Planejamento e controle de TIC → 14/12 (sai a "Revisão da fase 1"). Bloco C/E P2 (03/12) e bloco dos exclusivos (12/12) saíram (o simulado 1 cobre). Auditoria + atendimento → 31/12; discursiva CREFITO-17 → 02/01 (a do CRO-SP fica de reserva para a fase 3). De 15/12 em diante, calendário original. Combinado o "dia mínimo" (~1 h: Anki + folha rápida + caderno + Teste-se) e: perdeu um dia, não dobra o seguinte, avisa para reorganizar a semana.

- **09/12 (gerado em 08/12):** material de Lei 14.133; caderno https://claude.ai/artifact/RaaLvbnTUrRp3uZsix6uYc (17 itens, 7 reais — todo o acervo do tema). Itens do CREFITO-17 b25 (fiscalização de TIC) e CRO-SP b14 (SLA) reservados para 10/12 (IN SGD 94).

- **10/12 e 11/12 (gerados em 11/12):** IN SGD 94 + SLA × OLA × UC (https://claude.ai/artifact/DA6UGpVyPEwhiGcmpTMzUs, 17 itens, 12 reais) e ITIL 4 (https://claude.ai/artifact/FWDfpUR5zCuAi6HagmQjnb, 16 itens, 11 reais). Em 11/12 não havia resultados novos: 02/12 e 09/12 sem YAML nem nota no painel.

- **15/12 — resultados salvos:** 02/12 caderno 20/27 (+13, o mais baixo; LGPD com 13 dúvidas em 21), Teste-se 12/14; 09/12 caderno 12/17 (+7; modalidades 1/4), Teste-se 13/14. 9 lacunas novas (6 de LGPD/hash, 3 de 14.133). Sugerido reforço de LGPD e de 14.133.

- **12/12 a 15/12 (gerados em 15/12):** COBIT + riscos (https://claude.ai/artifact/VnE7wsJ41kUNAHD9ozqhwq, 14 itens, 10 reais); discursiva DNS CFN 2024 (editor https://claude.ai/artifact/925V9KqnFZihwSzqJUfFT5; padrão em revisao/2026-12-13_discursiva-dns/); Planejamento e controle de TIC (https://claude.ai/artifact/4joYJeyQSm4f7aqLeRLHFn, 15 itens, 9 reais; P3 de fiscais trocado por PMBOK/EVM/Scrum); Simulado 1: P1 = CRP-SP 2025 completo (https://claude.ai/artifact/WDtu4t57LwNbYnUFbDjaEq), P2 = 20 reais mistos + 10 inéditos Cofen (https://claude.ai/artifact/LDX5LZDbUcrJL4AbuPSrmw), P3 = CFO 2024 completo (https://claude.ai/artifact/13J5c6BmTkZ2as5EjXnAQW), discursiva CRO-SP 2025 nuvem (https://claude.ai/artifact/TVZBAiCKvxZzL93mXqDcq1). Itens reais do simulado sem comentário: comentar na correção (16/12) só os errados/dúvida. Template do editor de discursiva agora salva via claude.downloads (arquivo `<pasta>_resposta.md.txt`).

- **16/12 e 17/12 (gerados em 17/12):** LP + SQL (https://claude.ai/artifact/SxhyxjjKf8twV6uKhPGwvR, 27 reais: COFFITO LP #1-20 + 7 SQL) e servidores + gestão de ativos (https://claude.ai/artifact/L61phSQY1TXxKnBAi8iVY6, 33 reais). Simulado 1 ainda não feito; a correção de 16/12 aguarda. Gaby estava em 10/12 (Teste-se 13/14; lacuna SLA × OLA × UC). Proposta de reordenação (15–19/12) feita em 15/12 sem resposta.
- **18/12 a 23/12 (gerados em 24/12, com fontes oficiais):** 18/12 backup e continuidade (https://claude.ai/artifact/GobaWEDdirgd8a1WqZkhba, 28 itens, 19 reais; CERT.br, NIST SP 800-34, ISO 22301); 19/12 redes + LP (https://claude.ai/artifact/6BVeZQ8NwGm4GCmsJNc47N, 39 reais; RFCs); 20/12 segurança (https://claude.ai/artifact/ThH7MYpcMtJnapF5xc66Yx, 31 itens, 30 reais; MP 2.200-2 literal, NIST, CERT.br); 21/12 discursiva real CRQ-RS 2026 backup (editor https://claude.ai/artifact/2jj6UNUg2MUqVPFjoLmL7B; padrão em revisao/2026-12-21_discursiva-backup_bloco-tecnico/) + bloco técnico em modo prova (https://claude.ai/artifact/Pz4TqQCh4ModKhoyhuqUq1, 39 reais sem comentário: comentar na correção só os errados/dúvida); 22/12 banco de dados (https://claude.ai/artifact/L6TZffcZsAncCt78qLJCdZ, 31 itens, 27 reais); 23/12 eng. software + RLM (https://claude.ai/artifact/3GtWWEHp9UcRysgyr1bq5B, 44 itens, 41 reais). Scrum ficou para a P3 de 24/12.
- **Preferência (23/12):** materiais do dia trazem conteúdo de **fontes oficiais sempre que possível** (lei, CERT.br, NIST, RFC, documentação oficial do produto, ISO pela cláusula), com link e trechos literais curtos conferidos, numa seção "Na fonte oficial" da folha e no campo `fonte`/`quote` do caderno.
- **28/12:** resumos de estudo com fontes oficiais de 27/11 a 23/12 (20 resumos, cada um na pasta do dia em `revisao/`, como `resumo-aprofundado_*`) e a apostila única (75 p.). Pedido de Gaby: "informações reais, baseadas em conteúdos confiáveis; não inventar leis nem regras". Passam a fazer parte do material de **todo dia novo**. Achados: ANPD virou **Agência** Nacional de Proteção de Dados (Lei 15.352/2026, vinculada ao MJSP); IN SGD 94 usa **DFD** (Documento de **Formalização** da Demanda) — a folha de 10/12 dizia DOD (nome das INs antigas); valores da Lei 14.133 em 2026 pelo Decreto 12.807/2025 (dispensa R$ 130.984,20 / R$ 65.492,11; trocar quando sair o decreto de 2027); PMBOK 8ª ed. (nov/2025: 6 princípios, 7 domínios). Simulado 1: páginas em modo prova não mostravam itens (bug do template, `rankTable`), corrigido e enviado em 28/12; Gaby ainda vai fazer o simulado.
- **28/12 (noite):** resultados salvos (notas de 10–16/12 do painel em `lacunas.yaml`; sem arquivos de resultado novos em Downloads) e material de **24/12 a 28/12** gerado: 24 LP + Inglês + Scrum (46 itens), 25 revisão leve LGPD/9.784 + níveis de teste (19), 26 fundamentos de TI + RLM (48), 27 bloco técnico em modo prova (40) + discursiva CRP-SP (otimização de consultas, editor + padrão), 28 ética + LAI + Lei 12.846 (36). Cada dia com folha, gabarito, resumo aprofundado, áudio e flashcards; apostila refeita (98 p.). Pendente: Simulado 1; Gaby baixar os resultados dos cadernos ("Baixar arquivo") para correção. Próximo: 29/12 Constitucional + Administrativo + P3 virtualização.
- **30/12:** Simulado 1 (objetivas) feito em 2h30 de 4h: P1 +20, P2 +24, P3 +46, total **+90/120 (75%)**, acima de todos os cortes; 6 erros com certeza, ponto fraco LP de reescrita/interpretação. Correção em `respostas/2026-12-15_simulado-1/correcao.md` (+ PDF). Discursiva do simulado ainda por fazer. Resultados de 14/12 (12/15) e 16/12 (20/27) lançados; 17/12 Teste-se 11/14. Os arquivos de resultado ficam no **computador pessoal** (dell-da-gabi, `C:\Users\gabri\Downloads`), não no do trabalho (et05-3733): procurar lá primeiro.
- **31/12:** resultado de 18/12 salvo (caderno 24/28, +20; o 10/12 do painel foi um quiz gerado pelo NotebookLM, não o Teste-se da folha (11 itens), que ela vai refazer). Pedidos dela: ganchos melhores para RPO × RTO e aprofundar NAS × SAN (lacunas novas; usar no próximo material de infraestrutura). Discursiva do Simulado 1 ainda não feita.
- **31/12 (noite):** a pedido da Gaby: plano de recuperação (conteúdo de 19–31/12 remarcado para 01–16/01; simulado 2 em 17–18/01; ver Ajustes do plano.py), cadernos 19–28/12 gravando o resultado sozinhos, tarefas agendadas de material diário e resumo semanal, e criação do notebook no NotebookLM pelo navegador do app (primeiro teste: material de 19/12, que ela estuda em 01/01). NotebookLM: o navegador do app (computador dell-da-gabi) ficou logado na conta Google dela; em 31/12 criei o notebook "LP + Inglês + Scrum — 24/12/2026" (fonte colada como texto, áudios A e B com os prompts da fonte, cartões C/E). Pedido "crie o notebook do dia X": mesmo fluxo (Novo notebook → título no padrão dela → Adicionar fontes → Texto copiado → Studio → Resumo em Áudio → foco = Prompt A, depois B → Cartões didáticos). Notebooks dela já existem de 27/11 a 23/12. Notebooks renomeados com a data de estudo (01/01 a 08/01) e ligados no painel via NOTEBOOKS do plano.py; ao criar um notebook novo, acrescentar o link em NOTEBOOKS no dia em que ela vai estudar.

## Pendências

- [ ] Fazer a inscrição (26/11/2026 a 11/01/2027, taxa R$ 100).
- [ ] Colocar o `edital.pdf` oficial (quadrix.org.br) na raiz do repo.
- [ ] Conferir no item 2 do edital se o 407 tem 1 vaga imediata ou só cadastro de reserva.
- [ ] Acervo: `esp.tic.auditoria` segue com 2 itens; procurar provas Quadrix de 2026 que saírem com o molde do 407 (CREFITO-17 e CREF-11 foram as primeiras).
- [ ] Próximas provas a buscar no site oficial (vistas no PCI e no Gran, lista em `acervo/README.md`): CREFITO-18 2024, CFP 2024 TI (cadernos 407/408), CRQ-IV 2023, CREF-3 2023, CFO 2022, CRMV-SP 2022, CORE-PR 2021.
- [ ] Usar as 11 discursivas reais no treino (editor `cofen-redacao-discursiva`), começando pela do CREFITO-17.
- [ ] Windows: `git config core.symlinks true` no clone local (symlinks `.claude/skills` e `.cursor/skills`).
