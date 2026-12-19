PH = "(sincronizado com o repositório)\n"
E = [
# ---------- 02-00
("02-00-abertura.md", "Terraform 1.9.8, kubectl 1.31.4 e kind 0.26.0 são versões de reprodução do exercício, não indicação de versões atuais ou recomendação permanente de produção. Antes de adotar ferramentas ou imagens em uma organização, revise suporte, correções e política de atualização. O instalador complementar confere os checksums dos artefatos oficiais; não desabilita TLS.",
 "Os laboratórios foram validados em dezembro de 2026 com Terraform 1.17.3, OPA 1.23.3, Kyverno CLI 1.20.0, Checkov 3.4.15, Trivy 0.77.0, cosign 3.1.7 e syft 1.58.0; o cluster local usa kind 0.33 com nó Kubernetes 1.37.0 fixado por digest. São versões de reprodução, não recomendação permanente de produção. Antes de adotar ferramentas ou imagens em uma organização, revise suporte, correções e política de atualização. O Apêndice A mostra como instalar cada ferramenta conferindo o checksum publicado, sem desabilitar TLS."),
("02-00-abertura.md", "Credenciais locais e kubeconfigs não devem entrar no pacote versionado de exercícios.",
 "Credenciais locais e kubeconfigs não devem entrar no repositório dos exercícios."),
# ---------- 02-02
("02-02.md", "Terraform, scanners de IaC como Checkov e Trivy, Open Policy Agent e mecanismos de revisão de planos podem compor o fluxo. Uma regra que proíbe exposição ampla deve ser testada com exemplos aceitos e rejeitados. Mudanças de provider e de política podem alterar resultados e exigem revisão.",
 """Terraform, scanners de IaC como Checkov e Trivy, Open Policy Agent e mecanismos de revisão de planos podem compor o fluxo. Uma regra que proíbe exposição ampla deve ser testada com exemplos aceitos e rejeitados. Mudanças de provider e de política podem alterar resultados e exigem revisão.

### Varredura estática de IaC: o que os scanners encontram

Validação de variáveis, como a do laboratório, só recusa o que o autor previu. Scanners de IaC trazem centenas de regras prontas sobre recursos reais de nuvem. Para vê-los trabalhar sem criar nada, o repositório do livro traz `modulo-02/terraform-varredura/armazenamento.tf`, com dois grupos de segurança AWS: um aceita SSH de `0.0.0.0/0`, o outro só da faixa de documentação `192.0.2.0/24`. **Não execute `apply` nesse arquivo**; ele existe apenas para ser lido pelos scanners.

```
checkov -d terraform-varredura --compact --quiet
trivy config --severity HIGH,CRITICAL terraform-varredura
```

Na validação deste laboratório, em dezembro de 2026, o Checkov 3.4.15 aprovou 11 verificações e reprovou 3: `CKV_AWS_24` (SSH aberto para a internet) no grupo inseguro e `CKV2_AWS_5` nos dois grupos, porque nenhum deles está anexado a um recurso. O Trivy 0.77.0 apontou 1 achado HIGH, `AWS-0107`, a entrada irrestrita. O grupo restrito não recebeu o achado de SSH aberto.

Os resultados ilustram três pontos. Primeiro, os dois scanners concordam no problema grave e divergem no restante: cobertura depende do catálogo de regras de cada ferramenta e da versão. Segundo, `CKV2_AWS_5` é verdadeiro no arquivo e falso no contexto: num projeto real o grupo seria anexado em outro módulo, e a regra passaria. Achado de scanner é hipótese a confirmar, não veredito. Terceiro, nenhum dos dois sabe se `192.0.2.0/24` é a rede certa para a sua organização; essa pergunta continua sendo de revisão.

No pipeline, rode o scanner sobre o código e, quando possível, sobre o plano em JSON (`terraform show -json`), que já resolve variáveis e módulos. Registre exceções com motivo e validade, na própria linha do recurso (`#checkov:skip=CKV2_AWS_5: anexado no módulo de rede`), em vez de desligar a regra para o repositório inteiro."""),
# ---------- 02-03
("02-03.md", "O valor padrão do Dockerfile registra o digest observado na preparação desta edição. O argumento permite uma atualização deliberada; registre a referência efetiva a cada reconstrução. Fixar uma base não dispensa revisar sua idade e suas correções.",
 "O Dockerfile não define valor padrão para `BASE_IMAGE`: sem o argumento, o build falha. A escolha é proposital. Cada construção precisa informar e registrar a referência por digest que usou, em vez de herdar um valor esquecido no arquivo. Fixar uma base não dispensa revisar sua idade e suas correções."),
("02-03.md", "O pacote complementar reúne essas verificações em um roteiro que trata a falha esperada de forma explícita.",
 "O roteiro `modulo-02/verificar-conteiner.sh`, no repositório do livro, sobe o contêiner com essas restrições e faz 14 verificações, inclusive as falhas esperadas, imprimindo `OK` ou `FALHA` em cada linha. Ele termina com código 1 se alguma expectativa não for satisfeita."),
# ---------- 02-04
("02-04.md", "Os comandos fixados abaixo preservam a preparação histórica com kind 0.26.0 e Kubernetes 1.31.4. A série 1.31 está fora de suporte. Para uma instalação nova, consulte a base mantida e os critérios do capítulo 2.9. Não altere proteções do host para contornar falhas do exercício.",
 "O cluster do laboratório usa kind 0.33 ou superior e um nó Kubernetes 1.37.0, série mantida em dezembro de 2026. A imagem do nó fica fixada por digest no arquivo `kind-config.yaml`, para que todos os leitores criem o mesmo cluster. Não altere proteções do host para contornar falhas do exercício."),
("02-04.md", """mkdir -p "$HOME/.kube"
kind create cluster --name livro-m2 \\
  --image kindest/node:v1.31.4 \\
  --kubeconfig "$HOME/.kube/livro-m2\"""",
 """mkdir -p "$HOME/.kube"
kind create cluster --config kind-config.yaml \\
  --kubeconfig "$HOME/.kube/livro-m2\""""),
("02-04.md", "O comando de criação usa uma tag de imagem do nó para simplificar o exercício. Em um laboratório rigidamente reprodutível, registre e revise também o digest do nó. Uma imagem de nó fixada e antiga não deve ser confundida com uma versão recomendada para produção.",
 """O arquivo de configuração tem este conteúdo:

<!-- lab: modulo-02/kind-config.yaml -->
```
""" + PH + """```

Se o host ainda usa cgroup v1, o kubelet 1.35 ou superior recusa iniciar; descomente o trecho indicado no arquivo. Uma imagem de nó fixada não deve ser confundida com uma versão recomendada para produção: quando a série 1.37 sair de suporte, troque o digest de forma deliberada, como discute o capítulo 2.9."""),
("02-04.md", "O pacote inclui `k8s/pod-invalido.yaml`, com `privileged: true` e sem controles exigidos.",
 "O repositório do livro inclui `modulo-02/k8s/pod-invalido.yaml`, com `privileged: true` e sem controles exigidos."),
("02-04.md", "O cluster precisa de uma implementação de rede que aplique NetworkPolicy. O networking padrão de kind não deve ser tomado como evidência dessa aplicação. Aceitar e listar um objeto NetworkPolicy prova persistência na API, não bloqueio de tráfego.",
 "O cluster precisa de uma implementação de rede que aplique NetworkPolicy. Desde a versão 0.24, o kind usa o kindnetd com suporte a NetworkPolicy; em outras distribuições, confira o plugin de rede instalado. Mesmo com suporte declarado, aceitar e listar um objeto NetworkPolicy prova apenas persistência na API, não bloqueio de tráfego: o efeito precisa ser testado."),
# ---------- 02-05
("02-05.md", "O pacote inclui um manifesto de dois clientes não privilegiados e comandos de verificação.",
 "O repositório do livro inclui `modulo-02/k8s/clientes.yaml`, com dois clientes não privilegiados, `cliente-autorizado` e `cliente-nao-autorizado`, e o roteiro `verificar-rede.sh`, que tenta alcançar a sonda a partir de cada um com timeout de três segundos."),
# ---------- 02-06
("02-06.md", "### Revisão, acesso temporário e segregação",
 """### Federação OIDC entre CI e nuvem, na prática

O caso mais comum de federação em DevSecOps é o pipeline que implanta em nuvem. O modelo antigo guarda uma chave de acesso de longa duração nos segredos do repositório; qualquer workflow que a leia, inclusive um alterado por pull request malicioso, passa a ter o poder dela até alguém revogá-la. Com OIDC, o GitHub Actions emite para cada execução um token assinado que descreve repositório, branch, ambiente e evento. A nuvem troca esse token por uma sessão temporária, desde que as condições da política de confiança sejam satisfeitas.

O repositório do livro traz o par de arquivos em `modulo-02/workflows/`. Primeiro, a política de confiança do papel na AWS:

<!-- lab: modulo-02/workflows/confianca-papel-aws.json -->
```
""" + PH + """```

A condição sobre `sub` é o controle. `repo:SEU-USUARIO/SEU-REPO:environment:producao` só é satisfeita por jobs daquele repositório que usam o ambiente `producao`, que por sua vez pode exigir aprovação. Uma condição com curinga, como `repo:SEU-USUARIO/*`, entregaria o papel a qualquer repositório da conta, inclusive a um fork esquecido. A condição sobre `aud` impede que um token emitido para outro destino seja reaproveitado.

Depois, o workflow que pede a credencial:

<!-- lab: modulo-02/workflows/oidc-aws.yml -->
```
""" + PH + """```

`id-token: write` aparece só no job que precisa dele, e a action está fixada por SHA. O nome de sessão com `github.run_id` permite ligar, no CloudTrail, cada chamada à execução que a fez. Azure e Google Cloud oferecem o mesmo mecanismo, com nomes diferentes: credencial federada no Entra ID e Workload Identity Federation.

Os dois arquivos foram verificados com actionlint e revisados contra a documentação dos provedores, mas não executados contra uma conta real neste livro: isso exige uma conta de nuvem e um repositório que são seus. Ao executar, teste também a negação: dispare o workflow a partir de outra branch ou sem o ambiente e confirme que `AssumeRoleWithWebIdentity` é recusado.

### Revisão, acesso temporário e segregação"""),
# ---------- 02-07
("02-07.md", "Esta revisão usa a versão 1.2, com trilhas de build e de código-fonte.",
 "Este livro usa a versão 1.2, com trilhas de build e de código-fonte."),
("02-07.md", "### Verificação na admissão do Kubernetes",
 """### Ensaio local: assinar, verificar e ver a recusa

O fluxo acima pode ser exercitado sem conta em nenhum serviço, trocando a identidade OIDC por um par de chaves local e o registro público por um registro local. O roteiro `modulo-02/assinar-local.sh`, no repositório do livro, publica a imagem do capítulo 2.3 em um `registry:3` ligado apenas a `127.0.0.1`, gera a SBOM com syft, assina, anexa a SBOM como atestação e então tenta verificar quatro situações. Na validação de dezembro de 2026, com cosign 3.1.7 e syft 1.58.0, os códigos de saída foram:

| Verificação | Código | Leitura |
|---|---|---|
| Assinatura com a chave correta | 0 | conteúdo e chave correspondem |
| Atestação SBOM (CycloneDX) | 0 | a SBOM está vinculada ao mesmo digest |
| Mesma imagem, outra chave pública | 1 | a assinatura não é dessa identidade |
| Imagem alterada (outro digest) | 10 | não há assinatura para esse conteúdo |

: Tabela 2.7.2

Os dois casos de recusa são os que interessam: provam que a verificação distingue identidade e conteúdo. No cosign 3, desligar o log de transparência exige `--use-signing-config=false` junto de `--tlog-upload=false`, e a verificação precisa de `--insecure-ignore-tlog=true`. Essas opções existem para laboratório; em produção, elas removeriam justamente a garantia de que a assinatura foi registrada publicamente.

### Quando a cadeia falhou de verdade

Quatro incidentes ajudam a ligar cada controle do capítulo a um ataque real.

**SolarWinds (2020).** Os atacantes alteraram o processo de build do Orion, e não o código-fonte revisado. A atualização maliciosa saiu assinada pela própria empresa e foi distribuída a milhares de clientes. A assinatura era válida e o conteúdo era hostil: é o caso que motivou a trilha de build do SLSA, com construtor isolado e proveniência gerada pela plataforma, não pelo script do projeto.

**xz utils (2024).** Um mantenedor que ganhou confiança ao longo de anos inseriu uma porta dos fundos (CVE-2024-3094) que ia nos tarballs de release, mas não no repositório Git, e que mirava o `sshd` de distribuições que ligam a liblzma a ele. Foi descoberta por acaso, por um engenheiro que investigava uma lentidão no SSH. A lição atinge a trilha de código-fonte: o artefato publicado precisa corresponder a uma origem revisada, e a diferença entre tarball e repositório é um sinal a verificar.

**tj-actions/changed-files (2025).** Em março de 2025, as tags de uma action usada por dezenas de milhares de repositórios foram reapontadas para um commit malicioso que imprimia os segredos do CI no log (CVE-2025-30066). Quem referenciava a action por tag executou o código novo sem nenhuma mudança no próprio repositório. Quem a fixava por SHA completo, como no capítulo 1.5, não foi afetado por aquele reapontamento.

**Shai-Hulud (2025).** Em setembro de 2025, um worm se espalhou pelo npm: cada pacote comprometido roubava tokens da máquina de quem o instalava e os usava para publicar versões maliciosas de outros pacotes daquela pessoa. Centenas de pacotes foram afetados, e uma segunda onda veio em novembro. Os controles relevantes são tokens de publicação de curta duração ou publicação confiável via OIDC, autenticação forte para publicar, lockfile com hashes e atraso deliberado na adoção de versões recém-publicadas.

Nenhum dos quatro casos seria resolvido por uma ferramenta isolada. Em todos, a pergunta decisiva foi a deste capítulo: quem pode ter produzido este conteúdo, e como sei que ele é o que foi revisado?

### Verificação na admissão do Kubernetes"""),
("02-07.md", "A referência desta revisão é SLSA 1.2.", "A referência deste livro é SLSA 1.2."),
("02-07.md", "O teste com chave e registro locais, documentado no capítulo 6.9, não demonstra a integração com OIDC, Fulcio ou log de transparência. A revisão acrescenta um roteiro para executá-la em repositório de teste autorizado, sem declarar que essa execução ocorreu. O ambiente desta revisão não possui uma identidade de build do autor nem credenciais de um registro de destino.",
 "O ensaio local deste capítulo não demonstra a integração com OIDC, Fulcio ou log de transparência. Para isso, o repositório do livro traz `modulo-02/workflows/publicar-imagem.yml`, que constrói, publica, assina sem chave e verifica exigindo a identidade do próprio workflow. Ele foi verificado com actionlint, mas precisa ser executado em um repositório seu: a identidade de build é, por definição, a do repositório que roda o workflow."),
("02-07.md", "Limite desta extensão: roteiro keyless e aplicação na admissão não executados nesta revisão. Os testes locais de Rego do capítulo 2.9 não conferem assinaturas nem atribuem nível SLSA.",
 "Limite do que foi executado: o ensaio com chave local foi executado e registrado; o fluxo keyless e a verificação na admissão do cluster ficam como roteiro para o seu repositório. As políticas do capítulo 2.9 não conferem assinaturas nem atribuem nível SLSA."),
# ---------- 02-08
("02-08.md", "Esse ensaio de integração não foi executado nesta revisão.",
 "Neste livro, o ensaio foi executado apenas com o simulador de `controles.py` (seis testes aprovados); com um gerenciador real ele fica como exercício, porque depende do produto adotado."),
# ---------- 02-09
("02-09.md", "O pacote contém `admissao.rego` e `admissao_test.rego`, em sintaxe Rego v1.",
 "A pasta `modulo-02/politicas/` do repositório do livro contém `admissao.rego` e `admissao_test.rego`, em sintaxe Rego v1."),
("02-09.md", """opa test laboratorios/admissao.rego \\
  laboratorios/admissao_test.rego -v
opa eval --fail --format raw \\
  --data laboratorios/admissao.rego \\""",
 """opa test politicas/ -v
opa eval --fail --format raw \\
  --data politicas/admissao.rego \\"""),
("02-09.md", "Os oito testes foram executados nesta revisão com OPA 1.22.0 em Linux amd64. O binário veio do release oficial e seu SHA-256 foi comparado ao arquivo de checksum daquele release.",
 "Os oito testes passaram com OPA 1.23.3 em Linux x86-64, em dezembro de 2026. O binário veio do release oficial e seu SHA-256 foi comparado ao arquivo de checksum daquele release."),
("02-09.md", "A execução local não instala um controlador de admissão. Gatekeeper, Kyverno e outros mecanismos têm contratos e formatos próprios. Uma integração precisa adaptar a entrada, testar a mesma população de objetos e conferir o comportamento no servidor, inclusive quando o componente de política fica indisponível. Aprovar um teste Rego não comprova aplicação de política em um cluster.",
 """A execução local não instala um controlador de admissão. Gatekeeper, Kyverno e outros mecanismos têm contratos e formatos próprios. Uma integração precisa adaptar a entrada, testar a mesma população de objetos e conferir o comportamento no servidor, inclusive quando o componente de política fica indisponível. Aprovar um teste Rego não comprova aplicação de política em um cluster.

### O mesmo contrato no Kyverno

O Kyverno é o controlador de política mais adotado escrito especificamente para Kubernetes. A partir da versão 1.20, ele não executa mais o tipo legado `ClusterPolicy`; políticas de validação usam `ValidatingPolicy`, com expressões CEL, a mesma linguagem da admissão nativa do Kubernetes. Descobri isso ao validar este laboratório: a política escrita no formato antigo foi recusada pela CLI 1.20.0. A versão abaixo está em `modulo-02/kyverno/`:

<!-- lab: modulo-02/kyverno/exigir-digest-e-nao-root.yaml -->
```
""" + PH + """```

A CLI do Kyverno testa a política sem cluster, contra a mesma população de exemplos:

```
kyverno test kyverno/
kyverno apply kyverno/exigir-digest-e-nao-root.yaml \\
  --resource kyverno/recursos/deployments.yaml
```

Na validação, os quatro casos de `kyverno-test.yaml` passaram, e `apply` aprovou um Deployment e recusou três: um com tag mutável, um com token montado e um executando como root. A comparação com o Rego é instrutiva. As duas políticas expressam quase o mesmo contrato; a do Kyverno roda diretamente no servidor de API como controlador, enquanto a do OPA precisa do Gatekeeper ou de outro adaptador. A escolha costuma depender de quem vai manter as regras e de onde mais elas serão usadas: Rego serve também para Terraform e APIs; CEL é nativo do Kubernetes."""),
("02-09.md", "### Atualizar o ambiente sem reescrever a história", "### Manter o cluster de laboratório em uma versão suportada"),
("02-09.md", "O capítulo 2.4 e seu registro inicial usam kind 0.26.0 e Kubernetes 1.31.4. Eles permanecem identificados como preparação histórica. A série 1.31 está fora de suporte e não deve orientar uma instalação nova. As execuções posteriores com k3s 1.36.4, descritas no capítulo 6.9 e no Módulo 07, também preservam sua data e ambiente.",
 "O Kubernetes mantém três séries menores ao mesmo tempo, e cada uma recebe correções por cerca de catorze meses. Um laboratório que fixa versões fica correto no dia da publicação e envelhece a partir dali. Por isso o capítulo 2.4 concentra a escolha da versão em um único arquivo, `kind-config.yaml`."),
("02-09.md", "Na consulta de 30 de outubro de 2026, as séries mantidas pelo Kubernetes são 1.35, 1.36 e 1.37. O kind 0.33.0 publica uma imagem de nó 1.37.0 por digest. A referência abaixo é uma base didática publicada, não uma afirmação de que contenha o patch mais recente ou de que tenha sido executada nesta revisão:",
 "Em dezembro de 2026, as séries mantidas são 1.35, 1.36 e 1.37. O kind 0.33.0 publica uma imagem de nó 1.37.0 por digest, que é a usada no laboratório. Para atualizar, consulte as notas do release do kind, copie o novo digest e troque apenas a linha `image` do arquivo; o mesmo valor pode ser usado diretamente:"),
("02-09.md", "kind create cluster --name livro-revisao --image \"$IMAGEM_KIND\"",
 "kind create cluster --name livro-teste --image \"$IMAGEM_KIND\""),
("02-09.md", "Antes de executar, confira os patches e avisos do release escolhido, capacidade do host, arquitetura e política de rede. O networking padrão do kind não implementa sozinho enforcement de NetworkPolicy. Instale e configure uma implementação compatível em um ambiente autorizado, ou escolha uma distribuição que o forneça e comprove o efeito. O pacote não instala uma rede no host nem altera suas proteções.",
 "Antes de executar, confira os patches e avisos do release escolhido, capacidade do host, arquitetura e versão de cgroup. O kindnetd aplica NetworkPolicy desde o kind 0.24; se você usar outra distribuição, como k3s ou minikube, confira o plugin de rede e comprove o efeito com `verificar-rede.sh`. Nenhum roteiro do livro altera a rede ou as proteções do host."),
("02-09.md", "Uma implantação nova deve escolher conscientemente uma versão de perfil compatível e mantida, em vez de herdar `v1.31` sem revisão.",
 "O laboratório fixa `v1.37`, igual à versão do nó. Ao atualizar o cluster, atualize também esse rótulo de forma deliberada, depois de testar os manifestos contra o perfil novo."),
("02-09.md", "Referências: https://github.com/open-policy-agent/opa/releases/tag/v1.22.0 https://www.openpolicyagent.org/docs/policy-testing",
 "Referências: https://github.com/open-policy-agent/opa/releases/tag/v1.23.3 https://www.openpolicyagent.org/docs/policy-testing https://kyverno.io/docs/policy-types/validating-policy/"),
# ---------- 02-99
("02-99-encerramento.md", "O mini projeto reúne os arquivos dos capítulos em um pacote local.",
 "O mini projeto reúne os arquivos dos capítulos, que estão prontos na pasta `modulo-02/` do repositório do livro."),
("02-99-encerramento.md", """laboratorio/
  README.md
  .gitignore
  .dockerignore
  Dockerfile
  app.py
  instalar-ferramentas.sh
  verificar-docker.py
  terraform/main.tf
  k8s/namespace.yaml
  k8s/base.yaml
  k8s/pod-invalido.yaml
  k8s/rede.yaml
  k8s/clientes.yaml
  k8s/rbac.yaml""",
 """modulo-02/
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
  workflows/confianca-papel-aws.json"""),
("02-99-encerramento.md", """Primeiro leia o inventário de arquivos e requisitos. Na raiz da pasta extraída, instale as ferramentas locais em uma pasta ignorada, quando forem necessárias:

```
bash instalar-ferramentas.sh "$PWD/.tools"
export PATH="$PWD/.tools:$PATH"
terraform version
docker version
```

O script baixa artefatos oficiais para Linux x86-64 e verifica checksums. Ele não instala Docker nem configura o daemon. Um ambiente sem acesso ao daemon precisa ser preparado por um procedimento autorizado; não se resolve isso desabilitando controles do host.""",
 """Primeiro leia o README da pasta e confira as ferramentas. O Apêndice A mostra a instalação de cada uma com checksum conferido:

```
terraform version
docker version
kind version
kubectl version --client
```

Nenhum roteiro instala Docker nem configura o daemon. Um ambiente sem acesso ao daemon precisa ser preparado por um procedimento autorizado; não se resolve isso desabilitando controles do host."""),
("02-99-encerramento.md", "Execute a sonda com os limites apresentados e use `python3 verificar-docker.py` para avaliar propriedades observadas. O verificador compara resposta de saúde, UID, capacidades efetivas, `NoNewPrivs`, configuração de execução e recusa de escrita. Ele falha se uma expectativa não for satisfeita.",
 "Depois execute `bash verificar-conteiner.sh`: ele sobe a sonda com os limites apresentados e compara resposta de saúde, 404, UID, capacidades efetivas, `NoNewPrivs`, limites configurados, publicação em loopback e recusa de escrita. Ele termina com código 1 se uma expectativa não for satisfeita. Em seguida, rode a varredura de IaC do capítulo 2.2, os testes de política do capítulo 2.9 e, se tiver cosign e syft, `bash assinar-local.sh`."),
("02-99-encerramento.md", "Crie um cluster dedicado somente se o ambiente suportar a execução. Carregue a imagem, confirme contexto e crie o namespace antes da validação dos demais objetos:",
 "Crie o cluster dedicado com `kind create cluster --config kind-config.yaml`, como no capítulo 2.4. Carregue a imagem, confirme contexto e crie o namespace antes da validação dos demais objetos:"),
("02-99-encerramento.md", """kubectl apply -f k8s/clientes.yaml
kubectl -n livro-m2 wait --for=condition=Ready \\
  pod/cliente-permitido pod/cliente-negado --timeout=120s
IP_SERVICO="$(kubectl -n livro-m2 get service saude \\
  -o jsonpath='{.spec.clusterIP}')"
ALVO_HTTP="http://$IP_SERVICO:8080/saude"
kubectl -n livro-m2 exec cliente-permitido -- python -c \\
  "import urllib.request as u; print(u.urlopen('$ALVO_HTTP', timeout=3).read())"
kubectl -n livro-m2 exec cliente-negado -- python -c \\
  "import urllib.request as u; print(u.urlopen('$ALVO_HTTP', timeout=3).read())"
kubectl apply -f k8s/rede.yaml""",
 """kubectl apply -f k8s/clientes.yaml
kubectl -n livro-m2 wait --for=condition=Ready \\
  pod/cliente-autorizado pod/cliente-nao-autorizado --timeout=120s
bash verificar-rede.sh      # antes da política: os dois devem responder 200
kubectl apply -f k8s/rede.yaml
bash verificar-rede.sh      # depois: autorizado 200, não autorizado falha"""),
("02-99-encerramento.md", "Depois de aplicar `rede.yaml`, repita os dois comandos `exec`: apenas o permitido deve continuar alcançando.",
 "Depois de aplicar `rede.yaml`, apenas `cliente-autorizado` deve continuar alcançando a sonda."),
("02-99-encerramento.md", """### Registro de validação desta edição

Na preparação deste material, Terraform 1.9.8 foi instalado com checksum conferido. O fluxo local aceitou a configuração prevista, rejeitou os dois parâmetros incompatíveis e não apresentou diferenças depois da aplicação. O registro local foi removido por um plano de destruição específico do exercício.""",
 """### Registro de validação

Os laboratórios deste módulo foram executados em 19 de dezembro de 2026, em Linux x86-64 com Docker Engine 29.9.3. O registro completo, com todos os módulos, está em `REGISTRO-DE-VALIDACAO.md` no repositório do livro.

Com Terraform 1.17.3, o fluxo local aceitou a configuração prevista, rejeitou os dois parâmetros incompatíveis (CIDR `0.0.0.0/0` e criptografia desligada) e retornou `-detailed-exitcode` 0 depois da aplicação. O registro local foi removido por um plano de destruição específico do exercício. A varredura de IaC produziu os resultados do capítulo 2.2: Checkov 3.4.15 com 11 aprovações e 3 falhas, Trivy 0.77.0 com 1 achado HIGH."""),
("02-99-encerramento.md", "A imagem Python foi construída e a sonda respondeu corretamente. O verificador Docker concluiu 14 verificações,",
 "A imagem Python foi construída sobre `python:3.12-slim-bookworm` fixada por digest e a sonda respondeu corretamente. `verificar-conteiner.sh` concluiu 14 verificações,"),
("02-99-encerramento.md", "Os 14 documentos YAML dos arquivos complementares foram verificados estruturalmente contra o OpenAPI oficial do Kubernetes 1.31.4, interpretando `IntOrString` conforme seu significado. Esse conjunto inclui o objeto propositalmente incompatível com Pod Security: ele é estruturalmente válido, mas deve ser recusado pela política de admissão. A distinção demonstra por que schema e política são verificações diferentes.",
 "A política Rego passou nos 8 testes com OPA 1.23.3, e `opa eval` aprovou o Deployment de exemplo com código 0. A política Kyverno passou nos 4 testes da CLI 1.20.0 e recusou os 3 Deployments inválidos. O ensaio de assinatura local, com cosign 3.1.7, produziu os códigos da Tabela 2.7.2. O simulador de rotação de `controles.py` passou nos 6 testes. Os workflows de `workflows/` foram verificados com actionlint 1.7.12, sem erros."),
]
E.append(("02-99-encerramento.md", "A criação do cluster kind não foi concluída no ambiente de edição. A primeira tentativa encontrou ausência de suporte necessário à configuração IPv6 do bridge; uma tentativa diagnóstica com rede IPv4 separada avançou, mas o kubelet não ficou saudável. Isso não identifica, por si só, a causa final. Não foram alteradas proteções do host para contornar o problema. Portanto, rollout, admissão server-side, RBAC em execução e enforcement de NetworkPolicy permanecem **não validados neste ambiente**. As consultas AWS, Azure e Google Cloud também não foram executadas por esta edição. O resultado acima descreve a tentativa inicial. A execução posterior com k3s 1.36.4 está registrada no capítulo 6.9; não valida retroativamente este ambiente kind. A rota de atualização está no capítulo 2.9. As consultas aos provedores permanecem não executadas.",
 "O que **não** foi executado, e por quê: o ambiente de validação é um contêiner sem suporte a contêineres aninhados, e o kind não sobe nele. Rollout, admissão server-side, RBAC em execução e efeito de NetworkPolicy ficam, portanto, como verificação sua, com os critérios da tabela acima; os 18 objetos dos manifestos dos Módulos 2 e 7 foram conferidos com kubeconform 0.7.0 contra o schema do Kubernetes 1.37.0, em modo estrito, todos válidos. Validade de schema não é admissão: o `pod-invalido.yaml` também passa nessa etapa, e só o servidor deve recusá-lo. As consultas AWS, Azure e Google Cloud, o workflow keyless e a federação OIDC exigem contas e repositórios seus e também não foram executados. Não foram alteradas proteções do host para contornar nenhum desses limites."))
M = [
("02-02.md", "terraform {", "modulo-02/terraform/main.tf"),
("02-03.md", "import json", "modulo-02/app.py"),
("02-03.md", "ARG BASE_IMAGE=python@sha256", "modulo-02/Dockerfile"),
("02-03.md", ".git\n.venv", "modulo-02/.dockerignore"),
("02-04.md", "apiVersion: v1\nkind: Namespace", "modulo-02/k8s/base.yaml"),
("02-05.md", "apiVersion: networking.k8s.io/v1", "modulo-02/k8s/rede.yaml"),
("02-06.md", "apiVersion: v1", "modulo-02/k8s/rbac.yaml"),
]
