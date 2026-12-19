#!/usr/bin/env bash
set -euo pipefail
destino="${1:?Informe uma pasta absoluta fora do checkout}"
versao='8.30.1'
mkdir -p "$destino"
destino="$(cd "$destino" && pwd)"
temporario="$(mktemp -d)"
trap 'rm -rf "$temporario"' EXIT
cd "$temporario"
base="https://github.com/gitleaks/gitleaks/releases/download/v${versao}"
arquivo="gitleaks_${versao}_linux_x64.tar.gz"
curl -fsSL --retry 2 "$base/$arquivo" -o "$arquivo"
curl -fsSL --retry 2 \
  "$base/gitleaks_${versao}_checksums.txt" -o checksums.txt
awk -v f="$arquivo" '$2 == f {print}' checksums.txt > escolhido.txt
test -s escolhido.txt
sha256sum -c escolhido.txt
tar -xzf "$arquivo" -C "$destino" gitleaks
"$destino/gitleaks" version
