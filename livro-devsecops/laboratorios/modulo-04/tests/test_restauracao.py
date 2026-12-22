import sqlite3
import tempfile
import unittest
from pathlib import Path

from restauracao import PEDIDOS, copiar, ensaiar_restauracao, ler


class TestRestauracao(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_ensaio_aprovado(self):
        r = ensaiar_restauracao(self.dir / "e1")
        self.assertTrue(r.aprovado)
        self.assertEqual(r.integridade, "ok")

    def test_nao_reaproveita_diretorio(self):
        (self.dir / "usado").mkdir()
        with self.assertRaises(FileExistsError):
            ensaiar_restauracao(self.dir / "usado")

    def test_registros_restaurados(self):
        ensaiar_restauracao(self.dir / "e2")
        self.assertEqual(ler(self.dir / "e2" / "restaurado.sqlite3"), PEDIDOS)

    def test_backup_ausente_falha(self):
        with self.assertRaises(sqlite3.OperationalError):
            copiar(self.dir / "nao-existe" / "x.sqlite3", self.dir / "destino.sqlite3")

    def test_copia_corrompida_e_detectada(self):
        ensaiar_restauracao(self.dir / "e3")
        corrompida = self.dir / "e3" / "backup.sqlite3"
        dados = bytearray(corrompida.read_bytes())
        dados[100:4096] = b"\x00" * (4096 - 100)
        corrompida.write_bytes(bytes(dados))
        with self.assertRaises(sqlite3.DatabaseError):
            ler(corrompida)


if __name__ == "__main__":
    unittest.main()
