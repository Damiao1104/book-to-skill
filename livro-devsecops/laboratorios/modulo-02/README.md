# Módulo 2 — infraestrutura, contêiner e cluster

| Arquivo | Capítulo | Como executar |
|---|---|---|
| `terraform/main.tf` | 2.2 | `terraform init && terraform plan` (sem recursos de nuvem; funciona com OpenTofu) |
| `terraform-varredura/` | 2.2 | `checkov -d terraform-varredura` ou `trivy config terraform-varredura` (NÃO aplique) |
| `app.py`, `Dockerfile`, `verificar-conteiner.sh` | 2.3 | veja abaixo; 14 verificações de efeito |
| `kind-config.yaml`, `k8s/*.yaml`, `verificar-rede.sh` | 2.4–2.6 | `kind create cluster --config kind-config.yaml` |
| `politicas/`, `modelos/deployment.json` | 2.9 | `opa test politicas/ -v` (8 testes) |
| `kyverno/` | 2.9 | `kyverno test kyverno/` (Kyverno 1.20+, ValidatingPolicy) |
| `assinar-local.sh` | 2.7 | assinatura com chave local em registro local |
| `workflows/publicar-imagem.yml`, `workflows/oidc-aws.yml` | 2.6–2.7 | roteiros para o seu repositório (não executados aqui) |
| `controles.py` | 2.8 | `python3 -m unittest discover -s tests -v` |

Contêiner:

```bash
docker pull python:3.12-slim-bookworm
BASE_IMAGE="$(docker image inspect python:3.12-slim-bookworm --format '{{index .RepoDigests 0}}')"
printf '%s\n' "$BASE_IMAGE" > imagem-base.txt
docker build --build-arg BASE_IMAGE="$BASE_IMAGE" -t livro-m2:local .
bash verificar-conteiner.sh
```

Cluster (kind 0.33, Kubernetes 1.37): o kindnetd aplica NetworkPolicy desde o
kind 0.24. Em hosts com cgroup v1, descomente o patch em `kind-config.yaml`.
