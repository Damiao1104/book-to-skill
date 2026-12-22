import unittest
from datetime import datetime, timedelta, timezone

from mcp import Aprovacoes, Identidade, Negado, autorizar_ferramenta

PEDIDOS = {"p1": {"tenant": "t-a", "dono": "ana"},
           "p2": {"tenant": "t-a", "dono": "bia"},
           "p3": {"tenant": "t-b", "dono": "ana"}}
ANA = Identidade("ana", "t-a", "mcp-pedidos", frozenset({"pedidos:ler", "chamados:criar"}))


class TestAutorizarFerramenta(unittest.TestCase):
    def test_dono_le_o_pedido(self):
        r = autorizar_ferramenta(ANA, "ler_pedido", {"pedido_id": "p1"}, PEDIDOS)
        self.assertFalse(r["requer_aprovacao"])

    def test_outra_audiencia(self):
        outra = Identidade("ana", "t-a", "outra-api", ANA.escopos)
        with self.assertRaisesRegex(Negado, "audiencia"):
            autorizar_ferramenta(outra, "ler_pedido", {"pedido_id": "p1"}, PEDIDOS)

    def test_nome_inventado(self):
        with self.assertRaisesRegex(Negado, "ferramenta"):
            autorizar_ferramenta(ANA, "apagar_tudo", {"pedido_id": "p1"}, PEDIDOS)

    def test_argumentos_extras(self):
        with self.assertRaisesRegex(Negado, "argumentos"):
            autorizar_ferramenta(ANA, "ler_pedido", {"pedido_id": "p1", "sql": "x"}, PEDIDOS)

    def test_outro_dono_no_mesmo_tenant(self):
        with self.assertRaisesRegex(Negado, "recurso"):
            autorizar_ferramenta(ANA, "ler_pedido", {"pedido_id": "p2"}, PEDIDOS)

    def test_outro_tenant(self):
        with self.assertRaisesRegex(Negado, "recurso"):
            autorizar_ferramenta(ANA, "ler_pedido", {"pedido_id": "p3"}, PEDIDOS)

    def test_sem_escopo(self):
        leitora = Identidade("ana", "t-a", "mcp-pedidos", frozenset({"pedidos:ler"}))
        with self.assertRaisesRegex(Negado, "escopo"):
            autorizar_ferramenta(leitora, "abrir_chamado", {"pedido_id": "p1", "resumo": "x"}, PEDIDOS)

    def test_acao_com_efeito_requer_aprovacao(self):
        r = autorizar_ferramenta(ANA, "abrir_chamado", {"pedido_id": "p1", "resumo": "x"}, PEDIDOS)
        self.assertTrue(r["requer_aprovacao"])


class TestAprovacao(unittest.TestCase):
    def setUp(self):
        self.ap = Aprovacoes()
        self.args = {"pedido_id": "p1", "resumo": "Revisar"}
        self.agora = datetime(2026, 10, 22, 12, tzinfo=timezone.utc)
        self.token = self.ap.emitir(ANA, "abrir_chamado", self.args, self.agora)

    def test_aprovacao_valida(self):
        self.ap.consumir(self.token, ANA, "abrir_chamado", self.args, self.agora)

    def test_uso_unico(self):
        self.ap.consumir(self.token, ANA, "abrir_chamado", self.args, self.agora)
        with self.assertRaisesRegex(Negado, "usada"):
            self.ap.consumir(self.token, ANA, "abrir_chamado", self.args, self.agora)

    def test_argumentos_alterados(self):
        with self.assertRaisesRegex(Negado, "outra_operacao"):
            self.ap.consumir(self.token, ANA, "abrir_chamado",
                             dict(self.args, resumo="Apagar"), self.agora)

    def test_expirada(self):
        with self.assertRaisesRegex(Negado, "expirada"):
            self.ap.consumir(self.token, ANA, "abrir_chamado", self.args,
                             self.agora + timedelta(minutes=10))

    def test_outro_usuario(self):
        bia = Identidade("bia", "t-a", "mcp-pedidos", ANA.escopos)
        with self.assertRaisesRegex(Negado, "outra_operacao"):
            self.ap.consumir(self.token, bia, "abrir_chamado", self.args, self.agora)


if __name__ == "__main__":
    unittest.main()
