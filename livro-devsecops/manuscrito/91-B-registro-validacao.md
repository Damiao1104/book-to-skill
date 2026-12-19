# Apêndice B – Registro de validação

Este apêndice reproduz o arquivo `REGISTRO-DE-VALIDACAO.md` do repositório do livro, gerado a partir dele para que os dois nunca divirjam. Os resultados do Módulo 07 com cluster k3s e modelo local, de outubro de 2026, estão no encerramento daquele módulo e não se repetem aqui.


Última execução completa: **19 de dezembro de 2026**, Linux x86-64
(contêiner Ubuntu 24.04), Python 3.12.3, Docker Engine 29.9.3 com cgroup v1.
Cada linha diz o que foi executado, com qual versão, e o que o resultado
permite concluir. "Não executado" significa exatamente isso.

### B.1 O que foi executado

| Mód. | Verificação | Versão | Resultado |
|---|---|---|---|
| — | `ferramentas/instalar-ferramentas.sh` (11 ferramentas) | versões do Apêndice A | 11 checksums `OK`; versões instaladas conferidas; hash divergente recusado (retorno 1) |
| — | `ferramentas/verificar-ambiente.sh` | — | retorno 0 com tudo instalado; ausências listadas sem instalar nada |
| 1 | `unittest` da política de pedidos | Python 3.12.3 e 3.13 | 9 testes OK |
| 1 | Mutação: remover a comparação de proprietário (cópia temporária) | — | 2 falhas, como esperado |
| 1 | `instalar-gitleaks.sh` | Gitleaks 8.30.1 | checksum `OK`; versão 8.30.1 |
| 1 | `gitleaks dir --redact` na pasta | 8.30.1 | `no leaks found` |
| 2 | `terraform init/fmt/validate/plan/apply/destroy` | Terraform 1.17.3 | plano e aplicação locais; `-detailed-exitcode` 0 após aplicar; CIDR `0.0.0.0/0` e criptografia falsa recusados na validação |
| 2 | Varredura de IaC em `terraform-varredura/` | Checkov 3.4.15 | 11 aprovadas, 3 falhas: CKV_AWS_24 (SSH aberto) e CKV2_AWS_5 nos dois grupos (não anexados) |
| 2 | Idem | Trivy 0.77.0 | 1 falha HIGH, AWS-0107 (entrada irrestrita) |
| 2 | `verificar-conteiner.sh` | Docker 29.9.3; base `python:3.12-slim-bookworm` por digest | 14/14 verificações OK |
| 2 | `opa test politicas/` e `opa eval` do modelo | OPA 1.23.3 | 8/8 PASS; `allow == true` com retorno 0 |
| 2 | `kyverno test kyverno/` e `kyverno apply` | Kyverno CLI 1.20.0 | 4 testes OK; 1 aprovado e 3 recusados. O tipo legado `ClusterPolicy` foi rejeitado pelo 1.20 |
| 2 | `assinar-local.sh` (chave local, registro local `registry:3`) | cosign 3.1.7, syft 1.58.0 | verificar: 0; atestação SBOM: 0; outra chave: 1; outro digest: 10 |
| 2 | `controles.py` (rotação simulada) | Python 3.12.3 | 6 testes OK |
| 2, 7 | Schema dos manifestos Kubernetes (`kubeconform -strict`) | kubeconform 0.7.0; schema 1.37.0 | 18 objetos em 7 arquivos, todos válidos (inclui `pod-invalido.yaml`, que é válido no schema e deve ser recusado na admissão) |
| 2 | Manifestos Argo CD (`gitops/`) com schema de CRD | kubeconform 0.7.0 + catálogo datreeio/CRDs-catalog | 2 objetos válidos; um campo inexistente acrescentado de propósito foi recusado |
| 2 | Regra Falco (`runtime/regras-falco.yaml`) | Falco 0.42.1 (`falcosecurity/falco@sha256:0ad5a831…712a6`) | `falco -V` com as regras padrão: Ok, retorno 0; uma regra com campo inexistente: retorno 1 |
| 2 | `actionlint` nos workflows | actionlint 1.7.12 | sem erros |
| — | `.github/workflows/laboratorios.yml` no GitHub Actions, em 19/12/2026, no repositório público | ubuntu-latest, Python 3.12.16 | jobs `politicas` e `python` concluídos com sucesso; a primeira execução falhou porque o `.gitignore` excluía os dados de evidência do Módulo 5, corrigido |
| 3 | Lockfile com hashes (`uv pip compile --generate-hashes`) | Flask 3.1.3 + 6 dependências | `pip check` sem problemas |
| 3 | `unittest` (API, identidade verificada, priorização) | Python 3.12.3 | 33 testes OK (18 + 8 + 7) |
| 3 | `validar-local.py` (mutação) | — | suíte original OK; mutante com 3 falhas |
| 3 | Semgrep na amostra insegura | Semgrep 1.190.0 | retorno 1; 6 achados; 0 erros |
| 3 | Semgrep na aplicação (6 alvos) | 1.190.0 | retorno 0; 0 achados; 0 erros |
| 3 | `pip-audit` do lockfile; CycloneDX | pip-audit 2.10.1 | sem vulnerabilidades conhecidas nos 7 componentes; CycloneDX 1.4 com 7 componentes |
| 3 | `pip-audit` de `flask==3.1.2` | 2.10.1 | `PYSEC-2026-2151`, correção em 3.1.3 |
| 3 | `avaliar-zap.py` | ZAP 2.17.1 (`zaproxy/zap-stable@sha256:d0fa70b1…9437c`) | 62 regras passivas; 4 verificações autenticadas OK (200, 200, 404, 401); 4 mensagens no ZAP (200, 401, 401, 401); 4 alertas Low 10036 |
| 4 | `unittest` (replay + restauração) | Python 3.12.3 | 42 testes OK |
| 4 | Replay do cenário-base | — | 19 linhas; 14 únicos; 13 no recorte; 1 duplicata; 4 rejeições; 1 fora do período; 2 candidatos (P1, P2) |
| 4 | Replay com limiar 6 | — | 0 candidatos |
| 4 | `executar_restauracao.py` | SQLite do Python 3.12.3 | `integrity_check: ok`; registros e hashes conferem |
| 4 | `sigma check`; conversão para SPL | sigma-cli 4.2.0; backend Splunk | 0 erros; conversão gerada (usa janelas fixas de 5 min, não deslizantes) |
| 4, 5 | Painéis HTML no Chromium (Playwright) | Chromium da Playwright | filtros coerentes (2 → 1/1; 5 → 1/2/2); 0 requisições externas |
| 5 | `unittest` | Python 3.12.3 | 34 testes OK |
| 5 | Cenário-base | — | retorno 1; 5 no escopo: 1 atende, 2 desvios, 2 inconclusivos |
| 5 | Cópia com 1 byte alterado | — | retorno 2; nenhum relatório publicado |
| 6 | `unittest` (fronteira, MCP, caracteres ocultos) | Python 3.12.3 | 52 testes OK (34 + 13 + 5) |
| 6 | `caracteres_ocultos.py` no repositório e no manuscrito | — | 0 caracteres suspeitos; numa dependência instalada (`pip` 24.0, `AUTHORS.txt`) encontrou 3 `U+202E`, um nome de contribuidor escrito de trás para frente: achado verdadeiro, sem risco |
| 6 | Suíte de dez casos | — | 10/10 coincidências, retorno 0 |
| 7 | `unittest` (serviço + harness com respostas simuladas) | Python 3.12.3 | 16 testes OK |
| 7 | `exercicio_telemetria.py` | — | 11 eventos (5 falhas, 5 sucessos, 1 negação); 0 rejeições; limiar 5: 1 candidato P1; limiar 6: 0 |

: Tabela B.1

### B.2 Defeitos encontrados durante a validação

1. **Kyverno 1.20** não executa mais `kyverno.io/v1 ClusterPolicy`; a política foi reescrita como `ValidatingPolicy` (CEL).
2. **cosign 3** exige `--use-signing-config=false` junto de `--tlog-upload=false` para assinar sem log de transparência.
3. **Normalização de tempo (Módulo 4):** truncar para segundos fazia um sucesso no mesmo segundo do gatilho deixar de ser "posterior". O candidato do Módulo 7 caía de P1 para P2. Agora a fração de segundo é preservada e a ordenação usa o instante, não o texto.
4. **Rede `--internal` do Docker** não publica portas; a API do ZAP passou a ser chamada por `docker exec`.
5. **Build de imagem atrás de proxy TLS:** o `pip` dentro do build não alcança o índice; o Módulo 3 usa wheelhouse baixado com `--require-hashes`.

### B.3 O que não foi executado

| Item | Motivo | Como validar |
|---|---|---|
| Cluster kind (capítulos 2.4–2.6, 7.2), Argo CD e Falco em execução (capítulo 2.10) | runc aninhado indisponível no contêiner de validação | `kind create cluster --config modulo-02/kind-config.yaml` numa máquina com Docker |
| Assinatura keyless e OIDC para nuvem | exige repositório GitHub e conta de nuvem autorizados | `modulo-02/workflows/*.yml` num repositório de teste |
| Avaliação com LLM (`avaliar_llm.py`) | sem Ollama nem modelo neste ambiente | veja `modulo-07/README.md` |
| Workflows dos módulos no GitHub Actions (`modulo-*/workflows/`) | validados com actionlint; ficam fora de `.github/` e não rodam no repositório do livro | copiá-los para `.github/workflows/` de um repositório de teste |
| Consultas de leitura em AWS, Azure e Google Cloud (capítulo 2.1) | exigem conta e identidade do leitor | comandos do capítulo 2.1 numa conta de teste |
| Rotação com gerenciador de segredos real (capítulo 2.8) | depende do produto adotado | roteiro do capítulo 2.8 com dois consumidores |
| Integração com provedor de identidade (capítulo 3.8) | exige tenant de teste | roteiro do capítulo 3.8 |
| Servidor MCP remoto (capítulo 6.9) | o laboratório testa a fronteira de autorização, não o transporte | especificação MCP de autorização |

: Tabela B.2
