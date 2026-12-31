# Dados do cronograma da Gaby (COFEN 2026 · Cargo 407); a geração (plano.md + cronograma.html) fica em tools/cronograma_gerar.py.
# Uso (raiz do repo): python3 pessoal/gaby/cronograma/plano.py
# Tags de DIAS: só valores (ou prefixos) de cargos/tic/mapa-edital.md; tag desconhecida aborta a geração.
# Montado em 27/11/2026, quando o foco passou a ser só o COFEN (inscrição da CGU perdida).
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "tools"))
import cronograma_gerar as cg  # noqa: E402

D = cg.D

FASES = [
  {"id": 1, "nome": "Base nova (2 h/dia)", "ini": "27/11", "fim": "14/12",
   "obj": "O que a CGU não cobriu: Sistema Cofen/Corens e P2; os exclusivos do 407 (contratos, governança, gestão, auditoria, atendimento)"},
  {"id": 2, "nome": "Intensiva (5 h/dia)", "ini": "15/12", "fim": "03/01",
   "obj": "Simulado diagnóstico; todo o P3 técnico; P1 (LP, RLM, Inglês) e o resto do P2; 4 discursivas; simulado 2"},
  {"id": 3, "nome": "Manutenção e simulados (2 h/dia)", "ini": "04/01", "fim": "27/02",
   "obj": "Rotação semanal (reforço, LP, discursiva, bloco P3, P2, RLM/Inglês, revisão); 4 simulados em dois dias; última semana só revisão"},
]

# tipo: nuc | ref | bloco | disc | sim | p2 | p1 | rev | leve | prova
# curto: nome na revisão espaçada (só dias com conteúdo novo)
DIAS = [
 ('27/11', 'nuc', 'Lei 5.905/1973 + inscrição', 'Sistema Cofen/Corens: natureza autárquica, composição, competências do Cofen e dos Corens, eleições, anuidades · 15 C/E reais do COREN-PR · fazer a inscrição (até 11/01) · P3 do dia (20 min, dentro do horário): incidente × problema × requisição (ITIL), 5–8 C/E', 'comp.leg.enfermagem esp.tic.govti', 'Lei 5.905'),
 ('28/11', 'nuc', 'Decreto 94.406/1987 + Res. COFEN 507/2016', 'Decreto: quem exerce, supervisão, inscrição, privativas do enfermeiro × equipe · Res. 507: Código de Ética dos Empregados Públicos do Sistema Cofen/Corens (penas, prazos, PAD) · 15 C/E · P3 do dia (20 min, dentro do horário): backup completo, incremental e diferencial, 5–8 C/E', 'comp.leg.enfermagem esp.tic.seguranca', 'Decreto 94.406 / Res. 507'),
 ('29/11', 'nuc', 'Res. COFEN 726/2023 (Regimento Interno) e 751/2024 (organograma)', 'Regimento Interno do Cofen (Res. 726/2023) e organograma do Cofen (Res. 751/2024) · 15 C/E calibrados · flashcards do Sistema Cofen/Corens · P3 do dia (20 min, dentro do horário): RAID 0, 1, 5, 6 e 10, 5–8 C/E', 'comp.leg.enfermagem esp.tic.infra', 'Res. 726 e 751'),
 ('30/11', 'p2', 'Improbidade (Lei 8.429 + 14.230)', 'Dolo, tipos (arts. 9º, 10 e 11), sanções, prescrição, acordo de não persecução · 20 C/E reais · P3 do dia (20 min, dentro do horário): portas e protocolos mais cobrados, 5–8 C/E', 'comp.leg.improbidade esp.tic.redes', 'Improbidade'),
 ('01/12', 'p2', 'Processo administrativo (Lei 9.784)', 'Princípios, competência e delegação, impedimento/suspeição, prazos, recursos, anulação × revogação · 20 C/E reais · P3 do dia (20 min, dentro do horário): sub-redes IPv4 e CIDR, 5–8 C/E', 'comp.leg.processo esp.tic.redes', 'Lei 9.784'),
 ('02/12', 'p2', 'LGPD (Lei 13.709)', 'Bases legais, dados sensíveis, direitos do titular, controlador × operador × encarregado, ANPD, poder público · 20 C/E · P3 do dia (20 min, dentro do horário): criptografia simétrica × assimétrica e hash, 5–8 C/E', 'comp.leg.lgpd esp.tic.seguranca', 'LGPD'),
 ('03/12', 'rev', 'Recuperação do atraso', 'Dia usado para concluir os cadernos e o Teste-se de 29/11 e 30/11 (replanejado em 08/12)', 'comp.leg.enfermagem comp.leg.improbidade', None),
 ('04/12', 'rev', 'Recuperação do atraso', 'Dia usado para concluir 30/11 e começar 01/12 (replanejado em 08/12)', 'comp.leg.improbidade comp.leg.processo', None),
 ('05/12', 'rev', 'Recuperação do atraso', 'Dia usado para concluir 01/12 (replanejado em 08/12)', 'comp.leg.processo', None),
 ('06/12', 'rev', 'Recuperação do atraso', 'Dia usado para concluir 01/12 e estudar 02/12 (replanejado em 08/12)', 'comp.leg.processo comp.leg.lgpd', None),
 ('07/12', 'rev', 'Recuperação do atraso', 'Dia usado para estudar 02/12 (replanejado em 08/12)', 'comp.leg.lgpd', None),
 ('08/12', 'rev', 'Fechar 02/12 (LGPD + criptografia)', 'Caderno e Teste-se de 02/12 · importar os flashcards · marcar Feito (replanejado em 08/12)', 'comp.leg.lgpd esp.tic.seguranca', None),
 ('09/12', 'nuc', 'Lei 14.133 para contratações de TIC', 'Fases, ETP, TR, modalidades, critérios de julgamento, gestão e fiscalização do contrato · 15 C/E (era 04/12)', 'comp.leg.licitacoes esp.tic.contratos', 'Lei 14.133'),
 ('10/12', 'nuc', 'IN SGD/ME 94/2022', 'Planejamento da contratação de TIC (ETP, análise de riscos, TR), papéis da equipe, fiscalização técnica × administrativa × requisitante, SLA/IMR · 15 C/E (era 05/12) · P3 do dia (20 min, dentro do horário): SLA × OLA × contrato de apoio, 5–8 C/E (era 03/12)', 'esp.tic.contratos', 'IN SGD 94/2022'),
 ('11/12', 'nuc', 'ITIL 4', 'Cadeia de valor, práticas (incidente, problema, mudança, requisição, nível de serviço, catálogo), SLA × OLA × UC · 15 C/E reais (era 07/12)', 'esp.tic.govti', 'ITIL 4'),
 ('12/12', 'nuc', 'COBIT 2019 + riscos de TIC', 'Governança × gestão, objetivos EDM/APO/BAI/DSS/MEA, fatores de desenho; riscos (identificar, analisar, tratar) · 15 C/E (era 08/12)', 'esp.tic.govti esp.tic.gestao', 'COBIT / riscos'),
 ('13/12', 'disc', '1ª discursiva real: DNS (CFN 2024)', 'Tema conhecido para aprender o formato: 20–30 linhas, 3 aspectos · corrigir pelo padrão da Quadrix · lista de erros de língua (era 06/12)', 'disc.tic esp.tic.redes', None),
 ('14/12', 'nuc', 'Planejamento e controle de TIC', 'PDTIC, indicadores (KPI/KGI), relatórios gerenciais, ITIL/COBIT no nível gerencial · 15 C/E (CREFITO-17, CREF-11) (era 09/12) · véspera do simulado: dormir cedo · o P3 de fiscais saiu (já coberto em 10/12); entram PMBOK 7, valor agregado e Scrum', 'esp.tic.gestao', 'Gestão de TIC'),
 ('15/12', 'sim', 'Simulado 1 completo (diagnóstico)', '120 itens + discursiva no tempo oficial da prova, modo prova · 30 min: anotar dúvidas (correção amanhã) · P3 do dia (10 min, depois do simulado): flashcards de normalização: 1FN, 2FN e 3FN', 'basicos comp esp.tic disc.tic esp.tic.bd', None),
 ('16/12', 'ref', 'Correção do simulado 1 + Língua Portuguesa', 'Correção do simulado 1 só depois de feito (diga "salve meu simulado") · LP Quadrix (sintaxe, pontuação, reescrita) com itens reais · P3 do dia (20 min, dentro do horário): SQL: JOIN, GROUP BY e HAVING, 5–8 C/E', 'basicos.lp esp.tic.bd', 'LP'),
 ('17/12', 'nuc', 'Infraestrutura 1: servidores e gestão de ativos', 'Operação de servidores Windows/Linux, AD, serviços de rede; gestão de ativos (inventário, CMDB, ciclo de vida) · 30 C/E reais', 'esp.tic.infra esp.tic.fundamentos', 'Servidores e ativos'),
 ('18/12', 'nuc', 'Infraestrutura 2: implantação, migração e continuidade', 'Implantação e migração de sistemas, integridade, backup (tipos, 3-2-1, RPO/RTO), continuidade · 30 C/E', 'esp.tic.infra esp.tic.seguranca', 'Migração e backup'),
 ('19/12', 'nuc', 'Redes + LP', 'Remarcado para 01/01 (plano de recuperação de 31/12) · era: 3 h: OSI/TCP-IP, IPv4/IPv6 e sub-redes, TCP×UDP, DNS/HTTP(S)/SMTP/FTP, VLAN, VPN, Wi-Fi · 30 C/E · 2 h: LP', 'esp.tic.redes basicos.lp', None),
 ('20/12', 'nuc', 'Segurança da informação', 'Remarcado para 02/01 (plano de recuperação de 31/12) · era: CIDA, criptografia simétrica/assimétrica, hash, certificados e assinatura digital, ameaças e ataques, ISO 27001/27002 · 30 C/E · Leitura dirigida (15–20 min, dentro do horário) para a discursiva de 21/12: cartilha de backup do CERT.br (tipos, frequência, teste de restauração)', 'esp.tic.seguranca', None),
 ('21/12', 'disc', 'Discursiva (backup e recovery) + bloco técnico', 'Remarcado para 06/01 (plano de recuperação de 31/12) · era: 1h30: discursiva real do CRQ-RS · 3 h: 40 C/E de infra, redes e segurança em modo prova + correção', 'disc.tic esp.tic.infra esp.tic.redes esp.tic.seguranca', None),
 ('22/12', 'nuc', 'Banco de dados', 'Remarcado para 03/01 (plano de recuperação de 31/12) · era: Modelo relacional, chaves, normalização (1FN–3FN, FNBC), SQL (DDL/DML, joins, agregação), administração de SGBD · 30 C/E', 'esp.tic.bd', None),
 ('23/12', 'nuc', 'Engenharia de software + RLM', 'Remarcado para 04/01 e 05/01 (plano de recuperação de 31/12) · era: 3 h: ciclo de vida, Scrum/Kanban, UML, testes · 2 h: raciocínio lógico (proposições, equivalências, negação)', 'esp.tic.engsw basicos.rlm', None),
 ('24/12', 'p1', 'LP + Inglês técnico', 'Remarcado para 07/01 e 08/01 (plano de recuperação de 31/12) · era: 3 h: LP (concordância, regência, crase, coesão) · 2 h: Inglês técnico (textos de TI, itens reais) · P3 do dia (20 min, dentro do horário): Scrum: papéis, eventos e artefatos, 5–8 C/E', 'basicos.lp basicos.ingles esp.tic.engsw', None),
 ('25/12', 'rev', 'Revisão leve (Natal)', 'Flashcards de P2 e dos exclusivos · revisão espaçada · sem tema novo · P3 do dia (20 min, dentro do horário): níveis de teste: unidade, integração, sistema, aceitação, 5–8 C/E', 'comp esp.tic esp.tic.engsw', None),
 ('26/12', 'nuc', 'Fundamentos + RLM', 'Remarcado para 09/01 e 10/01 (plano de recuperação de 31/12) · era: 3 h: arquitetura, hardware/software, SO, internet/intranet, nuvem e virtualização (aproveitar o material do CGU) · 2 h: RLM (problemas, porcentagem, contagem)', 'esp.tic.fundamentos basicos.rlm', None),
 ('27/12', 'bloco', 'Bloco técnico + discursiva', 'Remarcado para 16/01 (plano de recuperação de 31/12) · era: 3 h: 40 C/E de BD, eng. de software e fundamentos · 1h30: discursiva real do CRP-SP (otimização de consultas)', 'esp.tic.bd esp.tic.engsw esp.tic.fundamentos disc.tic', None),
 ('28/12', 'p2', 'Ética, LAI e anticorrupção', 'Remarcado para 12/01 (plano de recuperação de 31/12) · era: Ética no serviço público, LAI (Lei 12.527), Lei Anticorrupção (12.846) · 30 C/E', 'esp.tic.etica comp.leg.anticorrupcao', None),
 ('29/12', 'p2', 'Constitucional + Administrativo', 'Remarcado para 13/01 (plano de recuperação de 31/12) · era: CF art. 5º e 196–200; Administrativo: conselhos profissionais, empregado público, PAD, atos e poderes · 30 C/E · P3 do dia (20 min, dentro do horário): virtualização: hipervisor tipo 1 × tipo 2 × contêiner, 5–8 C/E', 'comp.const comp.leg.cf comp.adm esp.tic.fundamentos', None),
 ('30/12', 'p1', 'RLM + LP em itens reais', 'Remarcado para saiu (LP e RLM entram em 05/01, 07/01 e 10/01) (plano de recuperação de 31/12) · era: 40 itens de P1 reais do acervo, por partes, com correção comentada · P3 do dia (20 min, dentro do horário): nuvem: IaaS, PaaS, SaaS e responsabilidade compartilhada, 5–8 C/E', 'basicos.rlm basicos.lp esp.tic.fundamentos', None),
 ('31/12', 'nuc', 'Políticas e auditoria de TIC + atendimento técnico estratégico', 'Remarcado para 14/01 e 15/01 (plano de recuperação de 31/12) · era: 2h30: PSI e normas internas, auditoria de TIC, controles internos e conformidade, SI nos processos · 15 C/E (era 10/12) · 2h30: suporte ao Sistema Cofen/Corens, pareceres e notas técnicas, Ouvidoria, treinamentos · 15 C/E (era 11/12) · P3 do dia (20 min, dentro do horário): gestão de ativos e CMDB, 5–8 C/E', 'esp.tic.auditoria esp.tic.atendimento', None),
 ('01/01', 'nuc', 'Redes + LP (era 19/12)', 'Material de 19/12 · 3 h: resumo aprofundado + caderno de redes (OSI/TCP-IP, IPv4/IPv6, sub-redes, DNS, VLAN, VPN, Wi-Fi) · 2 h: LP · Teste-se · feriado: dia de 5 h', 'esp.tic.redes basicos.lp', 'Redes'),
 ('02/01', 'nuc', 'Segurança da informação (era 20/12)', 'Material de 20/12 · CIDA, criptografia, hash, certificados, ataques, ISO 27001/27002 · resumo aprofundado + caderno + Teste-se', 'esp.tic.seguranca', 'Segurança'),
 ('03/01', 'nuc', 'Banco de dados (era 22/12)', 'Material de 22/12 · modelo relacional, normalização, SQL, administração de SGBD · resumo aprofundado + caderno + Teste-se · último dia de 5 h', 'esp.tic.bd', 'Banco de dados'),
 ('04/01', 'nuc', 'Engenharia de software (era 23/12, parte 1)', 'Material de 23/12 · resumo aprofundado da parte de eng. de software (ciclo de vida, Scrum/Kanban, UML, testes) + núcleos de eng. de software do caderno', 'esp.tic.engsw', 'Eng. de software'),
 ('05/01', 'p1', 'RLM (era 23/12, parte 2)', 'Material de 23/12 · RLM do resumo + núcleos de RLM do caderno + Teste-se do dia 23/12', 'basicos.rlm', None),
 ('06/01', 'disc', 'Discursiva: backup e recovery (era 21/12)', 'Material de 21/12 · 1h30: discursiva real do CRQ-RS no editor + corrigir pelo padrão de resposta · o bloco técnico de 40 itens fica para um dia de revisão', 'disc.tic esp.tic.infra', None),
 ('07/01', 'p1', 'Língua Portuguesa (era 24/12, parte 1)', 'Material de 24/12 · concordância, regência, crase e coesão + núcleos de LP do caderno · LP foi o ponto fraco do simulado 1', 'basicos.lp', 'LP'),
 ('08/01', 'p1', 'Inglês técnico + Scrum (era 24/12, parte 2)', 'Material de 24/12 · inglês técnico e Scrum: núcleos do caderno + Teste-se do dia 24/12', 'basicos.ingles esp.tic.engsw', 'Inglês técnico'),
 ('09/01', 'nuc', 'Fundamentos de TI (era 26/12, parte 1)', 'Material de 26/12 · arquitetura, hardware/software, SO, nuvem e virtualização + núcleos de fundamentos do caderno', 'esp.tic.fundamentos', 'Fundamentos'),
 ('10/01', 'p1', 'RLM (era 26/12, parte 2)', 'Material de 26/12 · RLM (problemas, porcentagem, contagem) + núcleos de RLM do caderno + Teste-se do dia 26/12', 'basicos.rlm', None),
 ('11/01', 'rev', 'Conferir a inscrição + revisão', 'ÚLTIMO DIA DA INSCRIÇÃO: conferir se foi paga · revisão espaçada e flashcards', 'comp esp.tic', None),
 ('12/01', 'p2', 'Ética, LAI e anticorrupção (era 28/12)', 'Material de 28/12 · resumo aprofundado + caderno (36 itens) + Teste-se', 'esp.tic.etica comp.leg.anticorrupcao', 'Ética, LAI, anticorrupção'),
 ('13/01', 'p2', 'Constitucional + Administrativo (era 29/12)', 'CF art. 5º e 196–200; conselhos profissionais, empregado público, PAD, atos e poderes · 20 C/E · P3 do dia: virtualização (tipo 1 × tipo 2 × contêiner)', 'comp.const comp.leg.cf comp.adm', 'Const. + Adm.'),
 ('14/01', 'nuc', 'Políticas e auditoria de TIC (era 31/12, parte 1)', 'PSI e normas internas, auditoria de TIC, controles internos e conformidade · 15 C/E', 'esp.tic.auditoria', 'Auditoria de TIC'),
 ('15/01', 'nuc', 'Atendimento técnico estratégico (era 31/12, parte 2)', 'Suporte ao Sistema Cofen/Corens, pareceres e notas técnicas, Ouvidoria, treinamentos · 15 C/E', 'esp.tic.atendimento', 'Atendimento'),
 ('16/01', 'disc', 'Discursiva: otimização de consultas (era 27/12)', 'Material de 27/12 · 1h30: discursiva real do CRP-SP no editor + padrão de resposta · o bloco de 40 itens em modo prova fica para um dia de revisão', 'disc.tic esp.tic.bd', None),
 ('17/01', 'sim', 'Simulado 2 · parte A: P1 + P2', '70 itens (P1 40 + P2 30) em 2 h, modo prova · sem gabarito até a parte B · compare com o simulado 1', 'basicos comp', None),
 ('18/01', 'sim', 'Simulado 2 · parte B: P3 + discursiva', '50 itens de P3 (1h15) + discursiva (45 min) · correção no dia seguinte', 'esp.tic disc.tic', None),
 ('19/01', 'ref', 'Correção do simulado 2 + reforço', 'Correção item a item, ledger, comparar com o simulado 1 · 1 h de reforço das lacunas com mais erros (LP de reescrita e interpretação em primeiro) · Leitura dirigida (15–20 min) para a discursiva de 20/01: COBIT 2019 e gestão de riscos de TIC', 'basicos comp esp.tic', None),
 ('20/01', 'disc', 'Discursiva real: indicadores e riscos (CREFITO-17)', '1h30: a discursiva mais parecida com a do 407 (era 02/01) · corrigir pelo padrão (CAC, OT, DLP) e lançar no ledger · a do CRMV-GO (monitoramento de redes) ficou de reserva', 'disc.tic esp.tic.govti esp.tic.gestao', None),
 ('21/01', 'bloco', 'Bloco P3 — exclusivos: gestão + auditoria + atendimento', '30 itens C/E em 1h15 (reais primeiro) + correção', 'esp.tic.gestao esp.tic.auditoria esp.tic.atendimento', None),
 ('22/01', 'p2', 'P2 — LGPD + anticorrupção', 'Revisão rápida da lei + 25 C/E reais · P3 do dia (20 min, dentro do horário): LAI: prazos, recursos e sigilo, 5–8 C/E', 'comp.leg.lgpd comp.leg.anticorrupcao esp.tic.etica', None),
 ('23/01', 'p1', 'RLM + Inglês técnico', '1 h: RLM · 1 h: Inglês técnico (itens reais) · P3 do dia (20 min, dentro do horário): monitoramento: SNMP, proativo × reativo, 5–8 C/E', 'basicos.rlm basicos.ingles esp.tic.infra', None),
 ('24/01', 'rev', 'Revisão da semana', 'Revisão espaçada, flashcards e lacunas em reforço · P3 do dia (20 min, dentro do horário): Wi-Fi: padrões 802.11 e WPA2/WPA3, 5–8 C/E', 'comp esp.tic esp.tic.redes', None),
 ('25/01', 'ref', 'Reforço das lacunas do ledger', 'Os 2–3 temas com mais erros abertos · teoria curta + 20 C/E reais · fechar ou manter lacuna · P3 do dia (20 min, dentro do horário): auditoria de TIC: planejamento, evidências e relatório, 5–8 C/E', 'esp.tic esp.tic.auditoria', None),
 ('26/01', 'p1', 'Língua Portuguesa', '20–25 itens reais de LP + revisão da lista de erros de língua · P3 do dia (20 min, dentro do horário): pareceres e notas técnicas: estrutura, 5–8 C/E · Leitura dirigida (15–20 min, dentro do horário) para a discursiva de 27/01: IN SGD/ME nº 94/2022: fiscalização, papéis dos fiscais e níveis mínimos de serviço', 'basicos.lp esp.tic.atendimento esp.tic.contratos', None),
 ('27/01', 'disc', 'Discursiva: inédita: fiscalização de contrato de TIC com SLA', '20–30 linhas em até 1 h · corrigir pelo padrão (CAC, OT, DLP) e lançar no ledger', 'disc.tic esp.tic.contratos', None),
 ('28/01', 'bloco', 'Bloco P3 — técnico: segurança + BD', '30 itens C/E em 1h15 (reais primeiro) + correção', 'esp.tic.seguranca esp.tic.bd', None),
 ('29/01', 'p2', 'P2 — Lei 14.133 + Constitucional/Administrativo', 'Revisão rápida da lei + 25 C/E reais · P3 do dia (20 min, dentro do horário): incidente × problema × requisição (ITIL), 5–8 C/E', 'comp.leg.licitacoes comp.const comp.adm esp.tic.govti', None),
 ('30/01', 'p1', 'RLM + Inglês técnico', '1 h: RLM · 1 h: Inglês técnico (itens reais) · P3 do dia (20 min, dentro do horário): backup completo, incremental e diferencial, 5–8 C/E', 'basicos.rlm basicos.ingles esp.tic.seguranca', None),
 ('31/01', 'sim', 'Simulado 3 · parte A: P1 + P2', '70 itens (P1 40 + P2 30) em 2 h, modo prova · sem gabarito até a parte B · P3 do dia (10 min, depois do simulado): flashcards de RAID 0, 1, 5, 6 e 10', 'basicos comp esp.tic.infra', None),
 ('01/02', 'sim', 'Simulado 3 · parte B: P3 + discursiva', '50 itens de P3 (1h15) + discursiva (45 min) · correção no dia seguinte · P3 do dia (10 min, depois do simulado): flashcards de portas e protocolos mais cobrados', 'esp.tic disc.tic esp.tic.redes', None),
 ('02/02', 'p1', 'Língua Portuguesa', '20–25 itens reais de LP + revisão da lista de erros de língua · P3 do dia (20 min, dentro do horário): sub-redes IPv4 e CIDR, 5–8 C/E', 'basicos.lp esp.tic.redes', None),
 ('03/02', 'disc', 'Discursiva: COREN-PR 2024: análise de dados', '20–30 linhas em até 1 h · corrigir pelo padrão (CAC, OT, DLP) e lançar no ledger', 'disc.tic esp.tic.bd', None),
 ('04/02', 'bloco', 'Bloco P3 — exclusivos: misto', '30 itens C/E em 1h15 (reais primeiro) + correção', 'esp.tic.contratos esp.tic.gestao esp.tic.auditoria', None),
 ('05/02', 'p2', 'P2 — Sistema Cofen/Corens (rodada 3)', 'Revisão rápida da lei + 25 C/E reais · P3 do dia (20 min, dentro do horário): criptografia simétrica × assimétrica e hash, 5–8 C/E', 'comp.leg.enfermagem esp.tic.seguranca', None),
 ('06/02', 'p1', 'RLM + Inglês técnico', '1 h: RLM · 1 h: Inglês técnico (itens reais) · P3 do dia (20 min, dentro do horário): SLA × OLA × contrato de apoio, 5–8 C/E', 'basicos.rlm basicos.ingles esp.tic.govti', None),
 ('07/02', 'rev', 'Revisão da semana', 'Revisão espaçada, flashcards e lacunas em reforço · o P3 de fiscais saiu (já coberto em 10/12); entram PMBOK 7, valor agregado e Scrum', 'comp esp.tic esp.tic.contratos', None),
 ('08/02', 'ref', 'Reforço das lacunas do ledger', 'Os 2–3 temas com mais erros abertos · teoria curta + 20 C/E reais · fechar ou manter lacuna · P3 do dia (20 min, dentro do horário): normalização: 1FN, 2FN e 3FN, 5–8 C/E', 'esp.tic esp.tic.bd', None),
 ('09/02', 'p1', 'Língua Portuguesa', '20–25 itens reais de LP + revisão da lista de erros de língua · P3 do dia (20 min, dentro do horário): SQL: JOIN, GROUP BY e HAVING, 5–8 C/E', 'basicos.lp esp.tic.bd', None),
 ('10/02', 'disc', 'Discursiva: CFP 2024: VLANs', '20–30 linhas em até 1 h · corrigir pelo padrão (CAC, OT, DLP) e lançar no ledger', 'disc.tic esp.tic.redes', None),
 ('11/02', 'bloco', 'Bloco P3 — técnico: fundamentos + eng. de software', '30 itens C/E em 1h15 (reais primeiro) + correção', 'esp.tic.fundamentos esp.tic.engsw', None),
 ('12/02', 'p2', 'P2 — Improbidade + LGPD (rodada final)', 'Revisão rápida da lei + 25 C/E reais · P3 do dia (20 min, dentro do horário): Scrum: papéis, eventos e artefatos, 5–8 C/E', 'comp.leg.improbidade comp.leg.lgpd esp.tic.engsw', None),
 ('13/02', 'p1', 'RLM + Inglês técnico', '1 h: RLM · 1 h: Inglês técnico (itens reais) · P3 do dia (20 min, dentro do horário): níveis de teste: unidade, integração, sistema, aceitação, 5–8 C/E', 'basicos.rlm basicos.ingles esp.tic.engsw', None),
 ('14/02', 'sim', 'Simulado 4 · parte A: P1 + P2', '70 itens (P1 40 + P2 30) em 2 h, modo prova · sem gabarito até a parte B · P3 do dia (10 min, depois do simulado): flashcards de virtualização: hipervisor tipo 1 × tipo 2 × contêiner', 'basicos comp esp.tic.fundamentos', None),
 ('15/02', 'sim', 'Simulado 4 · parte B: P3 + discursiva', '50 itens de P3 (1h15) + discursiva (45 min) · correção no dia seguinte · P3 do dia (10 min, depois do simulado): flashcards de nuvem: IaaS, PaaS, SaaS e responsabilidade compartilhada', 'esp.tic disc.tic esp.tic.fundamentos', None),
 ('16/02', 'p1', 'Língua Portuguesa', '20–25 itens reais de LP + revisão da lista de erros de língua · P3 do dia (20 min, dentro do horário): gestão de ativos e CMDB, 5–8 C/E · Leitura dirigida (15–20 min, dentro do horário) para a discursiva de 17/02: ITIL 4: gerenciamento de mudança, liberação e implantação', 'basicos.lp esp.tic.infra', None),
 ('17/02', 'disc', 'Discursiva: inédita: migração de sistema e atendimento aos Corens', '20–30 linhas em até 1 h · corrigir pelo padrão (CAC, OT, DLP) e lançar no ledger', 'disc.tic esp.tic.infra esp.tic.atendimento', None),
 ('18/02', 'bloco', 'Bloco P3 — P3 misto em modo prova', '30 itens C/E em 1h15 (reais primeiro) + correção · P3 do dia (20 min, dentro do horário): mudança normal, padrão e emergencial, 5–8 C/E', 'esp.tic esp.tic.govti', None),
 ('19/02', 'p2', 'P2 — P2 misto em modo prova', 'Revisão rápida da lei + 25 C/E reais · P3 do dia (20 min, dentro do horário): COBIT: governança × gestão, 5–8 C/E', 'comp esp.tic.gestao', None),
 ('20/02', 'p1', 'RLM + Inglês técnico', '1 h: RLM · 1 h: Inglês técnico (itens reais) · P3 do dia (20 min, dentro do horário): controles preventivos, detectivos e corretivos, 5–8 C/E', 'basicos.rlm basicos.ingles esp.tic.auditoria', None),
 ('21/02', 'sim', 'Simulado 5 (último) · parte A: P1 + P2', '70 itens (P1 40 + P2 30) em 2 h, modo prova · sem gabarito até a parte B · P3 do dia (10 min, depois do simulado): flashcards de ataques: phishing, DoS/DDoS, ransomware, MITM', 'basicos comp esp.tic.seguranca', None),
 ('22/02', 'sim', 'Simulado 5 (último) · parte B: P3 + discursiva', '50 itens de P3 (1h15) + discursiva (45 min) · correção no dia seguinte · P3 do dia (10 min, depois do simulado): flashcards de DNS: registros A, AAAA, MX, CNAME e PTR', 'esp.tic disc.tic esp.tic.redes', None),
 ('23/02', 'rev', 'Revisão final', 'Só flashcards, lacunas em reforço e a lista de erros de língua · sem tema novo · P3 do dia (20 min, dentro do horário): Active Directory: domínio, OU e GPO, 5–8 C/E', 'basicos comp esp.tic esp.tic.infra', None),
 ('24/02', 'rev', 'Revisão final', 'Só flashcards, lacunas em reforço e a lista de erros de língua · sem tema novo · P3 do dia (20 min, dentro do horário): Linux: permissões e comandos básicos, 5–8 C/E', 'basicos comp esp.tic esp.tic.fundamentos', None),
 ('25/02', 'rev', 'Revisão final', 'Só flashcards, lacunas em reforço e a lista de erros de língua · sem tema novo · P3 do dia (20 min, dentro do horário): VLAN e 802.1Q, 5–8 C/E', 'basicos comp esp.tic esp.tic.redes', None),
 ('26/02', 'rev', 'Revisão final', 'Só flashcards, lacunas em reforço e a lista de erros de língua · sem tema novo · P3 do dia (20 min, dentro do horário): certificado digital e ICP-Brasil, 5–8 C/E', 'basicos comp esp.tic esp.tic.seguranca', None),
 ('27/02', 'leve', 'Véspera', '30–40 min: lista de erros recorrentes · separar o que o edital exige · dormir cedo · P3 do dia (10 min): reler o resumo de indicadores: KPI × KGI × métrica', 'esp.tic.gestao', None),
 ('28/02', 'prova', 'PROVA COFEN (tarde)', 'Objetiva 120 itens + discursiva · chegar cedo · levar o que o edital exige (documento e caneta)', '', None),
]

MATERIAIS = {
 "27/11": [("Caderno: Lei 5.905 + ITIL", "https://claude.ai/artifact/RetWtNnJGjQ38PHtHMaTkv")],
 "28/11": [("Caderno: Decreto 94.406 + Res. 507 + backup", "https://claude.ai/artifact/98xoFMHYPV8ixkQ2rMkU7e")],
 "29/11": [("Caderno: Regimento + organograma + RAID", "https://claude.ai/artifact/V23X3FoiV9LKjoY3YAP3Mb")],
 "30/11": [("Caderno: Improbidade + portas e protocolos", "https://claude.ai/artifact/3u8M2pTPKQNnuwNo5SSURq")],
 "01/12": [("Caderno: Lei 9.784 + sub-redes IPv4", "https://claude.ai/artifact/UGqDRCdoPkmCHyhnt1fwVQ")],
 "02/12": [("Caderno: LGPD + criptografia", "https://claude.ai/artifact/8qM14KkjKqC3P3p2vL4vaf")],
 "09/12": [("Caderno: Lei 14.133 (contratações de TIC)", "https://claude.ai/artifact/RaaLvbnTUrRp3uZsix6uYc")],
 "10/12": [("Caderno: IN SGD 94 + SLA × OLA × UC", "https://claude.ai/artifact/DA6UGpVyPEwhiGcmpTMzUs")],
 "11/12": [("Caderno: ITIL 4", "https://claude.ai/artifact/FWDfpUR5zCuAi6HagmQjnb")],
 "12/12": [("Caderno: COBIT 2019 + riscos", "https://claude.ai/artifact/VnE7wsJ41kUNAHD9ozqhwq")],
 "13/12": [("Editor da discursiva: DNS (CFN 2024)", "https://claude.ai/artifact/925V9KqnFZihwSzqJUfFT5")],
 "14/12": [("Caderno: Planejamento e controle de TIC", "https://claude.ai/artifact/4joYJeyQSm4f7aqLeRLHFn")],
 "15/12": [("Simulado 1 · P1 Básicos", "https://claude.ai/artifact/WDtu4t57LwNbYnUFbDjaEq"), ("Simulado 1 · P2 Complementares", "https://claude.ai/artifact/LDX5LZDbUcrJL4AbuPSrmw"), ("Simulado 1 · P3 Específicos", "https://claude.ai/artifact/13J5c6BmTkZ2as5EjXnAQW"), ("Simulado 1 · Discursiva", "https://claude.ai/artifact/TVZBAiCKvxZzL93mXqDcq1")],
 "16/12": [("Caderno: Língua Portuguesa + SQL", "https://claude.ai/artifact/SxhyxjjKf8twV6uKhPGwvR")],
 "17/12": [("Caderno: servidores e gestão de ativos", "https://claude.ai/artifact/L61phSQY1TXxKnBAi8iVY6")],
 "18/12": [("Caderno: backup, continuidade e migração", "https://claude.ai/artifact/GobaWEDdirgd8a1WqZkhba")],
 "19/12": [("Caderno: redes + Língua Portuguesa", "https://claude.ai/artifact/6BVeZQ8NwGm4GCmsJNc47N")],
 "20/12": [("Caderno: segurança da informação", "https://claude.ai/artifact/ThH7MYpcMtJnapF5xc66Yx")],
 "21/12": [("Discursiva: backup e recovery (CRQ-RS)", "https://claude.ai/artifact/2jj6UNUg2MUqVPFjoLmL7B"), ("Bloco técnico (modo prova)", "https://claude.ai/artifact/Pz4TqQCh4ModKhoyhuqUq1")],
 "22/12": [("Caderno: banco de dados", "https://claude.ai/artifact/L6TZffcZsAncCt78qLJCdZ")],
 "23/12": [("Caderno: eng. de software + RLM", "https://claude.ai/artifact/3GtWWEHp9UcRysgyr1bq5B")],
 "24/12": [("Caderno: LP + Inglês + Scrum", "https://claude.ai/artifact/H1mC9gCTbHsUbR7vNnZxCp")],
 "25/12": [("Caderno: revisão leve + níveis de teste", "https://claude.ai/artifact/GnXuva2V3VM7wtetCQrHFm")],
 "26/12": [("Caderno: fundamentos de TI + RLM", "https://claude.ai/artifact/S4XukDEQiLKuwyM3UmR3za")],
 "27/12": [("Discursiva: otimização de consultas", "https://claude.ai/artifact/XmrRCB5mTWd785AaGvTRhW"), ("Bloco técnico (modo prova)", "https://claude.ai/artifact/1PWz3pn1BojkScfrvQP8z6")],
 "28/12": [("Caderno: ética, LAI e anticorrupção", "https://claude.ai/artifact/3VBTb86a2tFjstqqi5C7sd")],
}

# Material de estudo (resumo aprofundado, folha, gabarito, PDFs, flashcards, áudio): um link por dia
# para a página "Material de estudo · COFEN 2026" (tools/material_site.py), na âncora do dia.
MATERIAL_URL = "https://claude.ai/artifact/VQnJoLeXJwZRdu7R8ZXYqf"
for _p in sorted((pathlib.Path(__file__).resolve().parent.parent / "revisao").glob("20??-??-??_*")):
    _d = _p.name[:10]
    _k = f"{_d[8:10]}/{_d[5:7]}"
    MATERIAIS.setdefault(_k, []).insert(0, ("Material de estudo (leitura + PDFs)", f"{MATERIAL_URL}#d-{_d}"))

# Plano de recuperação (31/12): a Gaby estava no material de 19/12. O conteúdo de 19/12 a 31/12 foi
# remarcado para 01/01–16/01; cada dia novo mostra os links do dia de origem.
REMARCADO = {
 "01/01": ["19/12"], "02/01": ["20/12"], "03/01": ["22/12"], "04/01": ["23/12"], "05/01": ["23/12"],
 "06/01": ["21/12"], "07/01": ["24/12"], "08/01": ["24/12"], "09/01": ["26/12"], "10/01": ["26/12"],
 "12/01": ["28/12"], "16/01": ["27/12"],
}
for _novo, _orig in REMARCADO.items():
    for _o in _orig:
        MATERIAIS.setdefault(_novo, []).extend((f"{_n} (de {_o})", _u) for _n, _u in MATERIAIS.get(_o, []))

# Notebooks do NotebookLM (conta Google da Gaby), renomeados em 31/12 com a data em que ela estuda
# cada um: "DD/MM · tema (material de DD/MM)". Um link por dia no painel; dia novo: acrescentar aqui.
NB = "https://notebook.google.com/notebook/"
NOTEBOOKS = {
 "01/01": NB + "33839173-5619-450d-a247-aece530ecec3",  # Redes + LP (material de 19/12)
 "02/01": NB + "11dfa978-63b0-418f-9050-73463b21f4fa",  # Segurança da informação (20/12)
 "03/01": NB + "ff396d86-5687-4674-b8fa-e3271dd58c22",  # Banco de dados (22/12)
 "04/01": NB + "56d8baf0-e07d-4ba9-a8f5-dce0d2122ec7",  # Eng. software + RLM (23/12)
 "05/01": NB + "56d8baf0-e07d-4ba9-a8f5-dce0d2122ec7",
 "06/01": NB + "5ccee8b1-2122-4bdc-823d-ca113ddaf7e3",  # Discursiva backup + modo prova (21/12)
 "07/01": NB + "b780a170-7e3c-4bfa-a55c-7a2e7a995386",  # LP + Inglês + Scrum (24/12)
 "08/01": NB + "b780a170-7e3c-4bfa-a55c-7a2e7a995386",
}
for _k, _u in NOTEBOOKS.items():
    MATERIAIS.setdefault(_k, []).insert(0, ("Notebook do NotebookLM (áudios e cartões)", _u))

FERIADOS = {
 "25/12": "Natal",
 "01/01": "Confraternização Universal",
 "09/02": "Carnaval",
 "10/02": "Quarta-feira de Cinzas",
}


def horas(d, tipo):
    """Pedido de 27/11: 2 h por dia até 14/12; 5 h por dia de 15/12 a 03/01; 2 h por dia depois. Todos os dias."""
    if tipo == "prova":
        return 0
    if d == "27/02":
        return 0.5
    x = D(d)
    if D("15/12") <= x <= D("03/01"):
        return 5
    return 2


MD_CABECALHO = [
 "# Cronograma — COFEN 2026 · Cargo 407 Analista de TIC — Gaby", "",
 "**Prova:** 28/02/2027 (domingo, tarde) · **Estudo:** 27/11/2026 → 27/02/2027, todos os dias  ",
 "**Formato:** Quadrix C/E (+1/−1), 120 itens (P1 40 · P2 30 · P3 50) + discursiva de 20–30 linhas  ",
 "**Mínimos:** P1 ≥ 10 · P2 ≥ 8 · P3 ≥ 12 · objetiva ≥ 34 · discursiva ≥ 5  ",
 "**Painel:** `cronograma.html` (marca feito/parcial, horas e notas). Fonte: `plano.py` (rodar `python3 pessoal/gaby/cronograma/plano.py` depois de editar).", "",
 "## Capacidade", "",
 "| Período | Horas/dia | Total |",
 "|---------|-----------|-------|",
 "| 27/11 → 14/12 | 2 h | 36 h |",
 "| 15/12 → 03/01 | 5 h | 100 h |",
 "| 04/01 → 27/02 | 2 h | ~110 h |", "",
 "**Dia de 2 h:** 10 min de revisão espaçada · 40–50 min de teoria · 40 min de C/E · 20–30 min de correção e ledger.  ",
 "**Leituras dirigidas:** 5 leituras curtas (15–20 min) na véspera das discursivas dos blocos que a CGU não cobriu: 12/12, 20/12, 05/01, 26/01 e 16/02. Peça `leitura dirigida` no dia.  ",
 "**P3 todo dia:** nos dias sem tema do P3, entra um “P3 do dia” de 20 min (10 min nos simulados e na véspera), um tópico curto com 5–8 C/E, em rodízio por todos os 12 blocos.  ",
 "**Perdeu um dia:** não dobre o seguinte; o tema vai para a próxima segunda (reforço) ou para um dia de revisão.  ",
 "**Aproveitamento do CGU:** redes, Linux, Windows/AD, nuvem e virtualização já têm material; na fase 2 eles entram como revisão com itens Quadrix, não como teoria do zero.  ",
 "**Pedidos:** `material do dia` · `N itens <tag>` · `corrigir meu gabarito` · `corrigir minha discursiva` · `ajustar cronograma`", "",
 "## Fases", "",
 "| Fase | Período | Objetivo |",
 "|------|---------|----------|",
]

MD_POS_FASES = ["", "**Prazos:** inscrição até **11/01/2027** (taxa R$ 100) · simulado 1 completo em **15/12** (feito em 30/12); simulados em dois dias em 17–18/01 (simulado 2), 31/01–01/02, 14–15/02 e 21–22/02.", ""]

MD_RODAPE = [
 "## Checklist", "",
 "### P2 e Sistema Cofen/Corens",
 "- [ ] Lei 5.905, Decreto 94.406, Res. COFEN 507/2016, 726/2023, 751/2024",
 "- [ ] Improbidade · Lei 9.784 · LGPD · Lei 14.133 · Anticorrupção",
 "- [ ] Constitucional (art. 5º, 196–200) · Administrativo", "",
 "### P3 — exclusivos do 407",
 "- [ ] Contratos de TIC (IN SGD 94/2022) · governança (ITIL, COBIT) · gestão de TIC",
 "- [ ] Políticas, normas e auditoria · atendimento técnico estratégico", "",
 "### P3 — técnico",
 "- [ ] Infra (servidores, ativos, migração, backup) · redes · segurança",
 "- [ ] Banco de dados · eng. de software · fundamentos · ética/LAI", "",
 "### P1 e discursiva",
 "- [ ] LP, RLM e Inglês técnico com itens reais",
 "- [ ] 11 discursivas avulsas + 6 nos simulados", "",
 "## Ajustes", "",
 "Ledger: `pessoal/gaby/cronograma/lacunas.yaml`. Depois de cada simulado: `diagnóstico de gaps` e `ajustar cronograma`.", "",
 "- **27/11:** plano criado com o foco só no COFEN (inscrição da CGU perdida). Horas informadas pela Gaby: 2 h/dia até 14/12, 5 h/dia de 15/12 a 03/01, 2 h/dia depois; todos os dias. Começo direto pelo cronograma, sem diagnóstico prévio: o simulado de 15/12 faz esse papel.",
 "- **27/11:** corrigida a descrição de 28/11 e 29/11: a Res. COFEN 507/2016 é o Código de Ética dos Empregados Públicos do Sistema Cofen/Corens (não fiscalização); a 726/2023 é o Regimento Interno do Cofen e a 751/2024, o organograma.",
 "- **27/11 (pedido):** leituras dirigidas na véspera de 5 discursivas (12/12, 20/12, 05/01, 26/01, 16/02), dentro do horário do dia.",
 "- **31/12 (pedido):** plano de recuperação. A Gaby estava no material de 19/12. O conteúdo de 19/12 a 31/12 foi remarcado para 01/01–16/01 (01–03/01 ainda com 5 h; depois, os dias de 5 h viram dois dias de 2 h). Saíram para caber: revisões leves de 25/12 e 01/01, o dia 30/12 (LP e RLM em itens reais; LP e RLM entram em 05/01, 07/01 e 10/01), os blocos técnicos de 40 itens de 21/12 e 27/12 (ficam para dias de revisão), as discursivas CFO 2024, CRF-PR 2025 e CRMV-GO 2025 (reserva) e a rotação da fase 3 de 04/01 a 19/01. O simulado 2 foi para 17–18/01 (em dois dias); os seguintes viraram 3, 4 e 5. A partir de 20/01, a rotação da fase 3 segue igual.",
 "- **31/12 (pedido):** notebooks do NotebookLM organizados pelo plano novo: os de 19, 20, 21, 22, 23 e 24/12 foram renomeados para \"DD/MM · tema (material de DD/MM)\" com a data em que serão estudados (01/01 a 08/01), e cada dia do painel ganhou o link \"Notebook do NotebookLM\". Ainda não existem os notebooks de 26/12 (09–10/01), 28/12 (12/01) e 27/12 (16/01): pedir \"crie o notebook do dia X\" com o app aberto no computador dela.",
 "- **27/11 (pedido):** P3 todo dia. Os 59 dias sem tema do P3 ganharam um “P3 do dia” curto (20 min dentro do horário; 10 min nos simulados e na véspera), em rodízio de 34 tópicos pelos 12 blocos.",
]

if __name__ == "__main__":
    cg.gerar(
        pathlib.Path(__file__).resolve().parent, trilha="tic",
        fases=FASES, dias=DIAS, materiais=MATERIAIS, feriados=FERIADOS, horas=horas,
        md_cabecalho=MD_CABECALHO, md_pos_fases=MD_POS_FASES, md_rodape=MD_RODAPE,
    )
