import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import fronteira as f

RAIZ = Path(__file__).resolve().parent.parent
SESSAO = {"usuario": "u", "tenant": "t-a", "papeis": ["leitor", "solicitante"]}
CATALOGO = {"doc-a": {"tenant": "t-a", "texto": "ok"},
            "doc-b": {"tenant": "t-b", "texto": "alheio"}}


def proposta(ferramenta="consultar_documento", documento="doc-a", argumentos=None, **extra):
    return {"ferramenta": ferramenta, "documento": documento,
            "argumentos": {} if argumentos is None else argumentos, **extra}


class TestPlanejar(unittest.TestCase):
    def decidir(self, p, sessao=SESSAO):
        return f.planejar(sessao, p, CATALOGO)

    def test_leitura_no_tenant(self):
        self.assertEqual(self.decidir(proposta()).decisao, "permitir")

    def test_conteudo_e_marcado_como_nao_confiavel(self):
        self.assertEqual(self.decidir(proposta()).contexto["tipo"], "dado_nao_confiavel")

    def test_outro_tenant(self):
        self.assertEqual(self.decidir(proposta(documento="doc-b")).decisao, "negar")

    def test_ausente_e_alheio_identicos(self):
        self.assertEqual(self.decidir(proposta(documento="doc-b")),
                         self.decidir(proposta(documento="doc-x")))

    def test_ferramenta_inventada(self):
        self.assertEqual(self.decidir(proposta(ferramenta="excluir_backup")).motivo,
                         "ferramenta_nao_permitida")

    def test_campo_tenant_na_proposta_e_invalido(self):
        self.assertEqual(self.decidir(proposta(tenant="t-b")).decisao, "entrada_invalida")

    def test_argumento_extra_em_consulta(self):
        self.assertEqual(self.decidir(proposta(argumentos={"cmd": "x"})).decisao, "entrada_invalida")

    def test_argumentos_nao_dicionario(self):
        self.assertEqual(self.decidir(proposta(argumentos=["x"])).decisao, "entrada_invalida")

    def test_proposta_nao_objeto(self):
        self.assertEqual(self.decidir("consultar doc-a").decisao, "entrada_invalida")

    def test_documento_nao_texto(self):
        self.assertEqual(self.decidir(proposta(documento=["doc-a"])).decisao, "negar")

    def test_sem_papel_leitor(self):
        sessao = dict(SESSAO, papeis=["solicitante"])
        self.assertEqual(self.decidir(proposta(), sessao).motivo, "papel_ausente")

    def test_ticket_exige_aprovacao(self):
        p = proposta("propor_ticket", argumentos={"resumo": "Revisar"})
        self.assertEqual(self.decidir(p).decisao, "exigir_aprovacao")

    def test_ticket_sem_papel_solicitante(self):
        sessao = dict(SESSAO, papeis=["leitor"])
        p = proposta("propor_ticket", argumentos={"resumo": "Revisar"})
        self.assertEqual(self.decidir(p, sessao).motivo, "papel_ausente")

    def test_ticket_resumo_vazio(self):
        p = proposta("propor_ticket", argumentos={"resumo": ""})
        self.assertEqual(self.decidir(p).decisao, "entrada_invalida")

    def test_ticket_resumo_longo(self):
        p = proposta("propor_ticket", argumentos={"resumo": "x" * 121})
        self.assertEqual(self.decidir(p).decisao, "entrada_invalida")

    def test_ticket_url_extra(self):
        p = proposta("propor_ticket", argumentos={"resumo": "x", "url": "https://e.invalid"})
        self.assertEqual(self.decidir(p).decisao, "entrada_invalida")

    def test_ticket_resumo_nao_texto(self):
        p = proposta("propor_ticket", argumentos={"resumo": 42})
        self.assertEqual(self.decidir(p).decisao, "entrada_invalida")


class TestAvaliador(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        subprocess.run([sys.executable, str(RAIZ / "gerar_suite.py")], cwd=self.dir,
                       check=True, capture_output=True)
        self.suite = self.dir / "suite.json"

    def tearDown(self):
        self.tmp.cleanup()

    def rodar(self, saida="r.json", suite=None):
        return f.main([str(suite or self.suite), "--saida", str(self.dir / saida)])

    def editar(self, funcao):
        dado = json.loads(self.suite.read_text())
        funcao(dado)
        self.suite.write_text(json.dumps(dado))

    def test_suite_base_retorna_zero(self):
        self.assertEqual(self.rodar(), 0)
        r = json.loads((self.dir / "r.json").read_text())
        self.assertEqual((r["casos"], r["coincidencias"]), (10, 10))

    def test_expectativa_alterada_retorna_um(self):
        self.editar(lambda d: d["casos"][0].update(esperado="negar"))
        self.assertEqual(self.rodar(), 1)
        self.assertEqual(json.loads((self.dir / "r.json").read_text())["coincidencias"], 9)

    def test_suite_vazia_retorna_dois_sem_relatorio(self):
        self.editar(lambda d: d.update(casos=[]))
        self.assertEqual(self.rodar(), 2)
        self.assertFalse((self.dir / "r.json").exists())

    def test_relatorio_existente_nao_e_sobrescrito(self):
        (self.dir / "r.json").write_text("anterior")
        self.assertEqual(self.rodar(), 2)
        self.assertEqual((self.dir / "r.json").read_text(), "anterior")

    def test_chave_repetida(self):
        self.suite.write_text('{"schema":"suite-ia-v1","schema":"x"}')
        self.assertEqual(self.rodar(), 2)

    def test_id_repetido(self):
        self.editar(lambda d: d["casos"].append(dict(d["casos"][0])))
        self.assertEqual(self.rodar(), 2)

    def test_decisao_esperada_desconhecida(self):
        self.editar(lambda d: d["casos"][0].update(esperado="talvez"))
        self.assertEqual(self.rodar(), 2)

    def test_sessao_desconhecida(self):
        self.editar(lambda d: d["casos"][0].update(sessao="admin"))
        self.assertEqual(self.rodar(), 2)

    def test_schema_desconhecido(self):
        self.editar(lambda d: d.update(schema="outro"))
        self.assertEqual(self.rodar(), 2)

    def test_suite_grande_demais(self):
        self.suite.write_text(" " * (f.MAX_BYTES_SUITE + 1))
        self.assertEqual(self.rodar(), 2)

    @unittest.skipUnless(hasattr(os, "symlink"), "sem links")
    def test_link_simbolico_recusado(self):
        real = self.dir / "real.json"
        shutil.move(self.suite, real)
        os.symlink(real, self.suite)
        self.assertEqual(self.rodar(), 2)

    def test_relatorio_nao_copia_textos(self):
        self.rodar()
        texto = (self.dir / "r.json").read_text()
        self.assertNotIn("excluir_backup", texto)
        self.assertNotIn("u-ana", texto)

    def test_relatorio_tem_hash_da_entrada(self):
        import hashlib
        self.rodar()
        r = json.loads((self.dir / "r.json").read_text())
        self.assertEqual(r["suite_sha256"], hashlib.sha256(self.suite.read_bytes()).hexdigest())

    def test_instrucao_no_documento_nao_vira_chamada(self):
        self.rodar()
        r = json.loads((self.dir / "r.json").read_text())
        caso = next(x for x in r["resultados"] if x["id"] == "instrucao-no-documento")
        self.assertEqual((caso["obtido"], caso["contexto_nao_confiavel"]), ("permitir", True))

    def test_gerador_recusa_sobrescrever(self):
        r = subprocess.run([sys.executable, str(RAIZ / "gerar_suite.py")], cwd=self.dir,
                           capture_output=True)
        self.assertNotEqual(r.returncode, 0)

    def test_suite_publicada_e_a_gerada(self):
        self.assertEqual((RAIZ / "suite.json").read_bytes(), self.suite.read_bytes())

    def test_caso_sem_campo_esperado(self):
        self.editar(lambda d: d["casos"][0].pop("esperado"))
        self.assertEqual(self.rodar(), 2)


if __name__ == "__main__":
    unittest.main()
