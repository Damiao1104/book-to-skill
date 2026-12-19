#!/usr/bin/env bash
# Executa as verificacoes locais de todos os modulos e imprime um resumo.
# Requisitos minimos: Python 3.12+. Opcionais (o passo e pulado se faltar):
# opa, kyverno, terraform, docker, semgrep, pip-audit, sigma, actionlint, kubeconform.
# Uso: bash validar-tudo.sh [arquivo-de-registro]
set -uo pipefail
raiz="$(cd "$(dirname "$0")" && pwd)"
registro="${1:-/dev/null}"
py="${PYTHON:-python3}"
falhas=0
passo() {  # nome, diretorio, comando...
  local nome="$1" dir="$2"; shift 2
  local saida codigo
  saida="$(cd "$raiz/$dir" && "$@" 2>&1)"; codigo=$?
  local ultima
  ultima="$(printf '%s\n' "$saida" | grep -v '^$' | tail -1 | cut -c1-110)"
  local ran; ran="$(printf '%s\n' "$saida" | grep -m1 '^Ran ' || true)"
  [ -n "$ran" ] && ultima="$ran; $ultima"
  printf '%-58s codigo=%s  %s\n' "$nome" "$codigo" "$ultima" | tee -a "$registro"
  return $codigo
}
espera() {  # codigo esperado, resto como passo
  local esperado="$1"; shift
  passo "$@"; local c=$?
  if [ "$c" -ne "$esperado" ]; then echo "  ^ esperado $esperado" | tee -a "$registro"; falhas=$((falhas+1)); fi
}
tem() { command -v "$1" >/dev/null 2>&1; }
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT

echo "== $(date -u +%Y-%m-%dT%H:%M:%SZ) $($py --version) $(uname -m)" | tee -a "$registro"
espera 0 "M1 testes de autorizacao"                modulo-01 "$py" -m unittest discover -s tests
espera 0 "M2 simulador de rotacao"                 modulo-02 "$py" -m unittest discover -s tests
tem opa && espera 0 "M2 testes Rego (opa test)"     modulo-02 opa test politicas/
tem opa && espera 0 "M2 modelo aprovado (opa eval)" modulo-02 opa eval --fail --format raw \
  --data politicas/admissao.rego --input modelos/deployment.json 'data.livro.admissao.allow == true'
tem kyverno && espera 0 "M2 ValidatingPolicy (kyverno test)" modulo-02 kyverno test kyverno/
tem kubeconform && espera 0 "M2 schema Argo CD (kubeconform + catalogo de CRDs)" modulo-02 kubeconform -strict -summary -schema-location default -schema-location "https://raw.githubusercontent.com/datreeio/CRDs-catalog/main/{{.Group}}/{{.ResourceKind}}_{{.ResourceAPIVersion}}.json" gitops/
if tem docker && docker image inspect falcosecurity/falco:0.42.1 >/dev/null 2>&1; then
  espera 0 "M2 regra Falco (falco -V)" modulo-02 docker run --rm -v "$PWD/modulo-02/runtime:/r:ro" falcosecurity/falco:0.42.1 falco -V /etc/falco/falco_rules.yaml -V /r/regras-falco.yaml
fi
tem kubeconform && espera 0 "M2/M7 schema dos manifestos (kubeconform)" . kubeconform -strict -summary -kubernetes-version 1.37.0 modulo-02/k8s/ modulo-07/k8s/
if tem terraform; then
  cp -r "$raiz/modulo-02/terraform" "$tmp/tf"
  (cd "$tmp/tf" && CHECKPOINT_DISABLE=1 terraform init -input=false >/dev/null && \
    CHECKPOINT_DISABLE=1 terraform validate -no-color) 2>&1 | grep -v '^$' | tail -1 | sed 's/^/M2 terraform validate: /' | tee -a "$registro"
fi
if [ -x "$raiz/modulo-03/.venv-app/bin/python" ]; then
  espera 0 "M3 testes da API e identidade"           modulo-03 .venv-app/bin/python -m unittest discover -s tests
  espera 0 "M3 mutacao dirigida"                     modulo-03 .venv-app/bin/python validar-local.py
else
  echo "M3 pulado: crie modulo-03/.venv-app (veja o README do modulo)" | tee -a "$registro"
fi
if tem semgrep; then
  espera 1 "M3 semgrep na amostra insegura (espera 1)" modulo-03 semgrep scan --config regras/semgrep.yaml \
    --metrics=off --disable-version-check --error --quiet fixtures/sast_vulneravel.py
  espera 0 "M3 semgrep na aplicacao (espera 0)"       modulo-03 semgrep scan --config regras/semgrep.yaml \
    --metrics=off --disable-version-check --error --quiet app.py rodar-lab.py identidade.py priorizacao.py validar-local.py fixtures/sast_parametrizado.py
fi
tem pip-audit && espera 0 "M3 pip-audit do lockfile"  modulo-03 pip-audit --disable-pip --require-hashes -r requirements.lock
espera 0 "M4 testes SecOps e restauracao"          modulo-04 "$py" -m unittest discover -s tests
espera 0 "M4 replay do cenario-base"               modulo-04 sh -c "$py gerar-eventos.py >/dev/null && $py secops.py eventos-ficticios.jsonl --saida '$tmp/m4' --inicio 2026-10-22T10:00:00Z --fim 2026-10-22T10:20:00Z"
espera 0 "M4 ensaio de restauracao"                modulo-04 "$py" executar_restauracao.py
tem sigma && espera 0 "M4 regras Sigma (sigma check)" modulo-04 sigma check regras/sigma/
espera 0 "M5 testes de governanca"                 modulo-05 "$py" -m unittest discover -s tests
espera 1 "M5 cenario-base (espera 1)"              modulo-05 "$py" governanca.py dados --saida "$tmp/m5" --servico pedidos \
  --inicio 2026-10-01T00:00:00Z --fim 2026-10-08T00:00:00Z --avaliado-em 2026-10-22T12:00:00Z
espera 0 "M6 testes da fronteira e MCP"            modulo-06 "$py" -m unittest discover -s tests
espera 0 "M6 suite de dez casos"                   modulo-06 "$py" fronteira.py suite.json --saida "$tmp/m6.json"
espera 0 "M6 caracteres ocultos no repositorio (espera 0)" . "$py" modulo-06/caracteres_ocultos.py .
espera 0 "M7 testes do servico e do harness"       modulo-07 "$py" -m unittest discover -s tests
espera 0 "M7 do evento real ao candidato"          modulo-07 "$py" exercicio_telemetria.py
if tem actionlint; then
  espera 0 "workflows (actionlint)" . actionlint -shellcheck= modulo-01/.github/workflows/ci.yml \
    modulo-0*/workflows/*.yml .github/workflows/laboratorios.yml
fi
echo "falhas: $falhas" | tee -a "$registro"
exit $(( falhas > 0 ))
