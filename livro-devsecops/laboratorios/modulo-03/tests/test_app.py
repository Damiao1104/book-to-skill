import secrets
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from app import criar_app, criar_banco


class TestApi(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.banco = Path(self.dir.name) / "teste.sqlite3"
        criar_banco(self.banco)
        self.token_a = secrets.token_urlsafe(24)
        self.token_b = secrets.token_urlsafe(24)
        app = criar_app({self.token_a: "cliente-a", self.token_b: "cliente-b"}, self.banco)
        self.app = app
        self.cliente = app.test_client()

    def tearDown(self):
        self.dir.cleanup()

    def get(self, caminho, token=None):
        cab = {"Authorization": f"Bearer {token}"} if token else {}
        return self.cliente.get(caminho, headers=cab)

    def test_saude_publica(self):
        r = self.get("/saude")
        self.assertEqual((r.status_code, r.get_json()), (200, {"status": "ok"}))

    def test_proprietario_le_o_proprio_pedido(self):
        r = self.get("/pedidos/1", self.token_a)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["id"], 1)

    def test_cliente_alheio_recebe_404(self):
        self.assertEqual(self.get("/pedidos/1", self.token_b).status_code, 404)

    def test_alheio_e_inexistente_sao_indistinguiveis(self):
        alheio = self.get("/pedidos/1", self.token_b)
        inexistente = self.get("/pedidos/999", self.token_b)
        self.assertEqual(alheio.status_code, inexistente.status_code)
        self.assertEqual(alheio.get_json(), inexistente.get_json())

    def test_sem_token_recebe_401(self):
        self.assertEqual(self.get("/pedidos/1").status_code, 401)

    def test_token_invalido_recebe_401(self):
        self.assertEqual(self.get("/pedidos/1", "x" * 32).status_code, 401)

    def test_esquema_diferente_de_bearer_recebe_401(self):
        r = self.cliente.get("/pedidos/1", headers={"Authorization": f"Basic {self.token_a}"})
        self.assertEqual(r.status_code, 401)

    def test_token_nao_ascii_recebe_401(self):
        r = self.cliente.get(
            "/pedidos/1",
            headers={"Authorization": "Bearer " + "\u00e7" * 24},
        )
        self.assertEqual(r.status_code, 401)

    def test_busca_retorna_somente_pedidos_do_usuario(self):
        r = self.get("/pedidos?termo=a", self.token_b)
        self.assertEqual([p["id"] for p in r.get_json()["pedidos"]], [3])

    def test_busca_trata_entrada_como_valor(self):
        r = self.get("/pedidos?termo=%27%20OR%201%3D1%20--", self.token_b)
        self.assertEqual((r.status_code, r.get_json()["pedidos"]), (200, []))

    def test_termo_vazio_e_recusado(self):
        self.assertEqual(self.get("/pedidos?termo=", self.token_a).status_code, 400)

    def test_termo_longo_e_recusado(self):
        self.assertEqual(self.get("/pedidos?termo=" + "a" * 41, self.token_a).status_code, 400)

    def test_cabecalhos_de_seguranca(self):
        r = self.get("/saude")
        csp = r.headers["Content-Security-Policy"]
        for diretiva in ("default-src 'none'", "frame-ancestors 'none'",
                         "base-uri 'none'", "form-action 'none'"):
            self.assertIn(diretiva, csp)
        self.assertEqual(r.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(r.headers["Cache-Control"], "no-store")

    def test_falha_do_banco_devolve_erro_generico(self):
        with mock.patch("app.sqlite3.connect", side_effect=sqlite3.OperationalError("detalhe interno")):
            with self.assertLogs("pedidos", level="ERROR") as logs:
                r = self.get("/pedidos/1", self.token_a)
        self.assertEqual((r.status_code, r.get_json()), (503, {"erro": "indisponivel"}))
        self.assertNotIn("detalhe interno", r.get_data(as_text=True))
        self.assertNotIn(self.token_a, "".join(logs.output))

    def test_negacao_registrada_sem_token(self):
        with self.assertLogs("pedidos", "WARNING") as registro:
            r = self.cliente.get("/pedidos/3", headers={
                "Authorization": f"Bearer {self.token_a}", "X-Request-ID": "teste-correlacao-1"})
        self.assertEqual(r.status_code, 404)
        self.assertEqual(r.headers["X-Request-ID"], "teste-correlacao-1")
        linha = registro.output[0]
        for campo in ("acao=ler_pedido", "alvo=3", "usuario=cliente-a",
                      "resultado=404", "correlacao=teste-correlacao-1"):
            self.assertIn(campo, linha)
        self.assertNotIn(self.token_a, linha)

    def test_falha_de_autenticacao_registrada_sem_token(self):
        with self.assertLogs("pedidos", "WARNING") as registro:
            r = self.cliente.get("/pedidos/1", headers={
                "Authorization": "Bearer token-errado-com-tamanho", "X-Request-ID": "injetado acao=falsa"})
        self.assertEqual(r.status_code, 401)
        linha = registro.output[0]
        self.assertIn("acao=autenticar", linha)
        self.assertNotIn("token-errado-com-tamanho", linha)
        self.assertNotIn("injetado", linha)  # correlacao invalida e substituida

    def test_debug_desligado(self):
        self.assertFalse(self.app.debug)

    def test_tokens_curtos_sao_recusados_na_criacao(self):
        with self.assertRaises(ValueError):
            criar_app({"curto": "cliente-a"}, self.banco)


if __name__ == "__main__":
    unittest.main()
