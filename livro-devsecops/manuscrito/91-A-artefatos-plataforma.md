# Apêndice A – Artefatos por plataforma

Preparei o laboratório deste livro para Bash em Linux x86-64. No capítulo “Como usar este livro” advirto que o Windows exige uma distribuição Linux pelo WSL2 e que macOS e ARM exigem o artefato oficial correspondente e sua verificação de integridade. Este apêndice converte essa advertência em procedimento.

O objetivo não é fornecer uma lista de endereços — que envelhece — e sim o método de resolução. A regra permanece a do capítulo 1.3: obter o artefato do canal oficial, conferir integridade contra o manifesto publicado e registrar a referência efetivamente usada.

### Identificar a plataforma antes de baixar

Dois comandos resolvem a ambiguidade mais comum, que é confundir a arquitetura do processador com a do interpretador instalado:

```
uname -s -m                       # sistema e arquitetura do host
python3 -c 'import platform; print(platform.machine(), platform.system())'
```

Em um Mac com processador Apple, `uname -m` responde `arm64`. Em um Mac com Intel, responde `x86_64`. No WSL2, responde `x86_64` com `Linux` — e é por isso que o roteiro principal funciona ali sem adaptação de artefato. Um shell rodando sob tradução binária pode responder a arquitetura emulada; quando houver dúvida, confira também no painel do sistema.

| Ferramenta | Linux x86-64 | Linux arm64 | macOS arm64 | Como conferir a integridade |
|---|---|---|---|---|
| Gitleaks | linux_x64 | linux_arm64 | darwin_arm64 | Arquivo de checksums do mesmo release; sha256sum -c na linha correspondente |
| Terraform | linux_amd64 | linux_arm64 | darwin_arm64 | Arquivo SHA256SUMS do release e, quando usada, sua assinatura |
| kubectl | linux/amd64 | linux/arm64 | darwin/arm64 | Arquivo .sha256 publicado ao lado do binário |
| kind | linux-amd64 | linux-arm64 | darwin-arm64 | Checksums do release; a imagem de nó tem digest próprio |
| Wheels Python | manylinux…x86_64 | manylinux… aarch64 | macosx…arm64 | Nova resolução com pip install --require-hashes e lockfile próprio |

: Tabela A.1 Fonte: elaboração própria. Os sufixos seguem a convenção de nomenclatura de cada projeto; confira-os na página de releases vigente. Os artefatos Linux x86-64 foram baixados e verificados em dezembro de 2026; os das demais plataformas, não.

### Instalação verificada em Linux x86-64

O repositório traz `ferramentas/instalar-ferramentas.sh`, que baixa as onze ferramentas dos laboratórios nas versões validadas, confere cada arquivo contra o arquivo de checksums publicado no mesmo release e instala em uma pasta informada, sem `sudo`:

```
bash ferramentas/instalar-ferramentas.sh "$HOME/.local/livro-bin"
export PATH="$HOME/.local/livro-bin:$PATH"
bash ferramentas/verificar-ambiente.sh
```

Para instalar só algumas, liste-as depois da pasta: `bash ferramentas/instalar-ferramentas.sh "$HOME/.local/livro-bin" opa kind kubectl`. O núcleo do roteiro é uma função de poucas linhas, que vale a pena entender porque é a mesma disciplina do capítulo 1.3:

<!-- lab: ferramentas/instalar-ferramentas.sh linhas=13-22 -->
```

baixar() {  # url_do_arquivo url_dos_checksums
  local arq; arq="$(basename "$1")"
  curl -fsSL --proto '=https' --tlsv1.2 -o "$trab/$arq" "$1"
  curl -fsSL --proto '=https' --tlsv1.2 -o "$trab/checksums" "$2"
  local esperado
  esperado="$(awk -v a="$arq" '{n=$2; sub(/^\*/,"",n)} n==a || NF==1 {print $1; exit}' "$trab/checksums")"
  [ -n "$esperado" ] || { echo "checksum de $arq nao encontrado" >&2; exit 1; }
  echo "$esperado  $trab/$arq" | sha256sum -c --quiet - && echo "checksum OK  $arq"
}
```

| Ferramenta | Versão validada | Arquivo Linux x86-64 | Arquivo de checksums |
|---|---|---|---|
| Gitleaks | 8.30.1 | `gitleaks_8.30.1_linux_x64.tar.gz` | `gitleaks_8.30.1_checksums.txt` |
| Terraform | 1.17.3 | `terraform_1.17.3_linux_amd64.zip` | `terraform_1.17.3_SHA256SUMS` |
| OPA | 1.23.3 | `opa_linux_amd64_static` | `opa_linux_amd64_static.sha256` |
| Kyverno CLI | 1.20.0 | `kyverno-cli_v1.20.0_linux_x86_64.tar.gz` | `checksums.txt` |
| Trivy | 0.77.0 | `trivy_0.77.0_Linux-64bit.tar.gz` | `trivy_0.77.0_checksums.txt` |
| cosign | 3.1.7 | `cosign-linux-amd64` | `cosign_checksums.txt` |
| syft | 1.58.0 | `syft_1.58.0_linux_amd64.tar.gz` | `syft_1.58.0_checksums.txt` |
| kind | 0.33.0 | `kind-linux-amd64` | `kind-linux-amd64.sha256sum` |
| kubectl | 1.37.0 | `kubectl` (dl.k8s.io) | `kubectl.sha256` |
| actionlint | 1.7.12 | `actionlint_1.7.12_linux_amd64.tar.gz` | `actionlint_1.7.12_checksums.txt` |
| kubeconform | 0.7.0 | `kubeconform-linux-amd64.tar.gz` | `CHECKSUMS` |

: Tabela A.2 Fonte: execução de `instalar-ferramentas.sh` em 19 de dezembro de 2026; os onze checksums conferiram, e um hash divergente provocado de propósito foi recusado.

Em macOS e Linux ARM, troque o nome do arquivo pelo da sua plataforma, conforme a Tabela A.1, e mantenha a conferência do checksum. No macOS, o Homebrew instala a maioria dessas ferramentas com verificação de integridade própria; registre, nesse caso, a versão que ele instalou. Semgrep, pip-audit e sigma-cli são pacotes Python e se instalam com `pip` em um ambiente virtual, em qualquer plataforma.

### Imagens de contêiner: o digest não é por plataforma

Há um ponto em que a intuição engana, e a execução do Módulo 07 em uma máquina ARM o esclareceu. Ao seguir o procedimento do capítulo 2.3 — `docker pull` seguido de `docker image inspect … RepoDigests` —, o digest resolvido foi exatamente `python@sha256:6a0e06f5…`, o mesmo valor obtido em x86-64.

A explicação é que esse digest identifica o **índice de manifestos** publicado no registro, e não a imagem de uma arquitetura específica. O runtime resolve, sob o índice, a imagem correspondente à plataforma em uso. A consequência prática é útil: fixar a base por digest, como o capítulo 2.3 recomenda, continua válido em qualquer das plataformas suportadas pela imagem — não é preciso um digest por arquitetura.

A consequência inversa também precisa ser dita. Como o digest do índice não distingue arquitetura, ele não garante que você executou o mesmo conteúdo binário que outra pessoa executou. Para reprodutibilidade exata, registre também a plataforma e, quando necessário, o digest da imagem específica. A verificação `docker image inspect -- format '{{.Os}}/{{.Architecture}}'` é a forma mais direta de anotá-la.

### O caso dos wheels: por que não basta trocar o sufixo

O capítulo 3.5 explica que o arquivo `requirements.lock` contém versões exatas e hashes dos wheels usados no laboratório, e que outra plataforma pode precisar de outro wheel e de outro hash. A tentação de editar o hash à mão para aceitar um download inesperado elimina a finalidade da verificação — digo isso naquele capítulo com todas as letras.

O procedimento correto é gerar um segundo lockfile, na plataforma de destino, e tratá-lo como artefato revisado:

```
# Resolver NA plataforma de destino, a partir do mesmo requirements.in,
# e gerar um lockfile com os hashes dos artefatos dessa plataforma.
python3 -m venv .venv-lock
.venv-lock/bin/python -m pip install uv
.venv-lock/bin/uv pip compile --generate-hashes \
  --python-platform aarch64-apple-darwin --python-version 3.12 \
  requirements.in -o requirements-macos-arm64.lock
# Revisar a diferença em relação ao lockfile Linux antes de aceitar.
diff <(grep -v '^ ' requirements.lock) <(grep -v '^ ' requirements-macos-arm64.lock)
```

O lockfile do repositório foi gerado assim, com `uv pip compile --generate-hashes`, para Linux x86-64 e Python 3.12.

A revisão precisa comparar não apenas versões, mas quais wheels binários entraram. Um pacote que no Linux usa wheel compilado pode, em outra plataforma, cair em compilação local — o que introduz dependências de compilador que o inventário do capítulo 3.5 não previa.

### Limites que não se resolvem com artefato

Trocar o artefato resolve a instalação, não as diferenças de ambiente. Três delas afetam diretamente os laboratórios.

**Docker em máquina virtual.** Em macOS e Windows, o daemon costuma executar dentro de uma máquina virtual. O capítulo 2.3 já adverte que, se o daemon estiver em outra máquina, o loopback e a porta publicada pertencem ao host do daemon. Essa observação deixa de ser hipótese e passa a ser a regra nessas plataformas.

**Capacidades e seccomp.** As verificações do capítulo 2.3 leem `/proc/self/status` dentro do contêiner, o que continua funcionando porque o contêiner é Linux. Já observações feitas no host sobre o processo não se traduzem: não existe `/proc` equivalente no macOS.

**Cluster aninhado.** O exercício de cluster local executa nós Kubernetes em contêineres. Em plataformas com virtualização intermediária, o consumo de memória e disco é maior e o comportamento do *bridge* de rede difere — foi precisamente onde a validação deste livro encontrou seu limite, como registra o encerramento do Módulo 02, e onde a execução do Módulo 07 precisou de outro distribuidor de cluster para contorná-lo sem mexer no host.

### Pouca memória ou cluster que não sobe

Se a máquina tiver menos de 8 GB de memória, ou se o kind não subir no seu ambiente, há três caminhos, em ordem de preferência. O primeiro é o k3d, que executa o k3s em contêineres, consome menos memória e traz um controlador de NetworkPolicy embutido; foi o caminho usado na execução do Módulo 07. Crie o cluster com `k3d cluster create livro-m2 --agents 0` e importe a imagem com `k3d image import livro-m2:local -c livro-m2`. O segundo é uma máquina virtual Linux descartável, local ou em nuvem com cota gratuita, que isola o laboratório do seu sistema. O terceiro é fazer apenas a parte que não exige cluster: Terraform, contêiner, validação de schema com kubeconform, testes de política com OPA e Kyverno, que cobrem a maior parte do Módulo 02.

Nos três casos, registre o ambiente usado junto ao resultado, como faz o encerramento do Módulo 07, e não altere proteções do host para fazer o cluster subir.

::: dica
**Dica:** registre a plataforma junto da versão em cada nota de laboratório. “Gitleaks 8.30.1” descreve menos do que “Gitleaks 8.30.1, darwin_arm64, checksum conferido em 19/12/2026”.
:::

::: atencao
**Atenção:** não desative verificação de integridade nem TLS para contornar a ausência de um artefato na sua plataforma. A ausência é informação: pode indicar que aquela combinação não é suportada pelo projeto.
:::

::: erro-comum
**Erro comum:** copiar o instalador do capítulo 1.3 em outra arquitetura trocando apenas o nome do arquivo, sem conferir o manifesto correspondente.
:::
