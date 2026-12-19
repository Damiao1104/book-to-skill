# Apêndice C – O repositório do livro e como reproduzir os resultados

### Onde está e como está organizado

Todo o código do livro está em {{REPO}}. A versão que corresponde a esta edição é a *tag* `v1.0`; correções posteriores entram em novas versões e são listadas em `ERRATA.md`. Para obter exatamente o código descrito nas páginas:

```
git clone {{REPO}}.git
cd devsecops-em-profundidade
git checkout v1.0
bash ferramentas/verificar-ambiente.sh
```

| Pasta | O que contém | Capítulos |
|---|---|---|
| `ferramentas/` | Verificador do ambiente e instalador com checksum | Capítulo 0, Apêndice A |
| `modulo-01/` | Política de autorização de pedidos, testes, instalador do Gitleaks, workflow de CI | 1.3, 1.5, encerramento |
| `modulo-02/` | Terraform, varredura de IaC, contêiner endurecido, manifestos Kubernetes, políticas Rego e Kyverno, assinatura local, workflows de OIDC e keyless, GitOps e Falco, simulador de rotação | 2.2 a 2.10 |
| `modulo-03/` | API Flask, testes, mutação, regras Semgrep, lockfile com hashes, priorização, matriz ASVS, avaliação passiva com ZAP | 3.2 a 3.10 |
| `modulo-04/` | Replay de detecção, regras Sigma, ensaio de restauração, modelos de triagem e resposta | 4.2 a 4.9 |
| `modulo-05/` | Verificador documental de mudanças e modelos de gestão | 5.4, 5.5, encerramento |
| `modulo-06/` | Fronteira determinística para propostas de IA, autorização de ferramentas MCP, verificador de caracteres ocultos | 6.8 a 6.10 |
| `modulo-07/` | Serviço integrado, exercício de telemetria, harness de avaliação com modelo local | 7.1 a 7.5 |

: Tabela C.1

Cada pasta tem um `README.md` com os comandos e os resultados esperados. Quando o livro mostra um arquivo inteiro, o texto é idêntico ao do repositório: os blocos de código foram sincronizados a partir dos arquivos antes da diagramação. Quando mostra um trecho, o caminho do arquivo completo é indicado.

### Reproduzir tudo de uma vez

`validar-tudo.sh`, na raiz, executa as verificações de todos os módulos e imprime o código de saída de cada uma ao lado do esperado. Ferramentas ausentes são puladas e informadas, não contadas como falha:

```
bash validar-tudo.sh
```

Na validação desta edição, com todas as ferramentas instaladas, o roteiro terminou com `falhas: 0`. O workflow `.github/workflows/laboratorios.yml` executa os testes de todos os módulos e as políticas a cada mudança no repositório.

### Como ler um resultado diferente do livro

Ferramentas mudam. Se uma versão nova produzir um resultado diferente do registrado no Apêndice B, isso não significa necessariamente que algo está errado: pode ser uma regra nova do scanner, um aviso de vulnerabilidade publicado depois da validação ou uma mudança de comportamento documentada nas notas de versão. Antes de concluir, confira a versão que você usou, repita com a versão registrada e leia as notas de versão. Se encontrar um erro do livro ou do código, abra uma issue no repositório com o capítulo, o comando, a versão e a saída; as correções confirmadas entram em `ERRATA.md`.

### Estados usados no livro

Ao longo do livro, cada afirmação sobre um resultado está em um destes estados:

| Estado | Significado |
|---|---|
| Executado e registrado | Comando executado, com data, versão e ambiente no Apêndice B ou no encerramento do módulo |
| Validado estruturalmente | Sintaxe ou schema conferidos (actionlint, kubeconform, `falco -V`, `sigma check`), sem execução do comportamento |
| Conferido em fonte oficial | Versão, especificação ou comportamento consultado na documentação do projeto |
| Roteiro proposto | Procedimento descrito para o leitor executar no próprio ambiente, sem execução neste livro |

: Tabela C.2

A distinção é o princípio do livro aplicado a ele mesmo: uma afirmação só vale o que a evidência que a sustenta. Ao adaptar um laboratório para o seu trabalho, registre do mesmo modo o comando, o ambiente, as entradas e o que o resultado permite concluir.
