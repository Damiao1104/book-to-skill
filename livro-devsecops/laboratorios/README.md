# DevSecOps em Profundidade — laboratórios

Repositório que acompanha o livro *DevSecOps em Profundidade* (1ª edição).
Cada pasta corresponde a um módulo; todos os exemplos usam dados fictícios
e rodam localmente, sem conta de nuvem e sem credenciais reais.

| Pasta | Capítulos | O que tem | Requisitos |
|---|---|---|---|
| `modulo-01` | 1.3, 1.5, mini projeto | Política de pedidos, 9 testes, instalador do Gitleaks com checksum, CI | Python 3.12+, Git |
| `modulo-02` | 2.2–2.10 | Terraform, varredura de IaC, contêiner endurecido, manifestos Kubernetes, Rego (8 testes), Kyverno, assinatura local com cosign, workflows OIDC/keyless, rotação de segredo | Python; opcionais: Terraform/OpenTofu, Docker, OPA, Kyverno CLI, cosign, syft, kind, Checkov/Trivy |
| `modulo-03` | 3.2–3.10, mini projeto | API Flask, 33 testes (API, identidade, priorização), mutação, Semgrep, pip-audit, matriz ASVS, ZAP passivo | Python, Docker (para o ZAP) |
| `modulo-04` | 4.2–4.9 | Replay de detecção (42 testes), regras Sigma 2.0, ensaio de restauração, modelos | Python |
| `modulo-05` | 5.4, mini projeto | Verificador documental de mudanças (34 testes), modelos de gestão | Python |
| `modulo-06` | 6.1–6.10 | Fronteira determinística (34 testes), autorização de ferramenta MCP (13 testes), verificador de caracteres ocultos (5 testes), modelos | Python |
| `ferramentas` | Capítulo 0, Apêndice A | `verificar-ambiente.sh` (confere o que falta) e `instalar-ferramentas.sh` (Linux x86-64, checksum conferido) | Bash, curl |
| `modulo-07` | 7.1–7.5 | Serviço integrado, telemetria real → detector, harness de avaliação com LLM local | Python; opcional: Ollama |

## Começar

```bash
git clone https://github.com/damiao1104/devsecops-em-profundidade.git
cd devsecops-em-profundidade
bash validar-tudo.sh
```

`validar-tudo.sh` executa tudo o que está disponível na sua máquina e pula,
com aviso, o que depende de uma ferramenta ausente. O Módulo 3 precisa do
ambiente da aplicação (`modulo-03/README.md`).

## O que estes laboratórios demonstram, e o que não demonstram

Os testes comprovam propriedades locais descritas nos capítulos: uma política
nega o que deve negar, um detector respeita suas fronteiras de janela, um
verificador recusa um hash divergente. Eles **não** validam um provedor de
identidade, um cluster de produção, um gerenciador de segredos real nem a
resistência de um modelo de linguagem. Cada README de módulo diz o que ficou
fora. O arquivo `REGISTRO-DE-VALIDACAO.md` registra a última execução
completa: versões, ambiente e resultados.

## Erros e atualizações

Versões de ferramentas e SHAs de actions envelhecem. Correções ficam em
`ERRATA.md`; abra uma *issue* se algo não reproduzir.

Licença do código: MIT. Os dados de exemplo são fictícios.
