"""Verificacao HTTP autenticada + inspecao PASSIVA com ZAP (Modulo 3).

Cria somente objetos com prefixo livro-m3 (rede --internal, sem portas
publicadas no host, API e ZAP),
recusa reutilizar objetos ja existentes e remove tudo ao terminar.
Tokens e a chave da API do ZAP ficam apenas em memoria.
Nao executa scan ativo nem visita alvos externos.
"""
from __future__ import annotations

import json
import secrets
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
REDE, APP, ZAP = "livro-m3-rede", "livro-m3-app", "livro-m3-zap"
IMAGEM_APP = "livro-m3:local"


def docker(*args: str, capturar: bool = True) -> str:
    r = subprocess.run(["docker", *args], capture_output=capturar, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"docker {args[0]} falhou: {(r.stderr or '').strip()[:300]}")
    return (r.stdout or "").strip()


def existe(tipo: str, nome: str) -> bool:
    r = subprocess.run(["docker", tipo, "inspect", nome], capture_output=True)
    return r.returncode == 0


def http(url: str, token: str | None = None, timeout: float = 5) -> tuple[int, str]:
    pedido = urllib.request.Request(url)
    if token:
        pedido.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(pedido, timeout=timeout) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def zap(chave: str, caminho: str, **params: str) -> dict:
    """Chama a API do ZAP de DENTRO do proprio conteiner (rede interna,
    nenhuma porta publicada). A chave vai no cabecalho, nao na URL."""
    query = urllib.parse.urlencode(params)
    corpo = docker("exec", ZAP, "curl", "-fsS", "--max-time", "30",
                   "-H", f"X-ZAP-API-Key: {chave}",
                   f"http://127.0.0.1:8090{caminho}?{query}")
    return json.loads(corpo)


def esperar(condicao, limite: float, descricao: str) -> None:
    fim = time.time() + limite
    while time.time() < fim:
        try:
            if condicao():
                return
        except (OSError, ValueError, RuntimeError, urllib.error.URLError):
            pass
        time.sleep(2)
    raise RuntimeError(f"tempo esgotado: {descricao}")


def main() -> int:
    imagem_zap = (RAIZ / "imagem-zap.txt").read_text().strip()
    for tipo, nome in (("container", APP), ("container", ZAP), ("network", REDE)):
        if existe(tipo, nome):
            print(f"objeto {nome} ja existe; remova-o conscientemente antes de repetir")
            return 2

    base = docker("image", "inspect", "python:3.12-slim-bookworm",
                  "--format", "{{index .RepoDigests 0}}")
    docker("build", "-q", "--build-arg", f"BASE_IMAGE={base}", "-t", IMAGEM_APP, str(RAIZ))

    token_a, token_b = secrets.token_urlsafe(24), secrets.token_urlsafe(24)
    chave = secrets.token_urlsafe(24)
    relatorio: dict = {"imagem_zap": imagem_zap, "imagem_base": base}
    try:
        docker("network", "create", "--internal", REDE)
        docker("run", "-d", "--name", APP, "--network", REDE,
               "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges:true",
               "--pids-limit=64", "--memory=192m", "--tmpfs", "/tmp:rw,nosuid,size=16m",
               "-e", f"LAB_TOKEN_A={token_a}", "-e", f"LAB_TOKEN_B={token_b}",
               IMAGEM_APP)
        docker("run", "-d", "--name", ZAP, "--network", REDE, imagem_zap,
               "zap.sh", "-daemon", "-silent", "-host", "0.0.0.0", "-port", "8090",
               "-config", f"api.key={chave}",
               "-config", "api.addrs.addr.name=.*", "-config", "api.addrs.addr.regex=true")
        # A rede e interna e nada e publicado no host. As verificacoes
        # autenticadas rodam com "docker exec" no conteiner da API, para que
        # os tokens nunca passem pelo ZAP nem apareçam no relatorio.
        esperar(lambda: zap(chave, "/JSON/core/view/version/").get("version"), 240, "API do ZAP")
        relatorio["zap_versao"] = zap(chave, "/JSON/core/view/version/")["version"]

        alvo = f"http://{APP}:18082"
        verificacao = (
            "import json,sys,urllib.request,urllib.error\n"
            "url,tok=sys.argv[1],sys.argv[2]\n"
            "r=urllib.request.Request(url)\n"
            "r.add_header('Authorization','Bearer '+tok)\n"
            "try: print(urllib.request.urlopen(r,timeout=5).status)\n"
            "except urllib.error.HTTPError as e: print(e.code)\n"
        )
        casos = [
            ("cliente-a le o proprio pedido", "/pedidos/1", token_a, 200),
            ("cliente-b le o proprio pedido", "/pedidos/3", token_b, 200),
            ("cliente-b tenta o pedido de cliente-a", "/pedidos/1", token_b, 404),
            ("token invalido", "/pedidos/1", secrets.token_urlsafe(24), 401),
        ]
        esperar(lambda: docker("exec", APP, "python", "-c", verificacao,
                               "http://127.0.0.1:18082/saude", "x") == "200", 60, "API")
        relatorio["http_autenticado"] = []
        for nome, caminho, token, esperado in casos:
            obtido = int(docker("exec", APP, "python", "-c", verificacao,
                                f"http://127.0.0.1:18082{caminho}", token))
            relatorio["http_autenticado"].append(
                {"caso": nome, "esperado": esperado, "obtido": obtido, "ok": obtido == esperado})

        scanners = zap(chave, "/JSON/pscan/view/scanners/")["scanners"]
        relatorio["regras_passivas_habilitadas"] = sum(s["enabled"] == "true" for s in scanners)
        urls = ["/saude", "/pedidos/1", "/pedidos?termo=a", "/inexistente"]
        relatorio["zap_visitas"] = []
        for caminho in urls:
            r = zap(chave, "/JSON/core/action/accessUrl/", url=alvo + caminho, followRedirects="false")
            relatorio["zap_visitas"].append({"url": caminho, "resposta": r})
        esperar(lambda: zap(chave, "/JSON/pscan/view/recordsToScan/")["recordsToScan"] == "0",
                120, "fila passiva")
        mensagens = zap(chave, "/JSON/core/view/messages/", baseurl=alvo)["messages"]
        relatorio["mensagens"] = [
            {"url": m["requestHeader"].split()[1], "status": m["responseHeader"].split()[1]}
            for m in mensagens
            if m.get("responseHeader") and m["responseHeader"].split()[1] != "0"]
        alertas = zap(chave, "/JSON/core/view/alerts/", baseurl=alvo)["alerts"]
        relatorio["alertas"] = [
            {"id": a["pluginId"], "nome": a["alert"], "risco": a["risk"], "url": a["url"]}
            for a in alertas]
    finally:
        for nome in (ZAP, APP):
            subprocess.run(["docker", "rm", "-f", nome], capture_output=True)
        subprocess.run(["docker", "network", "rm", REDE], capture_output=True)

    destino = RAIZ / "evidencias" / "zap-relatorio.json"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(json.dumps(relatorio, indent=2, ensure_ascii=False) + "\n")
    print(f"ZAP {relatorio['zap_versao']}; regras passivas: {relatorio['regras_passivas_habilitadas']}")
    for c in relatorio["http_autenticado"]:
        print(f"{'OK   ' if c['ok'] else 'FALHA'} {c['caso']}: {c['obtido']}")
    print("mensagens no ZAP:", [(m["url"], m["status"]) for m in relatorio["mensagens"]])
    resumo: dict[str, int] = {}
    for a in relatorio["alertas"]:
        chave_alerta = f"{a['id']} {a['nome']} ({a['risco']})"
        resumo[chave_alerta] = resumo.get(chave_alerta, 0) + 1
    for k, v in sorted(resumo.items()):
        print(f"alerta {k}: {v} instancia(s)")
    print(f"relatorio: {destino.relative_to(RAIZ)}")
    return 0 if all(c["ok"] for c in relatorio["http_autenticado"]) else 1


if __name__ == "__main__":
    sys.exit(main())
