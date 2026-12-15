# Padrão de resposta + espelho — Simulado 1 · Discursiva (segurança em nuvem, CRO-SP 2025)

> **Só abra depois de entregar o texto.**

## Espelho do conteúdo

| Aspecto | Para pontuar, o texto deve dizer… | CAC |
|---|---|---|
| **a) Responsabilidade compartilhada** | O provedor responde pela segurança **da** nuvem (infraestrutura física, rede, hipervisor); o cliente, pela segurança **na** nuvem (dados, identidades e acessos, configurações, aplicações). A divisão muda conforme o modelo (IaaS, PaaS, SaaS). | 1,0 |
| **b) Três riscos + mitigação** | **Três** riscos nomeados (ex.: configuração incorreta/exposição de dados; acesso indevido/credenciais comprometidas; perda ou vazamento de dados; APIs inseguras; ameaça interna) e uma prática para **cada um** (revisão de configuração e políticas, menor privilégio e IAM, monitoramento e logs, backup, criptografia). | 1,0 |
| **c) Criptografia e MFA** | Criptografia em **trânsito** e em **repouso** protege a confidencialidade mesmo se o dado for interceptado ou acessado; **MFA** exige mais de um fator e reduz o risco de senha roubada. | 1,0 |

**Nota = [(CAC × 7) + (OT × 1,5) + (DLP × 1,5)] ÷ 3.** Mínimo 5,00.

## Padrão definitivo de resposta da Quadrix (CRO-SP 2025)

A segurança em ambientes de computação em nuvem é um tema crítico, considerando a crescente dependência das organizações dessa tecnologia. Nesse contexto, o modelo de responsabilidade compartilhada é um princípio fundamental. Ele define que tanto provedores quanto clientes possuem responsabilidades distintas e complementares na proteção de dados e serviços. O provedor é responsável pela segurança da nuvem, abrangendo a infraestrutura física, o hipervisor, os serviços de rede e o armazenamento. Já o cliente é responsável pela segurança na nuvem, o que inclui a configuração adequada dos serviços contratados, gestão de identidade e acesso, proteção de dados e políticas internas de segurança. Por exemplo, em serviços do tipo IaaS (Infraestrutura como Serviço), cabe ao cliente configurar o sistema operacional, aplicar patches de segurança e definir políticas de firewall. Já em SaaS (Software como Serviço), o cliente deve gerenciar credenciais de acesso e configurar níveis apropriados de autorização para os usuários.

Entre os riscos mais comuns de segurança em nuvem, destacam-se: a configuração incorreta, o acesso não autorizado e o vazamento de dados sensíveis. Primeiro, configurações inadequadas de buckets de armazenamento ou grupos de segurança frequentemente resultam em vazamentos de dados. Esse risco pode ser mitigado utilizando ferramentas de análise contínua, como scanners de conformidade, e seguindo frameworks de melhores práticas, como o CIS Benchmark. Segundo, o acesso não autorizado é resultante da falta de mecanismos robustos de autenticação. Para mitigar esse problema, recomenda-se a implementação de autenticação multifator (MFA), políticas de senha fortes e o uso de controle de acesso baseado em função (RBAC). Por fim, o vazamento de dados sensíveis, que abrange informações não criptografadas em trânsito ou em repouso, pode ser mitigado com o uso de criptografia ponta a ponta (TLS/SSL) e políticas de prevenção de perda de dados (DLP).

Ainda no contexto da segurança, a criptografia e a autenticação multifator (MFA) desempenham papéis imprescindíveis. A criptografia protege os dados armazenados e transmitidos, garantindo confidencialidade e integridade, mesmo em caso de interceptação. Desse modo, é essencial criptografar informações sensíveis tanto em repouso quanto em trânsito, principalmente em ambientes sujeitos a múltiplos pontos de acesso. Por outro lado, a MFA adiciona uma camada extra de segurança no login, combinando algo que o usuário sabe (senha) e algo que ele possui (token, biometria ou aplicativo de autenticação). Seu uso é indispensável para proteger contas administrativas e painéis de gerenciamento de ambientes baseados em nuvem, prevenindo ataques de credenciais comprometidas.

Em conclusão, a computação em nuvem traz avanços significativos, mas exige atenção rigorosa à segurança. O modelo de responsabilidade compartilhada, combinado com práticas robustas de configuração, autenticação e proteção de dados, fornece uma base sólida para mitigar riscos. Dessa forma, provedores e clientes devem trabalhar em conjunto para assegurar que a nuvem seja, ao mesmo tempo, uma tecnologia poderosa e confiável.
