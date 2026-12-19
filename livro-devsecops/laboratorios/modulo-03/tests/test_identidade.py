import unittest
from datetime import datetime, timedelta, timezone

from identidade import IdentidadeVerificada, Negado, autorizar_leitura

AGORA = datetime(2026, 10, 22, 12, tzinfo=timezone.utc)
PEDIDO = {"tenant": "t-a", "dono": "ana"}


def ident(**kw):
    base = dict(sub="ana", tenant="t-a", aud="api-pedidos",
                papeis=frozenset({"cliente"}), expira_em=AGORA + timedelta(minutes=5))
    return IdentidadeVerificada(**{**base, **kw})


class TestAutorizarLeitura(unittest.TestCase):
    def test_dono_permitido(self):
        autorizar_leitura(ident(), PEDIDO, AGORA)

    def test_outro_dono_mesmo_tenant(self):
        with self.assertRaisesRegex(Negado, "recurso"):
            autorizar_leitura(ident(sub="bia"), PEDIDO, AGORA)

    def test_outro_tenant(self):
        with self.assertRaisesRegex(Negado, "recurso"):
            autorizar_leitura(ident(tenant="t-b"), PEDIDO, AGORA)

    def test_audiencia_errada(self):
        with self.assertRaisesRegex(Negado, "audiencia"):
            autorizar_leitura(ident(aud="outra-api"), PEDIDO, AGORA)

    def test_sem_papel(self):
        with self.assertRaisesRegex(Negado, "papel"):
            autorizar_leitura(ident(papeis=frozenset()), PEDIDO, AGORA)

    def test_expirada(self):
        with self.assertRaisesRegex(Negado, "expirada"):
            autorizar_leitura(ident(expira_em=AGORA), PEDIDO, AGORA)

    def test_sem_identidade(self):
        with self.assertRaisesRegex(Negado, "identidade"):
            autorizar_leitura(None, PEDIDO, AGORA)

    def test_dicionario_do_cliente_nao_e_identidade(self):
        falsa = {"sub": "ana", "tenant": "t-a", "aud": "api-pedidos",
                 "papeis": ["cliente"], "expira_em": AGORA + timedelta(hours=1)}
        with self.assertRaisesRegex(Negado, "identidade"):
            autorizar_leitura(falsa, PEDIDO, AGORA)


if __name__ == "__main__":
    unittest.main()
