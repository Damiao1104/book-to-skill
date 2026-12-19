"""Politica DIDATICA de priorizacao de vulnerabilidades (capitulo 3.9).

O limiar de EPSS (0,1) e as faixas de CVSS sao escolhas deste exercicio,
nao limites prescritos por FIRST ou CISA. Cada organizacao define os seus.
"""
from __future__ import annotations

LIMIAR_EPSS = 0.1
APLICABILIDADE = {"sim", "nao", "desconhecida"}


def priorizar(cvss: float, epss: float, kev: bool, exposto: bool,
              aplicavel: str = "desconhecida", vex: str | None = None) -> str:
    """Devolve a proxima acao. Entradas fora do dominio sao recusadas."""
    if isinstance(cvss, bool) or not isinstance(cvss, (int, float)) or not 0 <= cvss <= 10:
        raise ValueError("cvss deve estar entre 0 e 10")
    if isinstance(epss, bool) or not isinstance(epss, (int, float)) or not 0 <= epss <= 1:
        raise ValueError("epss deve estar entre 0 e 1")
    if not isinstance(kev, bool) or not isinstance(exposto, bool):
        raise ValueError("kev e exposto devem ser booleanos")
    if aplicavel not in APLICABILIDADE:
        raise ValueError("aplicavel deve ser sim, nao ou desconhecida")

    # Uma declaracao de "nao afetado" e uma afirmacao tecnica a revisar,
    # nunca uma dispensa automatica, nem quando ha exploracao conhecida.
    if vex == "not_affected":
        return "revisar-justificativa-vex"
    if aplicavel == "nao":
        return "investigar-e-registrar-justificativa"
    if kev:
        return "conter-e-corrigir-imediatamente"
    if exposto and epss >= LIMIAR_EPSS:
        return "corrigir-com-prioridade"
    if cvss >= 9.0:
        return "corrigir-com-prioridade"
    if cvss >= 7.0 or epss >= LIMIAR_EPSS:
        return "corrigir-no-proximo-ciclo"
    return "tratar-na-manutencao"
