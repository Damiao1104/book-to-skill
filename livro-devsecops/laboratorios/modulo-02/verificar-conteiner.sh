#!/usr/bin/env bash
# Sobe o conteiner endurecido e confere os efeitos (capitulo 2.3).
# Cada linha imprime OK ou FALHA; o script termina com codigo 1 se houver falha.
set -uo pipefail
nome=livro-m2-http
falhas=0
conferir() {  # descricao, comando
  if eval "$2" >/dev/null 2>&1; then echo "OK    $1"; else echo "FALHA $1"; falhas=$((falhas+1)); fi
}
docker rm -f "$nome" >/dev/null 2>&1 || true
docker run -d --name "$nome" \
  --read-only --cap-drop=ALL \
  --security-opt=no-new-privileges:true \
  --pids-limit=64 --memory=128m --cpus=0.5 \
  --tmpfs /tmp:rw,noexec,nosuid,size=16m \
  -p 127.0.0.1:18080:8080 livro-m2:local >/dev/null
sleep 2
status="$(docker exec "$nome" cat /proc/self/status)"
conferir "responde em /saude"                "curl -fsS http://127.0.0.1:18080/saude | grep -q ok"
conferir "rota desconhecida devolve 404"     "test \"\$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:18080/x)\" = 404"
conferir "porta publicada so em 127.0.0.1"   "docker port $nome | grep -qx '8080/tcp -> 127.0.0.1:18080'"
conferir "UID 10001"                         "test \"\$(docker exec $nome id -u)\" = 10001"
conferir "GID 10001"                         "test \"\$(docker exec $nome id -g)\" = 10001"
conferir "CapEff zerada"                     "grep -q '^CapEff:[[:space:]]*0000000000000000' <<<\"\$status\""
conferir "CapBnd zerada"                     "grep -q '^CapBnd:[[:space:]]*0000000000000000' <<<\"\$status\""
conferir "NoNewPrivs ativo"                  "grep -q '^NoNewPrivs:[[:space:]]*1' <<<\"\$status\""
conferir "rootfs somente leitura"            "test \"\$(docker inspect -f '{{.HostConfig.ReadonlyRootfs}}' $nome)\" = true"
conferir "escrita em /app recusada"          "! docker exec $nome python -c 'open(\"/app/x\",\"w\").write(\"x\")'"
conferir "/tmp gravavel"                     "docker exec $nome python -c 'open(\"/tmp/x\",\"w\").write(\"x\")'"
conferir "limite de PIDs 64"                 "test \"\$(docker inspect -f '{{.HostConfig.PidsLimit}}' $nome)\" = 64"
conferir "limite de memoria 128 MiB"         "test \"\$(docker inspect -f '{{.HostConfig.Memory}}' $nome)\" = 134217728"
conferir "base identificada por digest"      "grep -q '@sha256:' imagem-base.txt"
docker rm -f "$nome" >/dev/null
echo "falhas: $falhas"
exit $(( falhas > 0 ))
