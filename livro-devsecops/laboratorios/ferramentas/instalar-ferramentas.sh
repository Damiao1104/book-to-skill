#!/usr/bin/env bash
# Baixa as ferramentas dos laboratorios (Linux x86-64) dos releases oficiais,
# confere o SHA-256 contra o arquivo de checksums do MESMO release e instala
# em uma pasta informada. Nao usa sudo, nao desliga TLS, nao executa curl | sh.
# Uso: bash instalar-ferramentas.sh DESTINO [ferramenta...]
# Sem lista, instala todas. Versoes validadas em dezembro de 2026 (Apendice A).
set -euo pipefail
destino="${1:?informe a pasta de destino}"; shift || true
mkdir -p "$destino"; destino="$(cd "$destino" && pwd)"
[ "$(uname -s -m)" = "Linux x86_64" ] || { echo "Este roteiro cobre Linux x86-64; veja o Apendice A." >&2; exit 2; }
trab="$(mktemp -d)"; trap 'rm -rf "$trab"' EXIT
GH=https://github.com

baixar() {  # url_do_arquivo url_dos_checksums
  local arq; arq="$(basename "$1")"
  curl -fsSL --proto '=https' --tlsv1.2 -o "$trab/$arq" "$1"
  curl -fsSL --proto '=https' --tlsv1.2 -o "$trab/checksums" "$2"
  local esperado
  esperado="$(awk -v a="$arq" '{n=$2; sub(/^\*/,"",n)} n==a || NF==1 {print $1; exit}' "$trab/checksums")"
  [ -n "$esperado" ] || { echo "checksum de $arq nao encontrado" >&2; exit 1; }
  echo "$esperado  $trab/$arq" | sha256sum -c --quiet - && echo "checksum OK  $arq"
}
instalar_binario() { install -m 0755 "$trab/$1" "$destino/$2"; }
extrair() { tar -xzf "$trab/$1" -C "$trab" "$2"; install -m 0755 "$trab/$2" "$destino/$2"; }

instalar() {
  case "$1" in
    gitleaks)   v=8.30.1;  f=gitleaks_${v}_linux_x64.tar.gz
                baixar $GH/gitleaks/gitleaks/releases/download/v$v/$f $GH/gitleaks/gitleaks/releases/download/v$v/gitleaks_${v}_checksums.txt; extrair $f gitleaks ;;
    terraform)  v=1.17.3;  f=terraform_${v}_linux_amd64.zip
                baixar https://releases.hashicorp.com/terraform/$v/$f https://releases.hashicorp.com/terraform/$v/terraform_${v}_SHA256SUMS
                python3 -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract("terraform", sys.argv[2])' "$trab/$f" "$trab"; instalar_binario terraform terraform ;;
    opa)        v=1.23.3;  f=opa_linux_amd64_static
                baixar $GH/open-policy-agent/opa/releases/download/v$v/$f $GH/open-policy-agent/opa/releases/download/v$v/$f.sha256; instalar_binario $f opa ;;
    kyverno)    v=1.20.0;  f=kyverno-cli_v${v}_linux_x86_64.tar.gz
                baixar $GH/kyverno/kyverno/releases/download/v$v/$f $GH/kyverno/kyverno/releases/download/v$v/checksums.txt; extrair $f kyverno ;;
    trivy)      v=0.77.0;  f=trivy_${v}_Linux-64bit.tar.gz
                baixar $GH/aquasecurity/trivy/releases/download/v$v/$f $GH/aquasecurity/trivy/releases/download/v$v/trivy_${v}_checksums.txt; extrair $f trivy ;;
    cosign)     v=3.1.7;   f=cosign-linux-amd64
                baixar $GH/sigstore/cosign/releases/download/v$v/$f $GH/sigstore/cosign/releases/download/v$v/cosign_checksums.txt; instalar_binario $f cosign ;;
    syft)       v=1.58.0;  f=syft_${v}_linux_amd64.tar.gz
                baixar $GH/anchore/syft/releases/download/v$v/$f $GH/anchore/syft/releases/download/v$v/syft_${v}_checksums.txt; extrair $f syft ;;
    kind)       v=0.33.0;  f=kind-linux-amd64
                baixar $GH/kubernetes-sigs/kind/releases/download/v$v/$f $GH/kubernetes-sigs/kind/releases/download/v$v/$f.sha256sum; instalar_binario $f kind ;;
    kubectl)    v=1.37.0;  u=https://dl.k8s.io/release/v$v/bin/linux/amd64/kubectl
                baixar $u $u.sha256; instalar_binario kubectl kubectl ;;
    actionlint) v=1.7.12;  f=actionlint_${v}_linux_amd64.tar.gz
                baixar $GH/rhysd/actionlint/releases/download/v$v/$f $GH/rhysd/actionlint/releases/download/v$v/actionlint_${v}_checksums.txt; extrair $f actionlint ;;
    kubeconform) v=0.7.0;  f=kubeconform-linux-amd64.tar.gz
                baixar $GH/yannh/kubeconform/releases/download/v$v/$f $GH/yannh/kubeconform/releases/download/v$v/CHECKSUMS; extrair $f kubeconform ;;
    *) echo "ferramenta desconhecida: $1" >&2; exit 2 ;;
  esac
}

todas=(gitleaks terraform opa kyverno trivy cosign syft kind kubectl actionlint kubeconform)
for t in "${@:-${todas[@]}}"; do instalar "$t"; done
echo "instalado em $destino; acrescente ao PATH: export PATH=\"$destino:\$PATH\""
