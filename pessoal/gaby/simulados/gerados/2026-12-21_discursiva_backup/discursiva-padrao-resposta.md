# Padrão de resposta + espelho — Discursiva de 21/12/2026 (backup e recovery, CRQ-RS 2026)

> **Só abra depois de entregar o texto.**

## Espelho do conteúdo

| Aspecto | Para pontuar, o texto deve dizer… | CAC |
|---|---|---|
| **a) Importância + 3 práticas** | Backup preserva disponibilidade, integridade e recuperação dos dados do conselho (registro, fiscalização, certidões). **Pelo menos três** práticas, nomeadas: periodicidade conforme criticidade e perda aceitável (RPO); regra 3-2-1; cópia isolada/offline ou imutável; retenção e versionamento; teste periódico de restauração; criptografia e controle de acesso. | 1,0 |
| **b) Recovery com integridade** | Etapas em ordem: conter a falha e parar alterações → avaliar a extensão → escolher o ponto de recuperação íntegro mais recente → restaurar em ambiente controlado → aplicar incrementais/logs na ordem → verificar integridade e consistência (referencial, conciliação) → testes → retorno controlado à produção, com monitoramento e documentação. | 1,0 |
| **c) Medidas técnicas e administrativas** | Política formal de backup e recuperação (responsáveis, RPO/RTO); monitoramento e alertas; segregação de credenciais e autenticação forte; redundância (sem substituir backup, porque replica dado corrompido); proteção física e lógica das cópias; testes e exercícios do plano de recuperação; gestão de mudanças; capacitação. | 1,0 |

**Nota = [(CAC × 7) + (OT × 1,5) + (DLP × 1,5)] ÷ 3.** Mínimo 5,00. É um **estudo de caso**: cite o CRQ-V e o incidente (atualização que corrompeu dados + falha do storage).

## Padrão definitivo de resposta da Quadrix (CRQ-RS 2026)

Os procedimentos de backup são essenciais para preservar a disponibilidade, a integridade e a recuperabilidade das informações do CRQ-V, cuja perda pode interromper atividades de registro, fiscalização, arrecadação e emissão de certidões. As cópias devem seguir periodicidade definida conforme a criticidade dos sistemas e o limite aceitável de perda de dados. Entre as práticas recomendadas estão a estratégia 3-2-1, com três cópias em duas mídias e uma fora do ambiente principal; a manutenção de cópia isolada, offline ou imutável; a definição de retenção e versionamento; e a validação periódica da integridade e da efetiva restauração dos backups. As cópias também devem ser criptografadas e protegidas por controle de acesso.

Diante do incidente, a equipe deve inicialmente conter a falha, interromper alterações no ambiente afetado e identificar a extensão da corrupção e os serviços comprometidos. Em seguida, deve selecionar o ponto de recuperação íntegro mais recente e restaurar, em ambiente controlado, o banco de dados, os arquivos e as dependências necessárias. Quando disponíveis, backups incrementais e registros de transações podem ser aplicados na ordem correta para reduzir a perda de informações. Antes do retorno à produção, devem ser executadas verificações de integridade, consistência referencial e conciliação dos registros, além de testes funcionais e de acesso. A liberação deve ocorrer de forma controlada, com monitoramento e documentação das etapas executadas.

Para aumentar a confiabilidade do ambiente, o CRQ-V deve instituir política formal de backup, retenção e recuperação, com responsabilidades, prioridades, objetivos de tempo de recuperação e de perda aceitável de dados. Também deve adotar monitoramento automatizado, alertas de falha, segregação de credenciais, autenticação forte, redundância de equipamentos e repositórios e proteção física e lógica das cópias. A redundância melhora a disponibilidade, mas não substitui o backup, pois pode reproduzir dados corrompidos. Testes periódicos de restauração, exercícios do plano de recuperação de desastres, gestão de mudanças e capacitação da equipe completam as medidas necessárias para reduzir indisponibilidades e assegurar a continuidade dos serviços.
