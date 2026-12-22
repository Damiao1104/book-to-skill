from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class Pedido:
    identificador: str
    proprietario: str


class AcessoNegado(PermissionError):
    pass


def consultar_pedido(
    usuario: str | None,
    pedido_id: str,
    pedidos: Mapping[str, Pedido],
) -> Pedido:
    if not usuario:
        raise AcessoNegado("Recurso indisponivel")
    pedido = pedidos.get(pedido_id)
    if (
        pedido is None
        or not pedido.proprietario
        or pedido.proprietario != usuario
    ):
        raise AcessoNegado("Recurso indisponivel")
    return pedido
