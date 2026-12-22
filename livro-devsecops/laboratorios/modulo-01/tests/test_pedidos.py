import unittest

from pedidos import AcessoNegado, Pedido, consultar_pedido


class TestAutorizacao(unittest.TestCase):
    def setUp(self):
        self.pedido = Pedido("p-001", "cliente-a")
        self.base = {"p-001": self.pedido}

    def test_proprietario_pode_consultar(self):
        resultado = consultar_pedido("cliente-a", "p-001", self.base)
        self.assertIs(resultado, self.pedido)

    def test_outro_cliente_nao_pode_consultar(self):
        with self.assertRaises(AcessoNegado):
            consultar_pedido("cliente-b", "p-001", self.base)

    def test_identidade_ausente_e_negada(self):
        with self.assertRaises(AcessoNegado):
            consultar_pedido(None, "p-001", self.base)

    def test_identidade_vazia_e_negada(self):
        with self.assertRaises(AcessoNegado):
            consultar_pedido("", "p-001", self.base)

    def test_pedido_inexistente_e_negado(self):
        with self.assertRaises(AcessoNegado):
            consultar_pedido("cliente-a", "p-999", self.base)

    def test_base_vazia_nega_acesso(self):
        with self.assertRaises(AcessoNegado):
            consultar_pedido("cliente-a", "p-001", {})

    def test_proprietario_vazio_e_negado(self):
        base = {"p-001": Pedido("p-001", "")}
        with self.assertRaises(AcessoNegado):
            consultar_pedido("cliente-a", "p-001", base)

    def test_negacao_nao_revela_existencia(self):
        mensagens = []
        for pedido_id in ("p-001", "p-999"):
            with self.assertRaises(AcessoNegado) as contexto:
                consultar_pedido("cliente-b", pedido_id, self.base)
            mensagens.append(str(contexto.exception))
        self.assertEqual(mensagens, ["Recurso indisponivel"] * 2)

    def test_consulta_nao_modifica_base(self):
        antes = self.base.copy()
        consultar_pedido("cliente-a", "p-001", self.base)
        self.assertEqual(self.base, antes)


if __name__ == "__main__":
    unittest.main()
