# Resumo aprofundado — 02/12 · LGPD (Lei 13.709/2018) + criptografia

> **Prova:** P2 Conhecimentos complementares (legislação) e P3 (segurança da informação).
> **Fontes oficiais usadas:** Lei nº 13.709/2018, texto compilado ([Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)); Lei nº 15.352/2026 ([Planalto](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15352.htm)); NIST FIPS 197 (AES) e FIPS 180-4 (SHA); MP 2.200-2/2001 (ICP-Brasil).
> **Novidade de 2026:** a Lei 15.352/2026 transformou a **Autoridade** Nacional de Proteção de Dados em **Agência Nacional de Proteção de Dados**, com a mesma sigla, **ANPD**. Agora é uma **agência reguladora** (autarquia de natureza especial), **vinculada ao Ministério da Justiça e Segurança Pública**, com autonomia funcional, técnica, decisória, administrativa e financeira. Itens baseados no texto antigo podem dizer "Autoridade": a sigla e as competências são as mesmas.

## 1. Por que este assunto cai

O Cofen trata dados de centenas de milhares de profissionais: cadastro, CPF, endereço e até dados de saúde em processos éticos. A Quadrix cobra **definições**, **bases legais**, **dados sensíveis**, **direitos do titular**, **papéis** (controlador, operador, encarregado) e o **tratamento pelo poder público**.

## 2. Alcance e exceções (arts. 1º a 4º)

- A LGPD protege os direitos de **liberdade e privacidade** e o livre desenvolvimento da personalidade da **pessoa natural**. Vale para meios **digitais e físicos**, para pessoas de direito **público e privado**.
- **Não se aplica (art. 4º)** ao tratamento feito por **pessoa natural para fins particulares e não econômicos**; para fins **exclusivamente jornalísticos, artísticos ou acadêmicos** (no acadêmico, aplicam-se os arts. 7º e 11); para **segurança pública, defesa nacional, segurança do Estado ou investigação e repressão penal** (que terão lei específica); e a dados vindos do exterior que não sejam objeto de tratamento no Brasil, nas condições da lei.

## 3. Definições (art. 5º)

| Termo | Definição |
|---|---|
| **Dado pessoal** | informação relacionada a pessoa natural **identificada ou identificável** |
| **Dado pessoal sensível** | origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização de caráter religioso, filosófico ou político, dado referente à **saúde** ou à **vida sexual**, dado **genético** ou **biométrico**, quando vinculado a uma pessoa natural |
| **Dado anonimizado** | dado de titular que **não pode ser identificado**, com os meios técnicos razoáveis; em regra, **não é dado pessoal** (art. 12), salvo se a anonimização puder ser revertida |
| **Pseudonimização** | o dado perde a associação direta com o titular, mas pode voltar a ser associado com informação mantida separadamente (art. 13, § 4º). **Continua sendo dado pessoal** |
| **Controlador** | quem toma as **decisões** sobre o tratamento |
| **Operador** | quem realiza o tratamento **em nome** do controlador |
| **Encarregado** (DPO) | pessoa indicada pelo controlador (e pelo operador) para ser **canal de comunicação** entre controlador, titulares e ANPD |
| **Agentes de tratamento** | o controlador e o operador (o encarregado **não** é agente de tratamento) |

**Pegadinha:** **perfil comportamental** (hábitos de consumo, por exemplo) **não** está na lista de dados sensíveis. **Dado financeiro** também não.

## 4. Princípios (art. 6º)

Boa-fé e mais **dez princípios**: **finalidade**, **adequação**, **necessidade** (mínimo necessário), **livre acesso**, **qualidade dos dados**, **transparência**, **segurança**, **prevenção**, **não discriminação** e **responsabilização e prestação de contas**.

## 5. Bases legais (arts. 7º e 11)

| Dado pessoal comum (art. 7º) | Dado pessoal **sensível** (art. 11) |
|---|---|
| I consentimento | consentimento **específico e destacado**, para finalidades específicas |
| II cumprimento de obrigação legal ou regulatória | obrigação legal ou regulatória |
| III **execução de políticas públicas** pela administração | execução de políticas públicas previstas em leis ou regulamentos |
| IV estudos por órgão de pesquisa (anonimização sempre que possível) | estudos por órgão de pesquisa |
| V execução de **contrato** ou procedimentos preliminares | — (não há "contrato" no art. 11) |
| VI exercício regular de direitos em processo | exercício regular de direitos, inclusive em contrato |
| VII proteção da vida ou da incolumidade física | proteção da vida ou da incolumidade física |
| VIII tutela da saúde, por profissionais ou serviços de saúde | tutela da saúde |
| IX **legítimo interesse** | **não existe** |
| X **proteção do crédito** | **não existe** |
| | **garantia da prevenção à fraude** e à segurança do titular, em identificação e autenticação |

- O **consentimento não é a única base** nem a "principal": todas as bases têm o mesmo valor.
- Consentimento: manifestação **livre, informada e inequívoca**, para finalidade determinada; pode ser **revogado a qualquer tempo**, de forma gratuita e facilitada.
- **Crianças (art. 14):** tratamento no **melhor interesse**; para dados de **criança**, consentimento específico e em destaque de pelo menos **um dos pais ou responsável legal**.

## 6. Direitos do titular (arts. 17 a 22)

Mediante requisição, **gratuitamente**: confirmação da existência de tratamento; **acesso**; **correção**; anonimização, bloqueio ou eliminação de dados desnecessários ou excessivos; **portabilidade**; eliminação dos dados tratados com consentimento; informação sobre **compartilhamento**; informação sobre a possibilidade de **não consentir** e as consequências; **revogação** do consentimento. Também pode pedir **revisão de decisões automatizadas** (art. 20).

## 7. Poder público (arts. 23 a 32)

- O tratamento pelo poder público deve atender à sua **finalidade pública**, na persecução do **interesse público**, para executar competências legais ou cumprir atribuições do serviço público. **Não depende de consentimento** quando apoiado nessas bases.
- Deve **informar** as hipóteses em que trata dados (fonte normativa, finalidade, procedimentos), de preferência no site, e **indicar um encarregado**.
- **Compartilhamento** entre entes públicos: para execução de políticas públicas e atribuições legais. **Transferência a entidades privadas** é **vedada**, salvo as exceções da lei (execução descentralizada de atividade pública, dados acessíveis publicamente, previsão legal ou contrato/convênio, prevenção de fraudes).

## 8. Governança, segurança e incidentes

- **Registro** das operações de tratamento: controlador **e** operador (art. 37).
- **Relatório de impacto à proteção de dados pessoais** (RIPD): pode ser exigido pela ANPD do controlador (art. 38).
- **Segurança (art. 46):** medidas **técnicas e administrativas** contra acessos não autorizados e situações acidentais ou ilícitas, **desde a concepção** do produto ou serviço (*privacy by design*).
- **Incidente (art. 48):** o **controlador** deve comunicar à **ANPD e ao titular** o incidente que possa causar **risco ou dano relevante**, em prazo razoável. A regulamentação da ANPD (Resolução CD/ANPD nº 15/2024) fixou **3 dias úteis** a partir do conhecimento de que o incidente afetou dados pessoais, para comunicar a ANPD e os titulares; a comunicação pode ser **complementada em 20 dias úteis**. Agentes de pequeno porte têm prazo em dobro.

## 9. Sanções administrativas (art. 52)

- **Advertência**; **multa simples** de até **2% do faturamento** no Brasil, **limitada a R$ 50 milhões por infração**; **multa diária**; **publicização** da infração; **bloqueio** e **eliminação** dos dados; suspensão parcial do banco de dados e do tratamento; **proibição** parcial ou total do tratamento.
- **Entidades e órgãos públicos:** **não** se aplicam as **multas** (art. 52, § 3º); as demais sanções sim, sem prejuízo da Lei de Improbidade e da Lei de Acesso à Informação.
- Quem aplica: **exclusivamente a ANPD**.

## 10. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| dado sensível pode ser tratado com base no legítimo interesse | **não** (o art. 11 não tem legítimo interesse) |
| perfil de consumo é dado sensível | **não** está na lista do art. 5º, II |
| o consentimento é obrigatório para todo tratamento | é **uma** das dez bases |
| o encarregado é agente de tratamento | agentes são **controlador e operador** |
| o operador decide sobre o tratamento | quem decide é o **controlador** |
| dado pseudonimizado deixa de ser pessoal | continua **pessoal** (anonimizado é que não é) |
| órgão público pode levar multa de até R$ 50 milhões | multas **não** se aplicam a órgãos públicos |
| a LGPD vale só para meio digital | **digital e físico** |
| a LGPD se aplica à investigação criminal | **não** (art. 4º, III) |

## 11. P3 do dia — criptografia

| | Simétrica | Assimétrica | Hash |
|---|---|---|---|
| Chaves | **uma**, compartilhada | **par**: pública e privada | não tem chave (HMAC usa uma) |
| Velocidade | rápida | lenta | rápida |
| Exemplos | **AES**, 3DES, ChaCha20 | **RSA**, ECC, Diffie-Hellman (troca de chaves) | **SHA-256**, SHA-3; MD5 e SHA-1 estão quebrados |
| Garante | confidencialidade | confidencialidade, assinatura, troca de chaves | **integridade** |
| Problema | distribuir a chave com segurança | desempenho | é de **mão única** (não se "decifra") |

- **Para cifrar para alguém:** usa-se a **chave pública do destinatário**; só a privada dele abre.
- **Assinatura digital:** calcula-se o hash e cifra-se com a **chave privada do remetente**; qualquer um confere com a **pública**. Garante **autenticidade, integridade e não repúdio**, **não** confidencialidade.
- **Na prática (TLS, HTTPS):** a assimétrica troca uma chave de sessão, e a simétrica cifra os dados. É a criptografia **híbrida**.
- **Certificado digital:** liga uma chave pública a um titular, assinado por uma **Autoridade Certificadora**. No Brasil, a **ICP-Brasil** (MP 2.200-2/2001) dá a documentos assinados com seus certificados presunção de veracidade em relação aos signatários. Detalhes no resumo de 20/12.
- **AES** (NIST FIPS 197): blocos de **128 bits**, chaves de **128, 192 ou 256 bits**.

## 12. Quadro de memorização

- **Sensível:** raça, religião, política, sindicato, saúde, vida sexual, genético, biométrico. **Perfil de consumo não.**
- Sensível **não** tem **legítimo interesse** nem **proteção do crédito**; tem **prevenção à fraude**.
- **Controlador decide · operador executa · encarregado faz a ponte.**
- **2% · R$ 50 milhões · por infração · nunca para órgão público.**
- **ANPD** = agora **Agência** Nacional de Proteção de Dados (Lei 15.352/2026), vinculada ao **MJSP**.
- Cifrar: **pública do destinatário** · assinar: **privada do remetente**.

## Fontes

- Lei nº 13.709, de 14 de agosto de 2018 (texto compilado): <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm>
- Lei nº 15.352, de 25 de fevereiro de 2026: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15352.htm>
- ANPD, Resolução CD/ANPD nº 15/2024 (comunicação de incidente de segurança): <https://www.gov.br/anpd>
- NIST FIPS 197 (AES) e FIPS 180-4 (SHA): <https://csrc.nist.gov>
- Medida Provisória nº 2.200-2/2001: <https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm>
