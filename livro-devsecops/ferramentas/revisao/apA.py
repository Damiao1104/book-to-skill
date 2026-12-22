E = [
("91-A-artefatos-plataforma.md", ": Tabela 1 Fonte: elaboração própria. Os sufixos seguem a convenção usual de nomenclatura de cada projeto e devem ser conferidos na página de releases vigente. Não baixei nem verifiquei os artefatos de todas as plataformas listadas.",
 """: Tabela A.1 Fonte: elaboração própria. Os sufixos seguem a convenção de nomenclatura de cada projeto; confira-os na página de releases vigente. Os artefatos Linux x86-64 foram baixados e verificados em dezembro de 2026; os das demais plataformas, não.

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
(sincronizado com o repositório)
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

Em macOS e Linux ARM, troque o nome do arquivo pelo da sua plataforma, conforme a Tabela A.1, e mantenha a conferência do checksum. No macOS, o Homebrew instala a maioria dessas ferramentas com verificação de integridade própria; registre, nesse caso, a versão que ele instalou. Semgrep, pip-audit e sigma-cli são pacotes Python e se instalam com `pip` em um ambiente virtual, em qualquer plataforma."""),
("91-A-artefatos-plataforma.md", "Há um ponto em que a intuição engana, e a execução descrita no Capítulo 6.9 o esclareceu. Ao seguir o procedimento do capítulo 2.3 em uma máquina ARM — `docker pull` seguido de `docker image inspect … RepoDigests` —, o digest resolvido foi exatamente `python@sha256:6a0e06f5…`, o mesmo valor fixado no Dockerfile daquele capítulo, preparado em x86-64.",
 "Há um ponto em que a intuição engana, e a execução do Módulo 07 em uma máquina ARM o esclareceu. Ao seguir o procedimento do capítulo 2.3 — `docker pull` seguido de `docker image inspect … RepoDigests` —, o digest resolvido foi exatamente `python@sha256:6a0e06f5…`, o mesmo valor obtido em x86-64."),
("91-A-artefatos-plataforma.md", """```
python3 -m venv .venv-app
.venv-app/bin/python -m pip install --upgrade pip
# Resolver NA plataforma de destino e registrar hashes do que foi efetivamente
obtido.
.venv-app/bin/python -m pip install flask
.venv-app/bin/python -m pip freeze > requirements-<plataforma>.txt
# Em seguida, produzir o lockfile com hashes pelo mecanismo adotado pelo projeto
# e revisar a diferença de artefatos antes de aceitar.
```""",
 """```
# Resolver NA plataforma de destino, a partir do mesmo requirements.in,
# e gerar um lockfile com os hashes dos artefatos dessa plataforma.
python3 -m venv .venv-lock
.venv-lock/bin/python -m pip install uv
.venv-lock/bin/uv pip compile --generate-hashes \\
  --python-platform aarch64-apple-darwin --python-version 3.12 \\
  requirements.in -o requirements-macos-arm64.lock
# Revisar a diferença em relação ao lockfile Linux antes de aceitar.
diff <(grep -v '^ ' requirements.lock) <(grep -v '^ ' requirements-macos-arm64.lock)
```

O lockfile do repositório foi gerado assim, com `uv pip compile --generate-hashes`, para Linux x86-64 e Python 3.12."""),
("91-A-artefatos-plataforma.md", "foi precisamente onde a preparação do Módulo 02 encontrou o obstáculo descrito na página 104, e a execução registrada no Capítulo 6.9 precisou de outro distribu",
 "foi precisamente onde a validação deste livro encontrou seu limite, como registra o encerramento do Módulo 02, e onde a execução do Módulo 07 precisou de outro distribu"),
("91-A-artefatos-plataforma.md", "“Gitleaks 8.24.3” descreve menos do que “Gitleaks 8.24.3, darwin_arm64, checksum conferido em 24/10/2026”.",
 "“Gitleaks 8.30.1” descreve menos do que “Gitleaks 8.30.1, darwin_arm64, checksum conferido em 19/12/2026”."),
("91-A-artefatos-plataforma.md", "precisou de outro distribuidor de cluster para contorná-lo sem mexer no host.",
 """precisou de outro distribuidor de cluster para contorná-lo sem mexer no host.

### Pouca memória ou cluster que não sobe

Se a máquina tiver menos de 8 GB de memória, ou se o kind não subir no seu ambiente, há três caminhos, em ordem de preferência. O primeiro é o k3d, que executa o k3s em contêineres, consome menos memória e traz um controlador de NetworkPolicy embutido; foi o caminho usado na execução do Módulo 07. Crie o cluster com `k3d cluster create livro-m2 --agents 0` e importe a imagem com `k3d image import livro-m2:local -c livro-m2`. O segundo é uma máquina virtual Linux descartável, local ou em nuvem com cota gratuita, que isola o laboratório do seu sistema. O terceiro é fazer apenas a parte que não exige cluster: Terraform, contêiner, validação de schema com kubeconform, testes de política com OPA e Kyverno, que cobrem a maior parte do Módulo 02.

Nos três casos, registre o ambiente usado junto ao resultado, como faz o encerramento do Módulo 07, e não altere proteções do host para fazer o cluster subir."""),
]
