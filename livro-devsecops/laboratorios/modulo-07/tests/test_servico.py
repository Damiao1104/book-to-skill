import io
import json
import secrets
import threading
import unittest
import urllib.error
import urllib.request

import servico


class TestServico(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ta, cls.tb = secrets.token_urlsafe(24), secrets.token_urlsafe(24)
        cls.srv = servico.criar_servidor({cls.ta: "cliente-a", cls.tb: "cliente-b"}, porta=0)
        cls.porta = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def setUp(self):
        self.buffer = io.StringIO()
        servico.SAIDA_EVENTOS = self.buffer

    def chamar(self, caminho, token=None, **cab):
        r = urllib.request.Request(f"http://127.0.0.1:{self.porta}{caminho}")
        if token:
            r.add_header("Authorization", f"Bearer {token}")
        for k, v in cab.items():
            r.add_header(k, v)
        try:
            with urllib.request.urlopen(r, timeout=5) as resp:
                return resp.status, json.loads(resp.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def eventos(self):
        return [json.loads(x) for x in self.buffer.getvalue().splitlines()]

    def test_dono_le(self):
        self.assertEqual(self.chamar("/pedidos/p-001", self.ta)[0], 200)

    def test_alheio_e_inexistente_iguais(self):
        self.assertEqual(self.chamar("/pedidos/p-001", self.tb), self.chamar("/pedidos/p-999", self.tb))

    def test_alegada_nao_autoriza(self):
        codigo, _ = self.chamar("/pedidos/p-001", None, **{"X-Lab-Usuario": "cliente-a"})
        self.assertEqual(codigo, 401)

    def test_alegada_vai_para_a_falha(self):
        self.chamar("/pedidos/p-001", "x" * 32, **{"X-Lab-Usuario": "cliente-a"})
        e = self.eventos()[-1]
        self.assertEqual((e["kind"], e["subject"]), ("authentication_failure", "cliente-a"))

    def test_sucesso_usa_a_verificada_mesmo_com_alegada_diferente(self):
        self.chamar("/pedidos/p-001", self.ta, **{"X-Lab-Usuario": "cliente-b"})
        sucesso = [e for e in self.eventos() if e["kind"] == "authentication_success"][-1]
        self.assertEqual(sucesso["subject"], "cliente-a")

    def test_negacao_emite_evento(self):
        self.chamar("/pedidos/p-001", self.tb)
        self.assertEqual(self.eventos()[-1]["kind"], "authorization_denied")

    def test_alegada_e_normalizada(self):
        self.chamar("/pedidos/p-001", "y" * 32, **{"X-Lab-Usuario": "<script>" + "a" * 100})
        sujeito = self.eventos()[-1]["subject"]
        self.assertLessEqual(len(sujeito), 40)
        self.assertNotIn("<", sujeito)

    def test_evento_tem_seis_campos(self):
        self.chamar("/pedidos/p-001", self.ta)
        self.assertEqual(set(self.eventos()[0]),
                         {"event_id", "timestamp", "service", "kind", "subject", "source_ip"})

    def test_token_nunca_aparece_nos_eventos(self):
        self.chamar("/pedidos/p-001", self.ta)
        self.chamar("/pedidos/p-001", self.tb)
        self.assertNotIn(self.ta, self.buffer.getvalue())
        self.assertNotIn(self.tb, self.buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
