# Resumo aprofundado — 16/12 · Língua Portuguesa (Quadrix) e redação oficial + SQL: consultas, agrupamento e junções

> **Prova:** P1 Conhecimentos básicos (Língua Portuguesa) e P3 (banco de dados).
> **Fontes oficiais usadas:** *Manual de Redação da Presidência da República*, 3ª edição (2018) ([planalto.gov.br](https://www4.planalto.gov.br/centrodeestudos/assuntos/manual-de-redacao-da-presidencia-da-republica)); Decreto nº 9.758/2019 (formas de tratamento) ([Planalto](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/decreto/d9758.htm)); Academia Brasileira de Letras, VOLP; norma-padrão conforme as gramáticas de referência (Bechara, Cunha e Cintra); documentação oficial do PostgreSQL e do padrão SQL (ISO/IEC 9075).

## 1. Como a Quadrix cobra Língua Portuguesa

- Os itens partem de um **texto** e pedem: compreensão (o que o texto **afirma** ou **permite concluir**), **reescrita** ("mantém a correção gramatical e o sentido original"), classe e função de palavras, concordância, regência, crase e pontuação.
- **Leia o comando** antes do texto: "correção gramatical" e "sentido" são dois testes separados. Reescrita correta com sentido mudado é **E**.
- **Compreensão:** o item só é **C** se o texto **sustentar**. Desconfie de palavras que **ampliam** ("todos", "sempre", "igualmente") e de **juízos de valor** que o autor não fez.

## 2. Reescrita, coesão e referência

- **Conectivos:** a substituição precisa manter a **relação** de sentido.

| Relação | Conectivos equivalentes |
|---|---|
| adição | e, além disso, também, não só… mas também |
| oposição (adversativa) | mas, porém, contudo, todavia, no entanto, entretanto |
| concessão | embora, ainda que, mesmo que, apesar de (com verbo no subjuntivo: "embora **seja**") |
| causa | porque, visto que, já que, uma vez que, porquanto |
| conclusão | portanto, logo, por isso, assim, por conseguinte |
| condição | se, caso, desde que (condicional), contanto que |
| proporção | à medida que, à proporção que (≠ "na medida em que", causal) |
| contraste simultâneo | enquanto, ao passo que |

- **"O que"** depois de vírgula retoma a **oração inteira** anterior.
- **Pronome relativo:** "onde" só para **lugar físico**; "cujo" indica posse e **não admite artigo** depois ("cujo **o**" é erro); "que" retoma o termo imediatamente anterior, salvo indicação.
- **Gerúndio** de consequência ("criando") pode virar "e cria", mantendo o sentido.

## 3. Concordância

- **Sujeito posposto** concorda normalmente: "**Começaram** a chamar a atenção **as diferenças**". Pergunte "o quê?" ao verbo e procure **depois** dele.
- **Haver** no sentido de **existir** ou **tempo decorrido** é **impessoal**: "**houve** problemas", "**há** anos". Na locução, o auxiliar também fica no singular: "**deve haver** falhas".
- **Fazer** (tempo) é impessoal: "**faz** dois anos".
- **Existir, ocorrer, acontecer** são pessoais: "**existem** falhas".
- **Voz passiva sintética:** "**Vendem-se** computadores" (o verbo concorda com o sujeito paciente). Com verbo **transitivo indireto**, o "se" é índice de indeterminação e o verbo fica no singular: "**Precisa-se** de técnicos".
- **"A maioria de", "grande parte de" + plural:** o verbo pode ir ao singular ou ao plural.
- **Particípio na voz passiva** concorda com o sujeito: "**foram aprovadas** as contas".

## 4. Regência e crase

- **Crase** = fusão da preposição **a** com o artigo **a(s)** ou com "aquele(s), aquela(s), aquilo".
- **Não há crase:** antes de **palavra masculina**, de **verbo**, de pronomes que não aceitam artigo (ela, esta, Vossa Excelência), entre **palavras repetidas** ("cara a cara") e antes de "a" no singular seguido de palavra no plural ("a pessoas").
- **Obrigatória:** locuções femininas ("**às** vezes", "**à** medida que", "**à** noite"); indicação de **horas** ("**às** 14 h"); "**à** moda de" subentendida.
- **Facultativa:** antes de **pronome possessivo feminino** ("a/**à** sua equipe"), de **nome próprio feminino** e depois de **até** ("até a/**à** sede").
- **Regência que cai:** **assistir** (= ver) **a**: "assistir **ao** jogo"; **visar** (= pretender) **a**; **aspirar** (= desejar) **a**; **obedecer a**; **preferir** algo **a** outro (nunca "do que"); **implicar** (= acarretar) é **direto**: "implica **mudanças**"; **chegar a** um lugar (não "em").

## 5. Pontuação

- **Não se separa** com vírgula o **sujeito** do **verbo**, nem o verbo de seus **complementos**.
- **Obrigatória:** isolar **aposto explicativo**, **vocativo**, **expressões explicativas** ("isto é", "**por exemplo**"), **orações adjetivas explicativas** e **adjunto adverbial deslocado longo**; antes de "mas", "porém" e conjunções coordenadas adversativas.
- **Oração adjetiva:** **restritiva** (sem vírgula) limita o termo; **explicativa** (entre vírgulas) generaliza. "Os servidores **que faltaram** foram punidos" (só alguns) × "Os servidores, **que faltaram**, foram punidos" (todos faltaram). Tirar ou pôr as vírgulas **muda o sentido**.
- **Oração reduzida anteposta** ("Sendo assim,", "Concluída a análise,") pede vírgula.
- **Travessões** e **parênteses** podem substituir as vírgulas de uma intercalação.

## 6. Colocação pronominal e acentuação (o básico)

- **Próclise** obrigatória com palavras atrativas: negação ("**não se** sabe"), pronomes relativos, conjunções subordinativas, advérbios sem vírgula.
- **Não se inicia frase com pronome oblíquo átono** na norma-padrão ("**Me** disseram" → "Disseram-**me**").
- **Acordo Ortográfico (em vigor desde 2016):** caiu o trema; caiu o acento dos ditongos abertos **éi** e **ói** em paroxítonas ("ideia", "assembleia"); caiu o acento de "**voo**", "**creem**"; "**pôr**" (verbo) e "**pôde**" (passado) mantêm o acento diferencial.

## 7. Redação oficial (Manual da Presidência, 3ª ed., 2018)

- **Atributos:** **clareza e precisão**, **objetividade**, **concisão**, **coesão e coerência**, **impessoalidade**, **formalidade e padronização**, uso da **norma-padrão**. A **clareza** é a qualidade básica de todo texto oficial.
- **Padrão ofício:** a 3ª edição **aboliu** a distinção entre ofício, aviso e memorando: o termo **ofício** passou a valer para as três hipóteses.
- **Fechos:** **"Respeitosamente,"** para autoridades **de hierarquia superior**; **"Atenciosamente,"** para autoridades da **mesma hierarquia** ou **inferior**.
- **E-mail** pode ter valor documental, desde que observadas as formas de certificação exigidas.
- **Decreto 9.758/2019** (Executivo federal): o único pronome de tratamento para agentes públicos federais é **"senhor"** (e flexões), qualquer que seja o cargo. Ficam **vedadas** formas como Vossa Excelência, Excelentíssimo, Vossa Senhoria, Vossa Magnificência, doutor, ilustríssimo, digníssimo e respeitável. Exceções: comunicação com autoridades estrangeiras e com outros Poderes, MP, Defensoria, Tribunal de Contas ou outros entes que **exijam** tratamento especial.
- **Concordância com pronomes de tratamento:** verbo e possessivos na **3ª pessoa** ("Vossa Excelência **sabe** que **seu** pedido…"); o adjetivo concorda com o **sexo** da pessoa.

## 8. P3 do dia — SQL: consultas, agrupamento e junções

**Ordem lógica de execução de um SELECT** (diferente da ordem escrita):

| Ordem | Cláusula | Faz |
|---|---|---|
| 1 | **FROM / JOIN** | monta as tabelas |
| 2 | **WHERE** | filtra **linhas** (não aceita função de agregação) |
| 3 | **GROUP BY** | agrupa |
| 4 | **HAVING** | filtra **grupos** (aceita COUNT, SUM, AVG) |
| 5 | **SELECT** | escolhe colunas e calcula |
| 6 | **ORDER BY** | ordena (pode usar o apelido da coluna) |

```sql
SELECT uf, COUNT(*) AS total
FROM profissional
WHERE situacao = 'ATIVO'
GROUP BY uf
HAVING COUNT(*) > 1000
ORDER BY total DESC;
```

| Junção | Retorna |
|---|---|
| **INNER JOIN** | só as linhas que casam nos **dois** lados |
| **LEFT (OUTER) JOIN** | **todas** as da esquerda; NULL onde não casa à direita |
| **RIGHT (OUTER) JOIN** | todas as da direita |
| **FULL OUTER JOIN** | todas dos dois lados |
| **CROSS JOIN** | produto cartesiano (todas as combinações) |

- **NULL** significa "desconhecido": compare com **IS NULL** / **IS NOT NULL**, nunca com `= NULL`. `COUNT(*)` conta linhas; `COUNT(coluna)` **ignora NULL**.
- **`NOT IN` com subconsulta que retorna NULL** não traz nenhuma linha (a comparação vira desconhecida); prefira `NOT EXISTS`.
- **Categorias:** **DDL** (CREATE, ALTER, DROP, TRUNCATE) · **DML** (SELECT, INSERT, UPDATE, DELETE) · **DCL** (GRANT, REVOKE) · **TCL** (COMMIT, ROLLBACK, SAVEPOINT).
- **DISTINCT** elimina linhas repetidas; **UNION** elimina duplicatas e **UNION ALL** mantém.

## 9. Como a Quadrix cobra

| A banca escreve | O certo |
|---|---|
| "houveram problemas" | "**houve** problemas" (impessoal) |
| "existe falhas" | "**existem** falhas" (pessoal) |
| crase antes de verbo ("começou à trabalhar") | **sem crase** |
| prefiro isso **do que** aquilo | prefiro isso **a** aquilo |
| tirar as vírgulas da explicativa mantém o sentido | **muda** o sentido (vira restritiva) |
| ofício e memorando são expedientes distintos na 3ª ed. | todos passam a ser **ofício** |
| "Atenciosamente" para o superior | **"Respeitosamente"** |
| WHERE COUNT(*) > 10 | agregação vai no **HAVING** |
| `coluna = NULL` | **IS NULL** |
| LEFT JOIN só traz o que casa | traz **toda** a tabela da esquerda |

## 10. Quadro de memorização

- Reescrita: **correção E sentido**. Conectivo: **mesma relação**.
- **Haver = existir → singular sempre.**
- Crase: **nunca antes de masculino, verbo, "ela"**; **sempre em locução feminina e hora**.
- Vírgula: **nunca entre sujeito e verbo**; restritiva sem vírgula, explicativa com.
- Redação oficial: **clareza** acima de tudo · **ofício** para tudo · **Respeitosamente** (superior) × **Atenciosamente** (igual ou inferior) · tratamento **"senhor"** no Executivo federal.
- SQL: **WHERE filtra linha, HAVING filtra grupo · NULL só com IS.**

## Fontes

- Presidência da República, *Manual de Redação da Presidência da República*, 3ª edição (2018): <https://www4.planalto.gov.br/centrodeestudos/assuntos/manual-de-redacao-da-presidencia-da-republica>
- Decreto nº 9.758, de 11 de abril de 2019: <https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/decreto/d9758.htm>
- Academia Brasileira de Letras, *Vocabulário Ortográfico da Língua Portuguesa* (VOLP): <https://www.academia.org.br/nossa-lingua/busca-no-vocabulario>
- PostgreSQL, documentação oficial (SELECT, joins, NULL): <https://www.postgresql.org/docs/current/queries.html>
