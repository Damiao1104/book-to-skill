# MÓDULO 02 – Segurança de Infraestrutura e Nuvem

### Abertura do módulo

Uma aplicação pode verificar corretamente o proprietário de cada pedido e ainda expor seus dados por um armazenamento público, uma credencial excessiva ou uma cópia de backup desprotegida. O controle de aplicação permanece necessário, mas não controla sozinho a infraestrutura que sustenta o serviço.

No Módulo 01, construímos uma cadeia entre requisito, mudança e verificação. Agora acompanharemos essa cadeia até o ambiente de execução. A infraestrutura passa a ser tratada como parte do produto: tem proprietários, dependências, configurações, identidades, evidências e ciclo de vida. A pergunta deixa de ser apenas se o código faz o que deveria e passa a incluir onde ele executa, com quais poderes e sob quais limites.

Este módulo desenvolve seis temas conectados: responsabilidade compartilhada em nuvem, infraestrutura como código, segurança de contêineres, fundamentos de Kubernetes, redes e gerenciamento de identidades. A ordem é pedagógica; em uma arquitetura real, decisões dessas áreas são tomadas em conjunto.

### Visão geral

Seguiremos um serviço fictício de pedidos. Para observar propriedades da infraestrutura sem introduzir uma aplicação extensa, usaremos um pequeno serviço HTTP que responde apenas a uma verificação de saúde. Ele representa uma sonda da infraestrutura, não a API de negócio nem a autenticação discutida no primeiro módulo. A política de pedidos continua relevante e deverá ser integrada quando a aplicação completa for desenvolvida.

A prática combina três camadas: validação local de parâmetros com Terraform, execução de um contêiner com privilégios reduzidos e especificação de uma implantação Kubernetes. Nuvem pública aparece em exemplos de arquitetura e consultas administrativas de leitura. Nenhum recurso pago precisa ser criado para estudar o módulo.

### Objetivos de aprendizagem

- Distinguir responsabilidades de provedor e cliente em serviços de nuvem.

- Comparar mecanismos de segurança em AWS, Azure e Google Cloud sem tratá-los como equivalentes perfeitos.

- Explicar como estado, plano e revisão influenciam a segurança do Terraform.

- Separar riscos de imagem, build, runtime e host em contêineres.

- Configurar limites básicos de execução e interpretar sua evidência.

- Reconhecer o papel de namespaces, RBAC, ServiceAccounts e políticas de rede no Kubernetes.

- Relacionar segmentação, autenticação, autorização e criptografia.

- Desenhar identidades humanas e de workloads com menor privilégio e revogação.

### Importância no mercado e competências desenvolvidas

Serviços profissionais combinam componentes administrados por equipes e provedores diferentes. Uma configuração incorreta pode multiplicar o alcance de uma identidade comprometida. Uma mudança de infraestrutura sem revisão pode alterar a exposição de dezenas de aplicações. A automação ajuda a controlar escala, mas também propaga erros com velocidade.

Ao terminar o módulo, o leitor deverá conseguir revisar uma arquitetura pequena, formular critérios de configuração, executar verificações locais e explicar o que ainda depende do ambiente de destino. Também deverá identificar custos, efeitos externos e critérios de limpeza antes de criar recursos.

### Premissas dos laboratórios

Os comandos usam Bash em Linux x86-64, Python 3.12 e Docker Engine com daemon acessível. Os laboratórios foram validados em dezembro de 2026 com Terraform 1.17.3, OPA 1.23.3, Kyverno CLI 1.20.0, Checkov 3.4.15, Trivy 0.77.0, cosign 3.1.7 e syft 1.58.0; o cluster local usa kind 0.33 com nó Kubernetes 1.37.0 fixado por digest. São versões de reprodução, não recomendação permanente de produção. Antes de adotar ferramentas ou imagens em uma organização, revise suporte, correções e política de atualização. O Apêndice A mostra como instalar cada ferramenta conferindo o checksum publicado, sem desabilitar TLS.

O Docker precisa ter recursos para executar a imagem Python. O exercício opcional de cluster local acrescenta uma imagem de nó Kubernetes e consome mais memória, disco e tempo. Verifique recursos e autorização do ambiente. Ter o comando Docker instalado não prova acesso ao daemon nem capacidade de executar um cluster aninhado.

Os comandos de criação são limitados ao laboratório local. Os exemplos de cloud são de leitura e exigem conta autorizada, CLI instalada e identidade configurada por um fluxo suportado. Não cole chaves em comandos ou no manuscrito. Credenciais locais e kubeconfigs não devem entrar no repositório dos exercícios.
