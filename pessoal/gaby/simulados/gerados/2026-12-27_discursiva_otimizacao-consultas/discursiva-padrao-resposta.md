# Padrão de resposta + espelho — Discursiva de 27/12/2026 (otimização de consultas, CRP-SP 2025)

> **Só abra depois de entregar o texto.**

## Espelho do conteúdo

| Aspecto | Para pontuar, o texto deve dizer… |
|---|---|
| **a) Importância** | com grande volume de dados, consultas mal formuladas consomem CPU, memória e E/S, causam lentidão, **bloqueios** e até **indisponibilidade**; afetam decisões em tempo real e a satisfação dos usuários (cite um tipo de sistema crítico) |
| **b) Técnicas** (dê **pelo menos três**, nomeadas) | **índices** nas colunas usadas em WHERE, JOIN, ORDER BY e GROUP BY, evitando *full table scan*, com o custo nas escritas; **evitar coringa no início do LIKE** ('%silva' impede o índice; 'silva%' usa); **EXPLAIN / plano de execução** para ver como o otimizador executa e reescrever a consulta; outras aceitas pela literatura: selecionar só as colunas necessárias (evitar SELECT *), filtrar cedo, estatísticas atualizadas, visões materializadas, particionamento, paginação |
| **c) Exemplo prático** | um caso concreto com tabela grande e consulta sem índice (ex.: pedidos dos últimos 3 dias sem índice em data_pedido → varredura total → lentidão para a equipe) **e a solução** (criar o índice) |

**Nota = [(CAC × 7) + (OT × 1,5) + (DLP × 1,5)] ÷ 3.** Mínimo 5,00. Dica: um parágrafo por aspecto; no b), escreva o nome técnico de cada técnica.

## Padrão definitivo de resposta da Quadrix (CRP-SP 2025)

Quanto à importância da otimização de consultas em ambientes de grande volume de dados, é preciso mencionar, pelo menos, o seguinte: a otimização de consultas é fundamental em ambientes com grandes volumes de dados porque influencia diretamente o desempenho dos sistemas e a experiência dos usuários. Consultas mal otimizadas podem consumir muitos recursos do banco de dados, como CPU, memória e I/O, causando lentidão nas respostas, bloqueios, e até mesmo indisponibilidade do sistema. Em aplicações críticas, como sistemas bancários, de e-commerce ou saúde, a demora na execução de uma simples consulta pode comprometer a tomada de decisões em tempo real e a satisfação dos clientes.

Quanto às técnicas ou estratégias para otimizar consultas SQL, espera-se que o candidato mencione: a) Uso de índices: criar índices em colunas frequentemente utilizadas em cláusulas WHERE, JOIN, ORDER BY e GROUP BY acelera a localização dos dados, evitando varreduras completas na tabela (full table scan). No entanto, é importante avaliar o impacto nos comandos de escrita ( INSERT, UPDATE, DELETE), que podem ser afetados negativamente pelo excesso de índices; b) Evitar o uso de coringas no início do LIKE: consultas como WHERE nome LIKE '%silva' impedem o uso de índices e forçam a varredura completa da tabela. Utilizar LIKE 'silva%' permite a utilização de índices com melhor desempenho; e c) Utilização de EXPLAIN (ou EXPLAIN PLAN): comando que permite analisar como o otimizador de consultas do banco planeja executar uma query. A partir dessas informações, o desenvolvedor pode reescrever a consulta, adicionar índices ou criar visões materializadas, conforme o caso.

Com relação ao exemplo prático (real ou hipotético) em que a falta de otimização de consultas resultaria em impacto negativo para uma organização, o texto deve mencionar, pelo menos, que, imagine uma empresa de comércio eletrônico que possui uma tabela de pedidos com milhões de registros. O setor de logística relata lentidão ao consultar pedidos dos últimos três dias para expedição. A consulta utiliza a cláusula WHERE data_pedido >= CURRENT_DATE - 3, mas não há índice na coluna data_pedido. Essa falta de índice faz com que a consulta analise todos os registros da tabela, consumindo tempo e recursos excessivos. A solução seria criar um índice na coluna data_pedido, permitindo que o banco de dados acesse diretamente os registros mais recentes, otimizando a consulta e garantindo respostas rápidas à equipe logística.

Brasília/DF, 3 de novembro de 2025. INSTITUTO QUADRIX
