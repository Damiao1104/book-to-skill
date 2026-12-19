#!/usr/bin/env bash
# Testa a NetworkPolicy a partir dos dois clientes (capitulo 2.5).
# Resultado esperado: autorizado=200, nao-autorizado=falha por timeout.
set -euo pipefail
ns=livro-m2
ip="$(kubectl -n "$ns" get service saude -o jsonpath='{.spec.clusterIP}')"
teste='import sys, urllib.request
try:
    r = urllib.request.urlopen(sys.argv[1], timeout=3)
    print(r.status)
except Exception as e:
    print("falha:", type(e).__name__)
    sys.exit(1)'
for pod in cliente-autorizado cliente-nao-autorizado; do
  printf '%s -> ' "$pod"
  kubectl -n "$ns" exec "$pod" -- python -c "$teste" "http://$ip:8080/saude" || true
done
