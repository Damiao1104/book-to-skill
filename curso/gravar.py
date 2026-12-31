#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Grava a narracao do site com uma voz neural em portugues (Piper).

    pip install piper-tts        # e ffmpeg instalado
    python3 curso/gravar.py --voz pt_BR-faber-medium.onnx --saida site-curso
    python3 curso/gerar_site.py --saida site-curso

Voz: https://huggingface.co/rhasspy/piper-voices (pt/pt_BR/faber/medium).
Cria audio/NN.mp3 por disciplina e audio/tempos.json, com o inicio (em
segundos) de cada frase de cada slide: e o que mantem slide e voz juntos.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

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
}
PADRAO = re.compile(r"(?<![\w.-])(" + "|".join(sorted(map(re.escape, FALA), key=len, reverse=True)) + r")(?![\w-])")


def falar(texto: str) -> str:
    texto = re.sub(r"\b5x\b", "cinco vezes", texto)
    texto = PADRAO.sub(lambda m: FALA[m[1]], texto)
    texto = texto.replace("(", ", ").replace(")", "").replace("/", " ").replace(" ,", ",")
    return texto if texto[-1] in ".?!:" else texto + "."


def gravar(disciplina: dict, numero: int, voz, pasta: str) -> dict:
    taxa = voz.config.sample_rate
    pcm, tempos = bytearray(), []
    silencio = lambda s: pcm.extend(bytes(2 * int(taxa * s)))  # noqa: E731
    for slide in disciplina["slides"]:
        inicios = []
        for i, frase in enumerate([slide["h"], *slide["f"]]):
            inicios.append(round(len(pcm) / 2 / taxa, 2))
            for bloco in voz.synthesize(falar(frase)):
                pcm.extend(bloco.audio_int16_bytes)
            # Depois de uma pergunta de revisao, tempo para pensar.
            silencio(3 if slide["k"] == "per" and i == 0 else 0.6 if i == 0 else 0.35)
        silencio(0.6)
        tempos.append(inicios)
    destino = os.path.join(pasta, f"{numero:02d}.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(taxa), "-ac", "1", "-i", "-",
                    "-af", "loudnorm=I=-17:TP=-1.5", "-ar", "22050", "-b:a", "48k", destino], input=bytes(pcm), check=True)
    print(destino, flush=True)
    return {"t": tempos, "fim": round(len(pcm) / 2 / taxa, 2)}


if __name__ == "__main__":
    from piper_tts import PiperVoice

    p = argparse.ArgumentParser(description="Grava a narracao do site.")
    p.add_argument("--voz", required=True)
    p.add_argument("--saida", default="site-curso")
    p.add_argument("--disciplinas", type=int, nargs="*", help="regrava so estas e mantem as outras")
    a = p.parse_args()
    pasta = os.path.join(a.saida, "audio")
    os.makedirs(pasta, exist_ok=True)
    voz = PiperVoice.load(a.voz)
    ds = dict(enumerate(montar()["disciplinas"], 1))
    arquivo, tempos = os.path.join(pasta, "tempos.json"), {}
    if a.disciplinas:
        with open(arquivo, encoding="utf-8") as f:
            tempos = json.load(f)
    quais = a.disciplinas or list(ds)
    with ThreadPoolExecutor(2) as fila:
        feitos = fila.map(lambda n: gravar(ds[n], n, voz, pasta), quais)
        tempos.update((str(n), t) for n, t in zip(quais, feitos))
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(tempos, f)
    print(f"{sum(t['fim'] for t in tempos.values()) / 60:.0f} minutos")
