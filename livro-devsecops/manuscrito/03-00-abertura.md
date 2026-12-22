# MÓDULO 03 – Segurança de Aplicações

### Abertura do módulo

Uma infraestrutura bem configurada limita caminhos e poderes. Ela não decide, sozinha, se um cliente pode consultar o pedido de outro. Essa decisão pertence também à aplicação. Se a regra de negócio estiver ausente, uma requisição perfeitamente válida pela rede poderá produzir um resultado indevido.

Segurança de aplicações, ou AppSec, transforma requisitos de proteção em decisões de arquitetura, implementação, verificação e manutenção. O trabalho envolve identificar riscos, escolher padrões seguros, observar comportamento, interpretar ferramentas e corrigir causas. Não termina quando um relatório deixa de apresentar alertas.

Este módulo retoma a autorização de pedidos introduzida no Módulo 01 e acrescenta uma interface HTTP com armazenamento SQLite. O serviço continua sendo um laboratório, mas agora permite acompanhar a passagem entre identidade, entrada, consulta, resposta e evidência. A infraestrutura do módulo anterior permanece importante: uma aplicação só deve receber os acessos de que precisa e expor os caminhos planejados.

### Visão geral

O percurso começa pelo OWASP Top 10 e avança para codificação segura, análise estática, avaliação dinâmica, composição de software e revisão humana. Essas atividades respondem a perguntas distintas. SAST procura propriedades no código; DAST observa uma aplicação em execução; SCA relaciona componentes a informações de vulnerabilidade e manutenção. Testes de negócio e revisão contextual cobrem decisões que nenhuma dessas ferramentas conhece automaticamente.

O resultado será um conjunto de evidências complementares: testes positivos e negativos, regras SAST com amostras de controle, inventário de dependências, uma auditoria com tratamento de um achado real e uma avaliação HTTP de escopo documentado. Cada resultado será interpretado dentro dos limites do método utilizado.

### Objetivos de aprendizagem

- Explicar as dez categorias do OWASP Top 10:2025 sem tratá-las como catálogo completo de requisitos.

- Implementar autorização por objeto e consultas parametrizadas.

- Diferenciar validação, normalização, codificação de saída e autorização.

- Identificar fontes, operações sensíveis e limites de uma regra SAST.

- Preparar um alvo de DAST com escopo, identidade e critérios de cobertura.

- Interpretar uma vulnerabilidade de dependência e verificar uma atualização.

- Conduzir revisão de código orientada a fronteiras de confiança e abuso.

- Produzir evidências ligadas a versão, configuração e resultado observado.

### Importância no mercado e competências desenvolvidas

Aplicações profissionais recebem entradas de clientes, parceiros, filas, arquivos e serviços internos. Bibliotecas e frameworks mudam ao longo do tempo. Uma revisão precisa compreender tanto a lógica local quanto a confiança atribuída a componentes e integrações.

O profissional de AppSec deve saber reproduzir um cenário, avaliar impacto e colaborar na correção. Isso exige comunicação clara com desenvolvimento e produto. Uma lista de alertas sem prioridade ou caminho de tratamento tende a gerar ruído. Uma conclusão contextualizada permite decidir, corrigir e prevenir recorrência.

### Ambiente, ferramentas e limites

O laboratório usa Bash, Python 3.12, Flask, SQLite e Docker quando necessário à avaliação com ZAP. A instalação da aplicação utiliza um lockfile com versões e hashes dos artefatos selecionados para Linux x86-64 e Python 3.12. Outra plataforma pode exigir uma nova resolução revisada; não remova hashes para forçar uma instalação incompatível.

Os laboratórios foram validados em dezembro de 2026 com Flask 3.1.3, Semgrep 1.190.0, pip-audit 2.10.1 e ZAP 2.17.1. São versões de reprodução, registradas em `requirements-ferramentas.txt` e em `imagem-zap.txt`. Fixar versões não significa que sejam as mais recentes ou adequadas indefinidamente. Revise suporte, dependências e atualizações antes de adotar uma configuração profissional.

A aplicação contém somente dados fictícios. A autenticação didática recebe dois tokens de laboratório por variáveis de ambiente; não implementa um provedor de identidade, expiração, revogação distribuída ou proteção completa contra abuso. Não a publique na internet. O servidor de desenvolvimento do Flask serve ao exercício local e não é a configuração de produção de uma API.

As amostras inseguras de SAST são arquivos para análise estática. Não devem ser importadas, executadas nem incluídas no serviço. As verificações dinâmicas são limitadas ao alvo criado pelo próprio laboratório. Não direcione scanners a serviços de terceiros ou ambientes profissionais sem autorização e escopo apropriados.
