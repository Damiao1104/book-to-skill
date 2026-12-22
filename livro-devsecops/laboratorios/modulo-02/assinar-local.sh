#!/usr/bin/env bash
# Assinatura com chave LOCAL num registro LOCAL (capitulo 2.7).
# Demonstra o mecanismo assinar/verificar/recusar; nao demonstra keyless,
# Rekor publico nem politica de admissao. Requer docker, cosign 3.x e syft.
# No cosign 3, desligar o log de transparencia exige --use-signing-config=false
# junto com --tlog-upload=false (opcao marcada como obsoleta, mas funcional).
set -euo pipefail
trabalho="$(mktemp -d)"
trap 'docker rm -f livro-registro >/dev/null 2>&1 || true; rm -rf "$trabalho"' EXIT
docker run -d --rm --name livro-registro -p 127.0.0.1:5000:5000 registry:3 >/dev/null
sleep 2
docker tag livro-m2:local 127.0.0.1:5000/livro-m2:local
docker push -q 127.0.0.1:5000/livro-m2:local >/dev/null
digest="$(docker image inspect 127.0.0.1:5000/livro-m2:local --format '{{index .RepoDigests 0}}')"
echo "artefato: $digest"

export COSIGN_PASSWORD=''   # chave de laboratorio; nunca em producao
(cd "$trabalho" && cosign generate-key-pair >/dev/null 2>&1)
chave="$trabalho/cosign.key"; publica="$trabalho/cosign.pub"

syft "$digest" -o cyclonedx-json="$trabalho/sbom.cdx.json" -q
echo "SBOM: $(python3 -c 'import json,sys; print(len(json.load(open(sys.argv[1]))["components"]))' "$trabalho/sbom.cdx.json") componentes"

cosign sign --yes --use-signing-config=false --tlog-upload=false --key "$chave" "$digest" >/dev/null 2>&1
cosign attest --yes --use-signing-config=false --tlog-upload=false --key "$chave" \
  --type cyclonedx --predicate "$trabalho/sbom.cdx.json" "$digest" >/dev/null 2>&1

set +e
cosign verify --insecure-ignore-tlog=true --key "$publica" "$digest" >/dev/null 2>&1
echo "verificar assinatura com a chave correta: codigo $?"
cosign verify-attestation --insecure-ignore-tlog=true --key "$publica" \
  --type cyclonedx "$digest" >/dev/null 2>&1
echo "verificar atestacao SBOM: codigo $?"

(cd "$trabalho" && mkdir outra && cd outra && cosign generate-key-pair >/dev/null 2>&1)
cosign verify --insecure-ignore-tlog=true --key "$trabalho/outra/cosign.pub" "$digest" >/dev/null 2>&1
echo "verificar com outra chave: codigo $?"

docker build -q -t 127.0.0.1:5000/livro-m2:alterada - >/dev/null <<'DOCKERFILE'
FROM livro-m2:local
LABEL alterada=sim
DOCKERFILE
docker push -q 127.0.0.1:5000/livro-m2:alterada >/dev/null
outro="$(docker image inspect 127.0.0.1:5000/livro-m2:alterada --format '{{index .RepoDigests 0}}')"
cosign verify --insecure-ignore-tlog=true --key "$publica" "$outro" >/dev/null 2>&1
echo "verificar artefato alterado (outro digest): codigo $?"
