#!/usr/bin/env bash
# Confere o que esta instalado para os laboratorios e aponta o que falta.
# Nao instala nada. Retorno 0 se o essencial (git, python3) estiver presente.
set -uo pipefail
essencial_ok=1
linha() { printf '%-13s %-9s %-22s %s\n' "$1" "$2" "$3" "$4"; }
versao() {  # nome comando...
  local nome="$1"; shift
  command -v "$nome" >/dev/null 2>&1 || { echo ""; return; }
  "$@" 2>/dev/null | grep -Eo '[0-9]+\.[0-9]+(\.[0-9]+)?' | head -1
}
conferir() {  # nome minimo onde essencial comando...
  local nome="$1" minimo="$2" onde="$3" essencial="$4"; shift 4
  local v; v="$(versao "$nome" "$@")"
  if [ -z "$v" ]; then
    linha "$nome" "AUSENTE" "minimo $minimo" "$onde"
    [ "$essencial" = sim ] && essencial_ok=0
  elif [ "$(printf '%s\n%s\n' "$minimo" "$v" | sort -V | head -1)" != "$minimo" ]; then
    linha "$nome" "ANTIGO" "$v (minimo $minimo)" "$onde"
    [ "$essencial" = sim ] && essencial_ok=0
  else
    linha "$nome" "ok" "$v" "$onde"
  fi
}
echo "Plataforma: $(uname -s -m)"
linha FERRAMENTA SITUACAO VERSAO "USADA EM"
conferir git        2.40   "Modulo 01"    sim git --version
conferir python3    3.12   "Modulo 01"    sim python3 --version
conferir docker     27.0   "Modulo 02"    nao docker version --format '{{.Server.Version}}'
conferir terraform  1.9    "Capitulo 2.2" nao terraform version
conferir kind       0.33   "Capitulo 2.4" nao kind version
conferir kubectl    1.37   "Capitulo 2.4" nao kubectl version --client
conferir opa        1.0    "Capitulo 2.9" nao opa version
conferir kyverno    1.20   "Capitulo 2.9" nao kyverno version
conferir gitleaks   8.30   "Capitulo 1.3" nao gitleaks version
conferir cosign     3.0    "Capitulo 2.7" nao cosign version
conferir syft       1.0    "Capitulo 2.7" nao syft version
conferir trivy      0.60   "Capitulo 2.2" nao trivy --version
conferir actionlint 1.7    "Capitulo 1.5" nao actionlint -version
if command -v docker >/dev/null 2>&1 && ! docker info >/dev/null 2>&1; then
  echo "Aviso: o comando docker existe, mas o daemon nao respondeu (permissao ou servico parado)."
fi
echo "Semgrep e pip-audit sao instalados no ambiente virtual do Modulo 03."
echo "Para instalar o que falta em Linux x86-64: bash ferramentas/instalar-ferramentas.sh ~/.local/livro-bin"
[ "$essencial_ok" = 1 ] && exit 0 || { echo "Faltam itens essenciais."; exit 1; }
