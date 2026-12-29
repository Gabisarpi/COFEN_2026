# Resumo aprofundado — 01/12 · Processo administrativo federal (Lei 9.784/1999) + sub-redes IPv4

> **Prova:** P2 Conhecimentos complementares (legislação e direito administrativo) e P3 (redes).
> **Fontes oficiais usadas:** Lei nº 9.784/1999 ([Planalto](https://www.planalto.gov.br/ccivil_03/leis/l9784.htm)); Súmula 473 e Súmulas Vinculantes 5 e 21 do STF; RFC 950 e RFC 4632 (CIDR), RFC 1918 (faixas privadas).

## 1. Por que este assunto cai

A Lei 9.784 regula o processo administrativo na Administração Pública **federal**, e os conselhos profissionais, como autarquias federais, aplicam-na de forma subsidiária. A Quadrix cobra **prazos**, **o que não pode ser delegado**, **impedimento × suspeição**, **anulação × revogação** e **recurso**.

## 2. Abrangência e princípios (arts. 1º e 2º)

- Aplica-se à Administração federal **direta e indireta** e aos Poderes Legislativo e Judiciário no exercício de função administrativa (art. 1º). Leis específicas prevalecem; a 9.784 é **subsidiária** (art. 69).
- **Definições (art. 1º, § 2º):** **órgão** = unidade de atuação **sem personalidade jurídica**; **entidade** = unidade **com personalidade jurídica**; **autoridade** = servidor ou agente público **com poder de decisão**.
- **Princípios (art. 2º):** legalidade, finalidade, motivação, razoabilidade, proporcionalidade, moralidade, ampla defesa, contraditório, segurança jurídica, interesse público e eficiência.
- **Critérios (art. 2º, parágrafo único)** que caem: atuação conforme a lei e o **Direito**; objetividade no atendimento do interesse público; **divulgação oficial** dos atos, ressalvado o sigilo; adequação entre meios e fins (**vedada obrigação, restrição ou sanção além do necessário**); **formas simples**; **proibição de cobrança de despesas processuais**, salvo previsão legal (XI); **impulsão de ofício**, sem prejuízo da atuação dos interessados (XII); interpretação que melhor garanta o fim público, **vedada a aplicação retroativa de nova interpretação** (XIII).

## 3. Direitos e deveres do administrado (arts. 3º e 4º)

- Ser tratado com respeito; ter ciência da tramitação, **vista dos autos** e cópias; formular alegações e apresentar documentos antes da decisão.
- Fazer-se assistir **facultativamente por advogado**, salvo quando a lei o tornar obrigatório (art. 3º, IV).
- **STF, Súmula Vinculante 5:** a **falta de defesa técnica por advogado no processo administrativo disciplinar não ofende a Constituição**.
- Deveres: expor os fatos conforme a verdade, agir com lealdade e boa-fé, não agir de modo temerário.

## 4. Competência, delegação e avocação (arts. 11 a 17)

- A competência é **irrenunciável**; pode ser **delegada** ou **avocada** quando a lei permitir (art. 11).
- **Delegação (art. 12):** de parte da competência, a órgãos ou titulares **ainda que não hierarquicamente subordinados**, quando conveniente por razões técnicas, sociais, econômicas, jurídicas ou territoriais. Também vale para órgãos colegiados delegarem a seus presidentes.
- **Não podem ser delegados (art. 13):** **edição de atos normativos**, **decisão de recursos administrativos** e **matérias de competência exclusiva**. Gancho: **NO-RE-EX**.
- **O ato de delegação (art. 14):** publicado no meio oficial; especifica matérias, limites, duração e objetivos; é **revogável a qualquer tempo**; as decisões tomadas por delegação mencionam essa qualidade e **consideram-se editadas pelo delegado**.
- **Avocação (art. 15):** **temporária**, **excepcional** e justificada, de competência de órgão **hierarquicamente inferior**.
- Inexistindo competência legal específica, o processo começa perante a autoridade de **menor grau hierárquico** para decidir (art. 17).

## 5. Impedimento × suspeição (arts. 18 a 21)

| **Impedimento** (art. 18): presunção absoluta | **Suspeição** (art. 20): pode ser arguida |
|---|---|
| tenha **interesse direto ou indireto** na matéria | **amizade íntima** ou **inimizade notória** com algum dos interessados ou seus cônjuges, companheiros, parentes e afins até o **3º grau** |
| tenha participado ou venha a participar como **perito, testemunha ou representante**, ou se isso ocorre com cônjuge, companheiro, parente ou afim até o 3º grau | |
| esteja **litigando** judicial ou administrativamente com o interessado ou seu cônjuge ou companheiro | |
| **Dever de comunicar** e se abster; a **omissão é falta grave** para efeitos disciplinares (art. 19) | o indeferimento da alegação de suspeição pode ser objeto de recurso **sem efeito suspensivo** (art. 21) |

## 6. Prazos do processo (quadro que mais cai)

| Ato | Prazo |
|---|---|
| Praticar atos do órgão, da autoridade e dos administrados, sem disposição específica (art. 24) | **5 dias**, prorrogáveis até o **dobro** com justificativa |
| Intimação para comparecimento (art. 26, § 2º) | antecedência mínima de **3 dias úteis** |
| Parecer obrigatório (art. 42) | **15 dias**, salvo norma especial ou necessidade comprovada |
| Alegações finais após a instrução (art. 44) | **10 dias** |
| Decisão após concluída a instrução (art. 49) | **30 dias**, prorrogáveis por mais **30**, motivadamente |
| Interpor recurso (art. 59) | **10 dias** da ciência ou divulgação |
| Reconsideração pela autoridade que decidiu (art. 56, § 1º) | **5 dias**; se não reconsiderar, encaminha à superior |
| Decidir o recurso (art. 59, § 1º) | **30 dias** do recebimento dos autos, prorrogáveis por igual período |
| Alegações dos demais interessados no recurso (art. 62) | **5 dias úteis** |
| Anular atos favoráveis ao destinatário (art. 54) | **decadência de 5 anos**, salvo **má-fé** comprovada |

- **Contagem (art. 66):** começa a correr da cientificação oficial, **excluindo o dia do começo e incluindo o do vencimento**; se o vencimento cair em dia sem expediente, prorroga para o primeiro dia útil. Prazos expressos em dias são **contínuos** (não úteis), salvo disposição em contrário.

## 7. Anulação, revogação e convalidação (arts. 53 a 55)

- **Art. 53:** a Administração **deve anular** os atos **ilegais** e **pode revogar** os **inconvenientes ou inoportunos**, respeitados os direitos adquiridos. É a **autotutela**, já prevista na **Súmula 473 do STF**.
- **Art. 54:** o direito de **anular** atos que geram efeitos favoráveis ao destinatário **decai em 5 anos**, contados da prática do ato, **salvo má-fé**. Nos efeitos patrimoniais contínuos, conta da percepção do primeiro pagamento.
- **Art. 55:** atos com **defeitos sanáveis** podem ser **convalidados** pela própria Administração, se não lesarem o interesse público nem prejudicarem terceiros.

| | Anulação | Revogação |
|---|---|---|
| Motivo | **ilegalidade** | **conveniência e oportunidade** (mérito) |
| Quem faz | Administração (dever) e Judiciário | **só a Administração** |
| Efeitos | em regra **retroativos** (ex tunc) | **daqui para a frente** (ex nunc) |

## 8. Recurso e revisão (arts. 56 a 65)

- **Cabe recurso** das decisões administrativas, em face de razões de **legalidade e de mérito** (art. 56).
- Dirigido à **autoridade que proferiu a decisão**, que pode reconsiderar em 5 dias; se não reconsiderar, encaminha à superior.
- **Independe de caução**, salvo exigência legal (art. 56, § 2º). **STF, Súmula Vinculante 21:** é inconstitucional exigir **depósito ou arrolamento prévio** para admissão de recurso administrativo.
- Tramita por, no máximo, **três instâncias administrativas**, salvo disposição legal diversa (art. 57).
- Em regra, **sem efeito suspensivo**; a autoridade pode concedê-lo se houver justo receio de prejuízo de difícil reparação (art. 61).
- **Não é conhecido** (art. 63) quando interposto fora do prazo, perante órgão incompetente, por quem não seja legitimado ou depois de exaurida a esfera administrativa. O não conhecimento **não impede** a Administração de rever de ofício o ato ilegal.
- **Art. 64:** o órgão pode **confirmar, modificar, anular ou revogar** a decisão. Se puder resultar **gravame** ao recorrente, ele deve ser **cientificado para alegar antes** da decisão.
- **Revisão (art. 65):** processos que resultem em **sanção** podem ser revistos **a qualquer tempo**, a pedido ou de ofício, com **fatos novos** ou circunstâncias relevantes; da revisão **não pode resultar agravamento** da sanção.
- **Prioridade (art. 69-A):** pessoa com **60 anos ou mais**, pessoa com deficiência e portador de doença grave.

## 9. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| a delegação só cabe a subordinados | **ainda que não** hierarquicamente subordinados |
| pode-se delegar a decisão de recurso | **não** (art. 13) |
| o ato delegado é editado pelo delegante | **pelo delegado** |
| avocação é a regra quando conveniente | **excepcional e temporária** |
| amizade íntima gera impedimento | gera **suspeição** |
| a autoridade impedida pode atuar se declarar | deve **se abster**; a omissão é **falta grave** |
| a decisão deve sair em 10 dias da instrução | **30 dias** + 30 |
| o recurso tem efeito suspensivo | em regra **não tem** |
| prazo de recurso de 15 dias | **10 dias** |
| o recurso exige depósito prévio | **inconstitucional** (SV 21) |
| a Administração pode anular a qualquer tempo ato favorável | **5 anos**, salvo má-fé |
| a revisão pode agravar a sanção | **não pode** |

## 10. P3 do dia — sub-redes IPv4

- Endereço IPv4: **32 bits**, em 4 octetos. A **máscara** (ou o prefixo /n) diz quantos bits são da **rede**; o resto é do **host**.
- **Hosts utilizáveis** numa sub-rede = **2^(32 − n) − 2** (tira o endereço de **rede** e o de **broadcast**).

| Prefixo | Máscara | Endereços | Hosts úteis |
|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 (enlace ponto a ponto) |

**Passo a passo (exemplo 192.168.10.77/27):**

1. Tamanho do bloco: 256 − 224 = **32**.
2. Blocos no último octeto: 0, 32, **64**, 96…; 77 cai no bloco que começa em 64.
3. Rede = **192.168.10.64**; broadcast = 64 + 32 − 1 = **192.168.10.95**.
4. Hosts úteis: **.65 a .94** (30 hosts).

- **Faixas privadas (RFC 1918):** 10.0.0.0/8 · 172.16.0.0/12 (172.16 a 172.31) · 192.168.0.0/16. **Loopback:** 127.0.0.0/8. **APIPA** (link-local): 169.254.0.0/16, quando o DHCP falha.
- **Classes (histórico, ainda cobrado):** A 1–126 (/8) · B 128–191 (/16) · C 192–223 (/24) · D 224–239 (multicast) · E 240–255 (experimental). Hoje vale o **CIDR** (RFC 4632), sem classes.
- **Pegadinha:** a RFC 950 originalmente evitava usar a sub-rede zero e a de broadcast; hoje elas são usadas normalmente. Em prova, siga o comando.

## 11. Quadro de memorização

- **Não se delega: NO-RE-EX** (normativo, recurso, exclusivo).
- **5 · 3 úteis · 15 · 10 · 30+30**: atos, intimação, parecer, alegações finais, decisão.
- Recurso: **10 dias**, reconsideração em **5**, decisão em **30**, **3 instâncias**, sem efeito suspensivo, sem caução.
- **Anula** o ilegal (5 anos, salvo má-fé) · **revoga** o inconveniente · **convalida** o sanável.
- Revisão: **a qualquer tempo**, **nunca para pior**.
- Sub-rede: **bloco = 256 − máscara**; hosts = **2^bits − 2**.

## Fontes

- Lei nº 9.784, de 29 de janeiro de 1999: <https://www.planalto.gov.br/ccivil_03/leis/l9784.htm>
- STF, Súmula 473; Súmulas Vinculantes 5 e 21.
- RFC 1918 (*Address Allocation for Private Internets*): <https://www.rfc-editor.org/rfc/rfc1918>; RFC 4632 (CIDR): <https://www.rfc-editor.org/rfc/rfc4632>
