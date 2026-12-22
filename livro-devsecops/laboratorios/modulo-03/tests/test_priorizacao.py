import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from priorizacao import priorizar  # noqa: E402


class TestePriorizacao(unittest.TestCase):
    def test_kev_vence_epss_baixo(self):
        self.assertEqual(priorizar(5.0, 0.01, True, False, "sim"),
                         "conter-e-corrigir-imediatamente")

    def test_vex_nao_dispensa_mesmo_com_kev(self):
        self.assertEqual(priorizar(9.8, 0.9, True, True, "sim", vex="not_affected"),
                         "revisar-justificativa-vex")

    def test_funcao_nao_usada_exige_justificativa(self):
        self.assertEqual(priorizar(9.8, 0.5, False, True, "nao"),
                         "investigar-e-registrar-justificativa")

    def test_fronteira_do_epss(self):
        self.assertEqual(priorizar(4.0, 0.1, False, True), "corrigir-com-prioridade")
        self.assertEqual(priorizar(4.0, 0.0999, False, True), "tratar-na-manutencao")

    def test_epss_alto_sem_exposicao(self):
        self.assertEqual(priorizar(4.0, 0.5, False, False), "corrigir-no-proximo-ciclo")

    def test_fronteiras_do_cvss(self):
        self.assertEqual(priorizar(9.0, 0.0, False, False), "corrigir-com-prioridade")
        self.assertEqual(priorizar(8.9, 0.0, False, False), "corrigir-no-proximo-ciclo")
        self.assertEqual(priorizar(7.0, 0.0, False, False), "corrigir-no-proximo-ciclo")
        self.assertEqual(priorizar(6.9, 0.0, False, False), "tratar-na-manutencao")

    def test_entradas_invalidas(self):
        for args in [(10.1, 0.1, False, False), (-1, 0.1, False, False),
                     (5, 1.5, False, False), (5, "0.2", False, False),
                     (True, 0.1, False, False), (5, 0.1, "sim", False)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                priorizar(*args)
        with self.assertRaises(ValueError):
            priorizar(5, 0.1, False, False, "talvez")


if __name__ == "__main__":
    unittest.main()
