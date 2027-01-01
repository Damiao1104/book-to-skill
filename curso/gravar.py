#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Grava a narracao do curso com uma voz neural em portugues (Kokoro).

    pip install kokoro-onnx        # e ffmpeg instalado
    python3 curso/gravar.py --modelo kokoro-v1.0.onnx --vozes voices-v1.0.bin --saida site-curso
    python3 curso/gerar_site.py --saida site-curso

Modelo e vozes: https://github.com/thewh1teagle/kokoro-onnx/releases
Cria audio/NN.mp3 por disciplina e audio/tempos.json, com o inicio (em
segundos) de cada frase de cada slide: e o que mantem slide e voz juntos.
E a voz dos videos; o site usa a voz do Claude e so recorre a esta gravacao
quando nem ela nem a voz do aparelho estao disponiveis.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from concurrent.futures import ProcessPoolExecutor, as_completed

from gerar_site import montar

# Como dizer o que a voz leria errado. So muda a fala; a tela fica igual.
FALA = {
    "IA": "i á", "ADK": "a dê cá", "ADR": "a dê érre", "ADRs": "a dê érres", "MADR": "mádar", "MADRs": "mádars",
    "RAG": "régui", "SRE": "ésse érre é", "SLO": "ésse éle ó", "SLI": "ésse éle í", "LRU": "éle érre u",
    "LLMs": "éle éle emes", "PRDs": "pê érre dês", "PRs": "pê érres", "RFCs": "érre éfe cês", "APIs": "a pê ís",
    "SDKs": "ésse dê cás", "MCPs": "eme cê pês", "IDEs": "i dê és", "FIFO": "fifo", "OWASP": "ouáspi",
    "YAML": "iâmel", "prompt.yaml": "prompt ponto iâmel", "TDD": "tê dê dê", "MVP": "eme vê pê", "JSON": "djêison", "Scrum": "iscrâm", "N8N": "ene oito ene", "API": "a pê í", "Eric": "érric", "Ries": "ríis", "IaaS": "iás", "PaaS": "pás", "SaaS": "sás", "Strategy": "istrátedji", "fuzzy": "fâzi", "Supabase": "supabeise", "DevSecOps": "dév séc óps", "SCA": "ésse cê á", "Dockerfile": "dóquer fáil", "Kubernetes": "cubernétis", "Compose": "compôuz", "Zero Trust": "zírou trâst", "Trust": "trâst", "VPN": "vê pê ene", "ARM": "arm", "Trivy": "trívi", "BSIMM": "bíssim", "scanner": "iscâner", "shift left": "chíft léft", "Shift everywhere": "chíft évriuer", "firewall": "fáiruol", "MoSCoW": "móscou", "SAST": "sást", "DAST": "dást", "LGPD": "éle gê pê dê",
    "LLaMA": "lhama", "AI": "êi ái", "GenAI": "djen êi ái", "OpenAI": "oupen êi ái", "OpenAPI": "oupen a pê í",
    "CrewAI": "cru êi ái", "LiteLLM": "láite éle éle eme", "HyDE": "ráide", "ITER-RETGEN": "íter rétjen",
    "TypeORM": "táipe ó érre eme", "Query2Doc": "cuéri tu dóc", "E2E": "ponta a ponta", "UI": "u í",
    "cache": "cách", "caching": "quéchin", "Caching": "quéchin", "framework": "freimuork", "frameworks": "freimuorks",
    "Frameworks": "freimuorks", "backend": "béquend", "Backend": "béquend", "frontend": "frontend", "deploy": "deplói",
    "deploys": "deplóis", "Deploy": "deplói", "feature": "fítcher", "features": "fítchers", "Features": "fítchers",
    "Feature": "fítcher", "design": "dizáin", "Design": "dizáin", "runbook": "rânbuk", "Runbook": "rânbuk",
    "runbooks": "rânbuks", "Playbook": "pleibuk", "harness": "rárnes", "Harness": "rárnes", "debugging": "dibâguin",
    "streaming": "strímin", "Streaming": "strímin", "fine-tuning": "fáin tíunin", "Fine-tuning": "fáin tíunin",
    "Claude": "clód", "Cursor": "cârsor", "Hugging": "râguin", "Face": "feice", "DeepSeek": "díp sík",
    "Playwright": "plêiráit", "PostgreSQL": "póstgres", "Next.js": "néxt", "Nest.js": "nést", "SKILL.md": "arquivo skil",
    "AGENTS.md": "arquivo êigents", "CLAUDE.md": "arquivo clód", "Contract.md": "arquivo contrato",
    "agent.json": "êigent djêison", "agent-card.json": "êigent card djêison", "GitHub": "guit râb", "hook": "rúk",
    "hooks": "rúks", "guardrails": "gárd reils", "Guardrails": "gárd reils", "LangChain": "lêng tchêin",
    "LangGraph": "lêng gréf", "LangSmith": "lêng smíf", "embedding": "embédin", "embeddings": "embédins",
    "Embedding": "embédin", "Embeddings": "embédins", "chat": "tchét", "Agent": "êigent", "agent": "êigent",
    "Google": "gúgol", "copilotos": "copilotos", "Copilot": "coupáilot", "layout": "leiáut", "role": "rôul",
    "ChatOps": "tchét óps", "merge": "mêrdj", "commit": "comít", "commits": "comíts", "software": "sóftuer",
    "Software": "sóftuer", "shadcn": "chéd cê ene", "pgvector": "pê gê véctor", "tmux": "tê múks", "React": "riéct",
    "ReAct": "riéct", "vs": "versus", "vs.": "versus", "x": "versus", "ex": "por exemplo", "Tokens": "tôkens",
    "gRPC": "gê érre pê cê", "GraphQL": "gréf quiu él", "REST": "rést", "Kafka": "cáfca",
    "RabbitMQ": "rébit ême quiu", "Redis": "rédis", "WebSocket": "uéb sóquet", "SSE": "ésse ésse é",
    "Protobuf": "próto bâf", "FlatBuffers": "flét bâfers", "HTTP/2": "agá tê tê pê dois", "HTTP": "agá tê tê pê",
    "stdio": "ésse tê dê ái ó", "PRP": "pê érre pê", "PRD": "pê érre dê", "CAP": "cáp", "CDN": "cê dê ene",
    "Retry-After": "ritrái áfter", "Offload": "óf lôud", "gateway": "guêit uêi", "feed": "fíd",
    "fan-out on read": "fén aut on réd", "fan-out on write": "fén aut on ráit", "List-to-Must": "líst tu mâst",
    "Product Requirement Prompt": "pródact ricuáirment prompt", "System design": "sístem dizáin",
    "system design": "sístem dizáin", "Python": "páiton", "LinkedIn": "linquedín",
    "DDD": "dê dê dê", "Domain-Driven Design": "doumêin dríven dizáin", "event storming": "ivént istórmin", "Event storming": "ivént istórmin",
    "Clean Architecture": "clín árquitectur", "strangler": "istrênguler", "saga": "saga", "namespace": "nêim ispeis",
    "namespaces": "nêim ispeis", "Namespace": "nêim ispeis", "cgroup": "cê grúp", "cgroups": "cê grúps",
    "Cgroup": "cê grúp", "Docker Hub": "dóquer râb", "hello world": "relôu uârld", "WSL 2": "dábliu ésse éle dois",
    "ENTRYPOINT": "êntri póint", "CMD": "cê eme dê", "localhost": "lôucal rôust", "Gitflow": "guit flôu",
    "Conventional Commits": "convêncional comíts", "feat": "fít", "fix": "fics", "docs": "dócs",
    "pull request": "pul ricuést", "SOLID": "sólid", "Liskov": "líscov", "ORM": "ó érre eme",
    "Notification": "notificêichon", "CPF": "cê pê éfe", "exchange": "ecstchêindj", "direct": "dairéct",
    "topic": "tópic", "fanout": "fénaut", "Connect": "conéct", "Richardson": "rítchardson",
    "GET": "guét", "PUT": "put", "POST": "pôust", "dataloader": "dêita lôuder",
    "proto": "prôto", "Consul": "cônsul", "Gateway API": "guêit uêi a pê í", "API gateway": "a pê í guêit uêi",
    "Kong": "cóng", "OAuth": "ôu óf", "OAuth 2": "ôu óf dois", "OpenID Connect": "oupen ái dí conéct",
    "ID token": "ái dí tôken", "access token": "ácses tôken", "PKCE": "píc si", "JWT": "jóta dábliu tê",
    "Keycloak": "quí clôuc", "pod": "pód", "pods": "póds", "Pod": "pód",
    "Deployment": "deplóiment", "Service": "sârvis", "ConfigMap": "cônfig mép", "Secret": "síkret",
    "StatefulSet": "istêitful sét", "Ingress": "íngres", "cert-manager": "sârt mênadjer", "HPA": "agá pê á",
    "Terraform": "térraform", "Ansible": "ênsibol", "GitOps": "guit óps", "Argo CD": "argo cê dê",
    "cluster": "clâster", "latest": "lêitest", "Service mesh": "sârvis méch", "mesh": "méch",
    "Istio": "ístio", "proxy": "prócsi", "Circuit breaker": "sârquit brêiquer", "circuit breaker": "sârquit brêiquer",
    "OpenTelemetry": "oupen telémetri", "Prometheus": "promítius", "Elastic": "elástic", "Go": "gôu",
    "base 64": "beis sessenta e quatro", "build": "bíld",
}
TAXA = 24000
PADRAO = re.compile(r"(?<![\w.-])(" + "|".join(sorted(map(re.escape, FALA), key=len, reverse=True)) + r")(?![\w-])")


def falar(texto: str) -> str:
    texto = re.sub(r"\b5x\b", "cinco vezes", texto)
    texto = PADRAO.sub(lambda m: FALA[m[1]], texto)
    texto = texto.replace("(", ", ").replace(")", "").replace("/", " ").replace(" ,", ",")
    return texto if texto[-1] in ".?!:" else texto + "."


class Voz:
    """Kokoro com um fio so: quem roda em paralelo sao os processos."""

    def __init__(self, modelo: str, vozes: str, nome: str):
        import onnxruntime
        from kokoro_onnx import Kokoro
        o = onnxruntime.SessionOptions()
        o.intra_op_num_threads = 1
        self.nome = nome
        self.motor = Kokoro.from_session(onnxruntime.InferenceSession(modelo, o, providers=["CPUExecutionProvider"]), vozes)

    def pcm(self, texto: str) -> bytes:
        som, taxa = self.motor.create(falar(texto), voice=self.nome, lang="pt-br")
        assert taxa == TAXA
        return (som.clip(-1, 1) * 32767).astype("<i2").tobytes()


def gravar(disciplina: dict, numero: int, voz: tuple, pasta: str) -> dict:
    taxa, voz = TAXA, Voz(*voz)
    pcm, tempos = bytearray(), []
    silencio = lambda s: pcm.extend(bytes(2 * int(taxa * s)))  # noqa: E731
    for slide in disciplina["slides"]:
        inicios = []
        for i, frase in enumerate([slide["h"], *slide["f"]]):
            inicios.append(round(len(pcm) / 2 / taxa, 2))
            pcm.extend(voz.pcm(frase))
            # Depois de uma pergunta de revisao, tempo para pensar.
            silencio(3 if slide["k"] == "per" and i == 0 else 0.6 if i == 0 else 0.35)
        silencio(0.6)
        tempos.append(inicios)
    destino = os.path.join(pasta, f"{numero:02d}.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(taxa), "-ac", "1", "-i", "-",
                    "-af", "loudnorm=I=-17:TP=-1.5", "-ar", "24000", "-b:a", "64k", destino], input=bytes(pcm), check=True)
    print(destino, flush=True)
    return {"t": tempos, "fim": round(len(pcm) / 2 / taxa, 2)}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Grava a narracao do site.")
    p.add_argument("--modelo", required=True)
    p.add_argument("--vozes", required=True)
    p.add_argument("--voz", default="pm_alex")
    p.add_argument("--processos", type=int, default=os.cpu_count())
    p.add_argument("--saida", default="site-curso")
    p.add_argument("--disciplinas", type=int, nargs="*", help="regrava so estas e mantem as outras")
    a = p.parse_args()
    pasta = os.path.join(a.saida, "audio")
    os.makedirs(pasta, exist_ok=True)
    voz = (a.modelo, a.vozes, a.voz)
    ds = dict(enumerate(montar()["disciplinas"], 1))
    arquivo, tempos = os.path.join(pasta, "tempos.json"), {}
    if a.disciplinas:
        with open(arquivo, encoding="utf-8") as f:
            tempos = json.load(f)
    # As mais longas primeiro, para os processos terminarem juntos.
    quais = sorted(a.disciplinas or ds, key=lambda n: -sum(len(f) for x in ds[n]["slides"] for f in x["f"]))
    with ProcessPoolExecutor(a.processos) as fila:
        feitos = {fila.submit(gravar, ds[n], n, voz, pasta): n for n in quais}
        for f in as_completed(feitos):
            tempos[str(feitos[f])] = f.result()
            # Salva a cada disciplina: se a gravacao parar, o que ja saiu vale.
            with open(arquivo, "w", encoding="utf-8") as g:
                json.dump(dict(sorted(tempos.items(), key=lambda x: int(x[0]))), g)
    print(f"{sum(t['fim'] for t in tempos.values()) / 60:.0f} minutos")
