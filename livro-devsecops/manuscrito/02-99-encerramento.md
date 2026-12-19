## Encerramento do Módulo 02

### Resumo do módulo

A infraestrutura foi tratada como uma extensão da cadeia de confiança. A responsabilidade compartilhada mostrou que abstração não elimina decisões sobre dados e acesso. Terraform tornou a intenção revisável e introduziu estado e plano como ativos sensíveis. Docker permitiu observar restrições de processo. Kubernetes acrescentou autorização da API, admissão e contexto de execução. Redes organizaram caminhos; IAM organizou poder e duração.

O princípio comum é separar declaração, aplicação e evidência. Uma política escrita pode não ser aplicada pelo ambiente. Um controle aplicado pode não cobrir o caminho relevante. Um teste aprovado precisa de escopo, premissas e condição de falha.

### Checklist de aprendizado

- Explico responsabilidades de cliente e provedor para um serviço específico.

- Distingo organização de recursos e fronteira efetiva de segurança.

- Diferencio acesso público, acesso anônimo e autorização privada excessiva.

- Sei por que criptografia não corrige privilégio amplo.

- Trato estado e plano Terraform como informação potencialmente sensível.

- Distingo formatação, validação, planejamento e verificação no destino.

- Comprovo aceitação e rejeição das regras do exercício local.

- Diferencio tag, digest, origem e atualização de imagem.

- Verifico usuário, escrita, capacidades e elevação do processo.

- Reconheço o poder do daemon e do socket Docker.

- Distingo namespace, RBAC, admissão e NetworkPolicy.

- Confirmo o contexto Kubernetes antes de aplicar objetos.

- Sei por que um token de ServiceAccount pode ser desnecessário.

- Explico por que o plugin precisa aplicar a política de rede.

- Uso uma matriz de fluxos com testes de permissão e negação.

- Distingo autenticação, autorização, federação e delegação.

- Planejo limpeza sem remover objetos de outros trabalhos.

### Perguntas de revisão

1. Por que um bucket em serviço gerenciado ainda pode expor dados por erro do cliente?

2. Que diferença existe entre proibir acesso anônimo e restringir a rede pública?

3. O que a configuração `sensitive` do Terraform não garante sobre o estado?

4. Por que um plano de contribuição externa não deve receber credenciais administrativas?

5. O que o recurso `terraform_data` do laboratório realmente altera?

6. Como diferenciar erro e mudança no retorno de `plan -detailed-exitcode`?

7. Por que fixar digest não substitui manutenção de uma imagem?

8. Que propriedades o teste HTTP e o teste de escrita verificam separadamente?

9. Por que uma identidade capaz de criar Pods pode alcançar segredos indiretamente?

10. O que a aceitação de uma NetworkPolicy pela API demonstra?

11. Por que é necessário testar também o cliente autorizado em um exercício de negação?

12. Que fatores tornam uma relação de federação mais restrita?

13. Como uma permissão de alterar o pipeline pode se transformar em acesso a produção?

14. Quais evidências demonstram encerramento do acesso de uma identidade retirada?

15. Na varredura do capítulo 2.2, por que `CKV2_AWS_5` é verdadeiro no arquivo e pode ser falso no projeto?

16. O que a condição sobre `sub` na política de confiança OIDC impede que uma condição com curinga permitiria?

17. Por que, no ensaio de assinatura local, as duas recusas valem mais como evidência do que a aprovação?

18. Que poder o GitOps retira do CI, e que novo alvo de alto valor ele cria?

19. O que `falco -V` aprovado demonstra sobre uma regra, e o que ainda falta para afirmar que ela detecta?

### Exercícios de fixação

### Exercício 1 — Responsabilidade por serviço

Escolha banco gerenciado, armazenamento de objetos e uma máquina virtual. Para cada um, distribua atualização, configuração, identidade, auditoria e recuperação entre provedor e cliente. Critério de correção: a resposta deve ser por atividade e produto, não uma divisão genérica de toda a segurança.

### Exercício 2 — Plano que precisa de contexto

Considere uma alteração que amplia origem de rede, muda retenção e troca a identidade de uma aplicação. Escreva perguntas de revisão e evidências posteriores. Critério de correção: não aceite apenas o resultado de `validate`; examine dados, exposição, recuperação e poder da identidade.

### Exercício 3 — Contêiner com teste negativo

Execute a sonda e verifique UID, capacidades e recusa de escrita. Em uma segunda execução temporária, remova apenas `--read-only` e observe como muda o teste em um caminho gravável pelo usuário. Critério de correção: diferencie falha por permissão de arquivo e falha por montagem somente leitura; não use usuário root para tornar o teste conveniente.

### Exercício 4 — Revisão de manifesto

Explique cada controle do Deployment e proponha um objeto que a admissão deve recusar. Critério de correção: inclua contexto, padrão aplicado, resultado esperado e ausência de persistência do objeto de teste. Se não houver cluster compatível, classifique o exercício como não executado, sem simular uma aprovação.

### Exercício 5 — Rede e identidade

Produza uma matriz com três conexões permitidas e três proibidas. Acrescente, para cada conexão permitida, a autorização da aplicação ou da identidade que continua necessária. Critério de correção: não atribua a NetworkPolicy a decisão sobre o proprietário de um pedido.

### Mini projeto prático — Infraestrutura verificável para a sonda de pedidos

### Objetivo e escopo

O mini projeto reúne os arquivos dos capítulos, que estão prontos na pasta `modulo-02/` do repositório do livro. Sua finalidade é demonstrar configuração revisável e evidência de execução. Ele não cria uma landing zone, não implanta uma API de produção e não certifica segurança de um provedor.

Há uma trilha principal, executável com Terraform e Docker, e uma extensão Kubernetes que exige cluster compatível. A verificação de NetworkPolicy exige também um plugin que aplique essas políticas. Esses níveis devem permanecer separados no relatório do leitor.

### Estrutura dos materiais

```
modulo-02/
  README.md
  .dockerignore
  Dockerfile
  app.py
  verificar-conteiner.sh
  verificar-rede.sh
  assinar-local.sh
  kind-config.yaml
  controles.py
  tests/test_controles.py
  terraform/main.tf
  terraform-varredura/armazenamento.tf
  k8s/namespace.yaml
  k8s/base.yaml
  k8s/pod-invalido.yaml
  k8s/rede.yaml
  k8s/clientes.yaml
  k8s/rbac.yaml
  politicas/admissao.rego
  politicas/admissao_test.rego
  modelos/deployment.json
  kyverno/exigir-digest-e-nao-root.yaml
  kyverno/kyverno-test.yaml
  kyverno/recursos/deployments.yaml
  workflows/publicar-imagem.yml
  workflows/oidc-aws.yml
  workflows/confianca-papel-aws.json
  gitops/projeto.yaml
  gitops/aplicacao.yaml
  runtime/regras-falco.yaml
```

`namespace.yaml` separa a criação do namespace para permitir validação server-side dos objetos posteriores. `base.yaml` preserva também essa declaração para leitura integral do capítulo. O arquivo inválido é material exclusivo de dry-run; não deve ser adicionado a uma rotina genérica de aplicação de toda a pasta.

### Roteiro principal

Primeiro leia o README da pasta e confira as ferramentas. O Apêndice A mostra a instalação de cada uma com checksum conferido:

```
terraform version
docker version
kind version
kubectl version --client
```

Nenhum roteiro instala Docker nem configura o daemon. Um ambiente sem acesso ao daemon precisa ser preparado por um procedimento autorizado; não se resolve isso desabilitando controles do host.

Na pasta `terraform`, execute o fluxo do capítulo 2.2. Registre o plano aceito, as duas entradas rejeitadas e a ausência de mudanças depois da aplicação. Não interprete essas evidências como criação de proteção de cloud.

Retorne à raiz, resolva a base e construa a imagem conforme o capítulo 2.3. Depois execute `bash verificar-conteiner.sh`: ele sobe a sonda com os limites apresentados e compara resposta de saúde, 404, UID, capacidades efetivas, `NoNewPrivs`, limites configurados, publicação em loopback e recusa de escrita. Ele termina com código 1 se uma expectativa não for satisfeita. Em seguida, rode a varredura de IaC do capítulo 2.2, os testes de política do capítulo 2.9 e, se tiver cosign e syft, `bash assinar-local.sh`.

### Extensão Kubernetes

Crie o cluster dedicado com `kind create cluster --config kind-config.yaml`, como no capítulo 2.4. Carregue a imagem, confirme contexto e crie o namespace antes da validação dos demais objetos:

```
kubectl apply -f k8s/namespace.yaml
kubectl apply --dry-run=server -f k8s/base.yaml
kubectl apply -f k8s/base.yaml
kubectl -n livro-m2 rollout status deployment/saude --timeout=120s
kubectl apply -f k8s/rbac.yaml
kubectl apply --dry-run=server -f k8s/pod-invalido.yaml
```

O último comando deve falhar por política de admissão. Registre o resultado e não o execute como criação real. Repita os testes de autorização do capítulo 2.6 e a observação do token montado. Use o port-forward para a sonda funcional, com seu limite de evidência descrito.

Em um cluster dedicado com enforcement de NetworkPolicy, obtenha uma referência imutável da imagem disponível no nó ou use a imagem local já carregada, como no exercício. Aplique os clientes e espere os Pods estarem prontos. Compare conectividade antes e depois da política:

```
kubectl apply -f k8s/clientes.yaml
kubectl -n livro-m2 wait --for=condition=Ready \
  pod/cliente-autorizado pod/cliente-nao-autorizado --timeout=120s
bash verificar-rede.sh      # antes da política: os dois devem responder 200
kubectl apply -f k8s/rede.yaml
bash verificar-rede.sh      # depois: autorizado 200, não autorizado falha
```

Os dois clientes devem alcançar a sonda antes da política, no ambiente isolado proposto. Depois de aplicar `rede.yaml`, apenas `cliente-autorizado` deve continuar alcançando a sonda. Confirme primeiro que não há outras políticas ou falhas interferindo. A falha do cliente negado é esperada e deve ser registrada como tal. Não transforme falha de imagem, erro de resolução ou indisponibilidade da aplicação em prova de bloqueio.

### Evidências e critérios de aceitação

| Etapa | Critério | Resultado que não é suficiente |
|---|---|---|
| Terraform | Aceita valores previstos, rejeita dois casos e não apresenta drift local após aplicar | Apenas formatação aprovada |
| Imagem | Base efetiva registrada e build concluído | Apenas Dockerfile existente |
| Sonda | Resposta esperada e 404 fora do caminho | Apenas contêiner ativo |
| Processo | Não root, capacidades efetivas reduzidas e sem elevação adicional | Apenas comentário no manifesto |
| Escrita | Recusa observada em raiz de imagem somente leitura | Apenas ausência de um arquivo |
| Kubernetes | Workload pronto, sonda funcional e admissão recusando objeto inválido | Apenas YAML carregado localmente |
| RBAC | Leitura de Pods no escopo e negações fora dele | Apenas existência de Role |
| Rede | Cliente autorizado passa e não autorizado falha pelo caminho relevante | Apenas NetworkPolicy listada |
| Limpeza | Objetos do exercício removidos e inventário revisado | Comando genérico de prune |

: Tabela 1

### Modelo de registro

Para cada verificação, anote data, ferramenta, versão, alvo, premissa, comando, resultado esperado, resultado observado e limitação. Classifique os resultados como aprovado, falha esperada, falha inesperada, não executado ou não aplicável. Essa classificação evita que um documento pareça completo porque todas as células receberam a palavra seguro.

Não coloque credenciais, kubeconfig, estados reais ou identificadores sensíveis em um relatório público. Reduza saídas ao necessário e guarde evidências completas apenas no destino apropriado.

### Registro de validação

Os laboratórios deste módulo foram executados em 19 de dezembro de 2026, em Linux x86-64 com Docker Engine 29.9.3. O registro completo, com todos os módulos, está em `REGISTRO-DE-VALIDACAO.md` no repositório do livro.

Com Terraform 1.17.3, o fluxo local aceitou a configuração prevista, rejeitou os dois parâmetros incompatíveis (CIDR `0.0.0.0/0` e criptografia desligada) e retornou `-detailed-exitcode` 0 depois da aplicação. O registro local foi removido por um plano de destruição específico do exercício. A varredura de IaC produziu os resultados do capítulo 2.2: Checkov 3.4.15 com 11 aprovações e 3 falhas, Trivy 0.77.0 com 1 achado HIGH.

A imagem Python foi construída sobre `python:3.12-slim-bookworm` fixada por digest e a sonda respondeu corretamente. `verificar-conteiner.sh` concluiu 14 verificações, incluindo resposta HTTP, 404, UID observado, ausência de capacidades efetivas, `NoNewPrivs`, limites configurados, publicação em loopback e falha de escrita por sistema de arquivos somente leitura. Esses resultados não comprovam TLS, autenticação ou segurança de uma aplicação de pedidos.

A política Rego passou nos 8 testes com OPA 1.23.3, e `opa eval` aprovou o Deployment de exemplo com código 0. A política Kyverno passou nos 4 testes da CLI 1.20.0 e recusou os 3 Deployments inválidos. O ensaio de assinatura local, com cosign 3.1.7, produziu os códigos da Tabela 2.7.2. O simulador de rotação de `controles.py` passou nos 6 testes. Os workflows de `workflows/` foram verificados com actionlint 1.7.12, sem erros. Os manifestos do Argo CD passaram na validação de schema das definições de recurso, e a regra Falco foi aceita pelo `falco -V` da versão 0.42.1, como descreve o capítulo 2.10.

O que **não** foi executado, e por quê: o ambiente de validação é um contêiner sem suporte a contêineres aninhados, e o kind não sobe nele. Rollout, admissão server-side, RBAC em execução e efeito de NetworkPolicy ficam, portanto, como verificação sua, com os critérios da tabela acima; os 18 objetos dos manifestos dos Módulos 2 e 7 foram conferidos com kubeconform 0.7.0 contra o schema do Kubernetes 1.37.0, em modo estrito, todos válidos. Validade de schema não é admissão: o `pod-invalido.yaml` também passa nessa etapa, e só o servidor deve recusá-lo. As consultas AWS, Azure e Google Cloud, o workflow keyless e a federação OIDC exigem contas e repositórios seus e também não foram executados. Não foram alteradas proteções do host para contornar nenhum desses limites.

### Limpeza do projeto

Interrompa o port-forward e remova o contêiner `livro-m2-http`. Se criou o cluster dedicado, exclua somente `livro-m2`. No Terraform local, aplique o plano de remoção revisado. Depois, decida se manterá a imagem de laboratório e a base para estudo ou se as removerá individualmente. Nenhum comando desta trilha cria recurso pago de cloud; se você estendeu o exercício, seu inventário de custos e remoção deve incluir essa extensão.

### Respostas orientadoras

Nas perguntas 1 e 2, espere a separação entre capacidade do serviço e configuração do cliente. Em 3 e 4, destaque persistência sensível e execução de uma cadeia de código com credenciais. Em 5 e 6, restrinja a conclusão ao estado local e interprete os códigos zero, um e dois corretamente.

Para 7 e 8, diferencie rastreabilidade de manutenção e teste funcional de contenção. Nas perguntas 9 a 11, acompanhe poderes indiretos, enforcement e controle positivo da conectividade. Nas perguntas 12 a 14, exija condições de confiança, revisão da cadeia CI/cloud e revogação verificável. Em 15, diferencie achado do arquivo e contexto do projeto. Em 16, espere a restrição a repositório e ambiente, e o risco de forks e repositórios esquecidos. Em 17, destaque que só a recusa prova que a verificação distingue identidade e conteúdo. Em 18 e 19, espere a credencial do cluster saindo do CI, a branch observada como alvo, e a diferença entre aceitação pelo motor e alerta provocado e recebido. Variações de desenho são aceitáveis quando sustentadas por cenário e evidência.

### Glossário do Módulo 02

| Termo | Definição |
|---|---|
| ABAC | Controle de acesso baseado em atributos e políticas |
| Backend | Mecanismo de armazenamento e operação do estado Terraform |
| Capacidade Linux | Unidade de privilégio do kernel atribuível a processos |
| CIDR | Notação de prefixos para conjuntos de endereços IP |
| CNI | Interface e ecossistema de plugins de rede usados por runtimes de contêineres |
| Contêiner | Processo isolado por mecanismos do sistema operacional e runtime |
| Deployment | Controlador Kubernetes para gerenciar réplicas e atualizações |
| Digest | Identificador criptográfico de um conteúdo |
| Drift | Divergência entre estado observado e intenção gerenciada |
| Egress | Tráfego de saída de um escopo |
| Enforcement | Aplicação efetiva de uma regra pelo mecanismo responsável |
| Estado Terraform | Dados que relacionam configuração e objetos gerenciados |
| Federação | Relação de confiança entre sistemas de identidade |
| Hardening | Redução de superfície e privilégios desnecessários |
| IaaS | Infraestrutura como serviço |
| IaC | Infraestrutura descrita e operada por código |
| Ingress | Tráfego de entrada; também nome de um recurso específico Kubernetes |
| Landing zone | Fundação governada para organizar o uso da nuvem |
| Namespace | Escopo de organização e delegação de objetos Kubernetes |

: Tabela 2

| Termo | Definição |
|---|---|
| NetworkPolicy | Regras de conectividade de Pods aplicadas por implementação compatível |
| PaaS | Plataforma como serviço |
| Pod | Unidade Kubernetes que reúne contêineres e recursos compartilhados |
| Provider | Componente Terraform que implementa operações de um domínio |
| RBAC | Controle de acesso por papéis e vínculos |
| Rootless | Execução de runtime ou daemon sem root no host, conforme implementação |
| SaaS | Software como serviço |
| Seccomp | Mecanismo Linux para restringir chamadas de sistema |
| ServiceAccount | Identidade de workload no contexto da API Kubernetes |
| Stateful | Controle que considera estado de conexões |
| Stateless | Controle que avalia tráfego sem o mesmo acompanhamento de estado |
| TLS | Protocolo de proteção de trânsito e autenticação conforme configuração |
| Tmpfs | Sistema de arquivos temporário, sujeito a recursos e limites do ambiente |
| VPC/VNet | Rede virtual em um provedor de nuvem |

### Referências técnicas e manutenção

As referências são fontes para aprofundamento e atualização. O laboratório fixa versões para reprodução e não afirma que elas permaneçam adequadas para produção. Ao usar uma recomendação em um projeto, registre a edição e confirme suporte e comportamento na documentação correspondente.

- AWS, modelo de responsabilidade compartilhada: https://aws.amazon.com/compliance/shared-responsibility-model/

- Microsoft, responsabilidade compartilhada na nuvem: https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility

- Google Cloud, responsabilidade compartilhada: https://cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate

- Terraform, documentação: https://developer.hashicorp.com/terraform/docs

- Terraform, terraform_data: https://developer.hashicorp.com/terraform/language/resources/terraform-data

- Terraform, estado e dados sensíveis: https://developer.hashicorp.com/terraform/language/state/sensitive-data

- Docker, segurança: https://docs.docker.com/engine/security/

- Docker, boas práticas de build: https://docs.docker.com/build/building/best-practices/

- Kubernetes, checklist de segurança: https://kubernetes.io/docs/concepts/security/security-checklist/

- Kubernetes, Pod Security Standards: https://kubernetes.io/docs/concepts/security/pod-security-standards/

- Kubernetes, NetworkPolicy: https://kubernetes.io/docs/concepts/services-networking/network-policies/

- Kubernetes, boas práticas RBAC: https://kubernetes.io/docs/concepts/security/rbac-good-practices/

- kind, guia de uso: https://kind.sigs.k8s.io/docs/user/quick-start/

### Ponte para o Módulo 03

A infraestrutura fornece caminhos, limites e identidades para o software. O próximo módulo examinará o comportamento da aplicação: entradas, autorização, dependências e fluxos que podem ser abusados mesmo quando a plataforma está bem configurada.

O raciocínio construído até aqui permanece válido. Um achado precisa de contexto, um controle precisa de responsável e uma conclusão precisa de evidência. O Módulo 03, a seguir, desenvolve essas verificações de segurança de aplicações.
