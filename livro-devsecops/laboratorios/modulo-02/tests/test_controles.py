import unittest

from controles import CofreDidatico, Consumidor, CredencialRecusada


class TestRotacao(unittest.TestCase):
    def setUp(self):
        self.cofre = CofreDidatico()
        self.antiga = self.cofre.emitir()
        self.consumidor = Consumidor(self.cofre)
        self.consumidor.recarregar()

    def test_antiga_e_nova_aceitas_na_sobreposicao(self):
        valor_antigo = self.cofre.ler(self.antiga)
        nova = self.cofre.emitir()
        self.assertEqual(self.cofre.validar(valor_antigo), self.antiga)
        self.assertEqual(self.cofre.validar(self.cofre.ler()), nova)

    def test_consumidor_sem_recarga_continua_na_antiga(self):
        self.cofre.emitir()
        self.assertEqual(self.consumidor.operar(), self.antiga)

    def test_apos_revogacao_so_a_nova_e_aceita(self):
        valor_antigo = self.cofre.ler(self.antiga)
        nova = self.cofre.emitir()
        self.consumidor.recarregar()
        self.cofre.revogar(self.antiga)
        self.assertEqual(self.consumidor.operar(), nova)
        with self.assertRaises(CredencialRecusada):
            self.cofre.validar(valor_antigo)

    def test_revogar_antes_de_migrar_quebra_o_consumidor(self):
        self.cofre.emitir()
        self.cofre.revogar(self.antiga)
        with self.assertRaises(CredencialRecusada):
            self.consumidor.operar()

    def test_nao_revoga_a_versao_atual(self):
        with self.assertRaises(ValueError):
            self.cofre.revogar(self.antiga)

    def test_eventos_nao_contem_valores(self):
        valor = self.cofre.ler()
        self.cofre.emitir()
        self.cofre.revogar(self.antiga)
        self.assertTrue(all(valor not in e for e in self.cofre.eventos))
        self.assertEqual(self.cofre.eventos, ["emitida v1", "emitida v2", "revogada v1"])


if __name__ == "__main__":
    unittest.main()
