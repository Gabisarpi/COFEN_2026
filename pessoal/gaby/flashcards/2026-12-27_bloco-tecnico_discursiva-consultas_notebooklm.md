# Flashcards — Bloco técnico + discursiva (27/12/2026)

Fonte para o NotebookLM · COFEN 2026 · Cargo 407 Analista de TIC · banca Quadrix.

## Como usar no NotebookLM

1. Adicione este arquivo como fonte (no mesmo notebook do áudio do dia ou num notebook só de flashcards).
2. Na lista de fontes, deixe marcada só esta. No painel **Studio**, clique no lápis/“Personalizar” de **Flashcards** e cole o prompt abaixo.
3. Gere. Para treinar no formato da prova, gere também um **Teste/Quiz** com o mesmo prompt trocando “flashcards” por “itens certo/errado”.

**Prompt:**
> Crie exatamente 9 flashcards em português do Brasil, um para cada par PERGUNTA/RESPOSTA desta fonte, mantendo o texto da resposta sem acrescentar informação. Dificuldade: difícil.

---

### Cartão 1

**PERGUNTA:** Índice em banco de dados

**RESPOSTA:** Acelera busca e ordenação; custa espaço e deixa as escritas mais lentas.


### Cartão 2

**PERGUNTA:** LIKE e índice

**RESPOSTA:** '%silva' (coringa inicial) impede o índice; 'silva%' permite.


### Cartão 3

**PERGUNTA:** EXPLAIN

**RESPOSTA:** Mostra o plano de execução (varredura × índice, junções, custo).


### Cartão 4

**PERGUNTA:** Consulta sargável

**RESPOSTA:** Filtro que permite usar o índice: sem função sobre a coluna, sem coringa inicial.


### Cartão 5

**PERGUNTA:** Otimizador baseado em custo

**RESPOSTA:** Escolhe o plano pelas estatísticas; estatísticas desatualizadas → plano ruim.


### Cartão 6

**PERGUNTA:** Visão materializada na otimização

**RESPOSTA:** Guarda o resultado de consultas pesadas (relatórios); precisa de refresh.


### Cartão 7

**PERGUNTA:** Discursiva de otimização: aspecto b

**RESPOSTA:** Índices, evitar coringa inicial, EXPLAIN, evitar SELECT *, estatísticas, particionamento.


### Cartão 8

**PERGUNTA:** JSON × XML

**RESPOSTA:** JSON: chave-valor, objetos e listas, sem comentários. XML: tags e atributos, mais verboso.


### Cartão 9

**PERGUNTA:** GLPI · Zabbix · DokuWiki

**RESPOSTA:** Central de serviços e ativos · monitoramento · wiki em arquivos de texto.
