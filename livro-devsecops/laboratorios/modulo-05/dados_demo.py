"""Gera a pasta de dados ficticios do Modulo 5 (recusa sobrescrever)."""
import hashlib
import json
import sys
from pathlib import Path

POPULACAO = [
    {"change_id": "M01", "servico": "pedidos", "commit": "a1b2c3d4e5f6", "autor": "dev-ana",
     "implantado_em": "2026-10-02T15:00:00Z"},
    {"change_id": "M02", "servico": "pedidos", "commit": "b2c3d4e5f6a1", "autor": "dev-bruno",
     "implantado_em": "2026-10-03T16:00:00Z"},
    {"change_id": "M03", "servico": "pedidos", "commit": "c3d4e5f6a1b2", "autor": "dev-carla",
     "implantado_em": "2026-10-04T10:00:00Z"},
    {"change_id": "M04", "servico": "pedidos", "commit": "d4e5f6a1b2c3", "autor": "dev-ana",
     "implantado_em": "2026-10-05T11:00:00Z"},
    {"change_id": "M05", "servico": "pedidos", "commit": "e5f6a1b2c3d4", "autor": "dev-bruno",
     "implantado_em": "2026-10-06T09:30:00Z"},
    {"change_id": "M06", "servico": "pedidos", "commit": "f6a1b2c3d4e5", "autor": "dev-carla",
     "implantado_em": "2026-09-28T14:00:00Z"},
]

EVIDENCIAS = {
    "M01": {"commit": "a1b2c3d4e5f6", "revisor": "dev-carla",
            "aprovado_em": "2026-10-02T13:00:00Z", "checks": {"testes": "success", "segredos": "success"}},
    "M02": {"commit": "b2c3d4e5f6a1", "revisor": "dev-bruno",
            "aprovado_em": "2026-10-03T14:00:00Z", "checks": {"testes": "success", "segredos": "success"}},
    "M03": {"commit": "c3d4e5f6a1b2", "revisor": "dev-ana",
            "aprovado_em": "2026-10-04T12:00:00Z", "checks": {"testes": "success", "segredos": "success"}},
    "M05": {"commit": "0000aaaa1111", "revisor": "dev-ana",
            "aprovado_em": "2026-10-06T08:00:00Z", "checks": {"testes": "success", "segredos": "success"}},
    "M06": {"commit": "f6a1b2c3d4e5", "revisor": "dev-ana",
            "aprovado_em": "2026-09-28T12:00:00Z", "checks": {"testes": "success", "segredos": "success"}},
}

EXCECOES = [
    {"change_id": "M02", "desvio": "autoaprovacao", "motivo": "Correcao urgente fora do horario",
     "autoridade": "gerente-plataforma", "controle_compensatorio": "Revisao posterior em 48 h",
     "valida_de": "2026-10-03T00:00:00Z", "valida_ate": "2026-10-10T00:00:00Z"},
    {"change_id": "M03", "desvio": "ordem_temporal", "motivo": "Janela de manutencao antecipada",
     "autoridade": "gerente-plataforma", "controle_compensatorio": "Monitoramento reforcado por 7 dias",
     "valida_de": "2026-10-01T00:00:00Z", "valida_ate": "2026-12-31T00:00:00Z"},
]


def gerar(destino: Path) -> None:
    destino.mkdir(parents=True, exist_ok=False)
    (destino / "evidencias").mkdir()
    manifesto = []
    for change_id, ev in EVIDENCIAS.items():
        item = next(p for p in POPULACAO if p["change_id"] == change_id)
        dado = {"schema": "revisao-v1", "change_id": change_id, "servico": item["servico"],
                "coletado_em": "2026-10-21T09:00:00Z", **ev}
        caminho = f"evidencias/{change_id}.json"
        conteudo = json.dumps(dado, indent=2, sort_keys=True) + "\n"
        (destino / caminho).write_text(conteudo, encoding="utf-8")
        manifesto.append({"change_id": change_id, "caminho": caminho,
                          "sha256": hashlib.sha256(conteudo.encode()).hexdigest()})
    escrever = lambda nome, dado: (destino / nome).write_text(  # noqa: E731
        json.dumps(dado, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    escrever("populacao.json", {"schema": "populacao-v1", "mudancas": POPULACAO})
    escrever("manifesto.json", {"schema": "manifesto-v1", "evidencias": manifesto})
    escrever("excecoes.json", {"schema": "excecoes-v1", "excecoes": EXCECOES})


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("uso: python3 dados_demo.py PASTA_NOVA")
    gerar(Path(sys.argv[1]))
    print(f"dados ficticios gravados em {sys.argv[1]}")
