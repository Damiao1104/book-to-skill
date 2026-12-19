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

: Tabela 1 Fonte: elaboração própria. Os sufixos seguem a convenção usual de nomenclatura de cada projeto e devem ser conferidos na página de releases vigente. Não baixei nem verifiquei os artefatos de todas as plataformas listadas.

### Imagens de contêiner: o digest não é por plataforma

Há um ponto em que a intuição engana, e a execução descrita no Capítulo 6.9 o esclareceu. Ao seguir o procedimento do capítulo 2.3 em uma máquina ARM — `docker pull` seguido de `docker image inspect … RepoDigests` —, o digest resolvido foi exatamente `python@sha256:6a0e06f5…`, o mesmo valor fixado no Dockerfile daquele capítulo, preparado em x86-64.

A explicação é que esse digest identifica o **índice de manifestos** publicado no registro, e não a imagem de uma arquitetura específica. O runtime resolve, sob o índice, a imagem correspondente à plataforma em uso. A consequência prática é útil: fixar a base por digest, como o capítulo 2.3 recomenda, continua válido em qualquer das plataformas suportadas pela imagem — não é preciso um digest por arquitetura.

A consequência inversa também precisa ser dita. Como o digest do índice não distingue arquitetura, ele não garante que você executou o mesmo conteúdo binário que outra pessoa executou. Para reprodutibilidade exata, registre também a plataforma e, quando necessário, o digest da imagem específica. A verificação `docker image inspect -- format '{{.Os}}/{{.Architecture}}'` é a forma mais direta de anotá-la.

### O caso dos wheels: por que não basta trocar o sufixo

O capítulo 3.5 explica que o arquivo `requirements.lock` contém versões exatas e hashes dos wheels usados no laboratório, e que outra plataforma pode precisar de outro wheel e de outro hash. A tentação de editar o hash à mão para aceitar um download inesperado elimina a finalidade da verificação — digo isso naquele capítulo com todas as letras.

O procedimento correto é gerar um segundo lockfile, na plataforma de destino, e tratá-lo como artefato revisado:

```
python3 -m venv .venv-app
.venv-app/bin/python -m pip install --upgrade pip
# Resolver NA plataforma de destino e registrar hashes do que foi efetivamente
obtido.
.venv-app/bin/python -m pip install flask
.venv-app/bin/python -m pip freeze > requirements-<plataforma>.txt
# Em seguida, produzir o lockfile com hashes pelo mecanismo adotado pelo projeto
# e revisar a diferença de artefatos antes de aceitar.
```

A revisão precisa comparar não apenas versões, mas quais wheels binários entraram. Um pacote que no Linux usa wheel compilado pode, em outra plataforma, cair em compilação local — o que introduz dependências de compilador que o inventário do capítulo 3.5 não previa.

### Limites que não se resolvem com artefato

Trocar o artefato resolve a instalação, não as diferenças de ambiente. Três delas afetam diretamente os laboratórios.

**Docker em máquina virtual.** Em macOS e Windows, o daemon costuma executar dentro de uma máquina virtual. O capítulo 2.3 já adverte que, se o daemon estiver em outra máquina, o loopback e a porta publicada pertencem ao host do daemon. Essa observação deixa de ser hipótese e passa a ser a regra nessas plataformas.

**Capacidades e seccomp.** As verificações do capítulo 2.3 leem `/proc/self/status` dentro do contêiner, o que continua funcionando porque o contêiner é Linux. Já observações feitas no host sobre o processo não se traduzem: não existe `/proc` equivalente no macOS.

**Cluster aninhado.** O exercício de cluster local executa nós Kubernetes em contêineres. Em plataformas com virtualização intermediária, o consumo de memória e disco é maior e o comportamento do *bridge* de rede difere — foi precisamente onde a preparação do Módulo 02 encontrou o obstáculo descrito na página 104, e a execução registrada no Capítulo 6.9 precisou de outro distribuidor de cluster para contorná-lo sem mexer no host.

::: dica
**Dica:** registre a plataforma junto da versão em cada nota de laboratório. “Gitleaks 8.24.3” descreve menos do que “Gitleaks 8.24.3, darwin_arm64, checksum conferido em 24/10/2026”.
:::

::: atencao
**Atenção:** não desative verificação de integridade nem TLS para contornar a ausência de um artefato na sua plataforma. A ausência é informação: pode indicar que aquela combinação não é suportada pelo projeto.
:::

::: erro-comum
**Erro comum:** copiar o instalador do capítulo 1.3 em outra arquitetura trocando apenas o nome do arquivo, sem conferir o manifesto correspondente.
:::
