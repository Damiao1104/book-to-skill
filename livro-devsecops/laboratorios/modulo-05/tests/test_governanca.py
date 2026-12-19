import hashlib
import json
import os
import shutil
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

import dados_demo
import governanca as g

ARGS = dict(servico="pedidos", inicio="2026-10-01T00:00:00Z",
            fim="2026-10-08T00:00:00Z", avaliado_em="2026-10-22T12:00:00Z")


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.dados = self.dir / "dados"
        dados_demo.gerar(self.dados)

    def tearDown(self):
        self.tmp.cleanup()

    def rodar(self, nome="saida", **kw):
        return g.executar(self.dados, self.dir / nome, **{**ARGS, **kw})

    def relatorio(self, nome="saida"):
        return json.loads((self.dir / nome / "relatorio.json").read_text())

    def estado(self, change_id, nome="saida"):
        return next(i for i in self.relatorio(nome)["itens"] if i["change_id"] == change_id)

    def editar_evidencia(self, change_id, **campos):
        caminho = self.dados / "evidencias" / f"{change_id}.json"
        dado = json.loads(caminho.read_text())
        dado.update(campos)
        conteudo = json.dumps(dado, indent=2, sort_keys=True) + "\n"
        caminho.write_text(conteudo)
        manifesto = json.loads((self.dados / "manifesto.json").read_text())
        for item in manifesto["evidencias"]:
            if item["change_id"] == change_id:
                item["sha256"] = hashlib.sha256(conteudo.encode()).hexdigest()
        (self.dados / "manifesto.json").write_text(json.dumps(manifesto))

    def editar(self, nome, funcao):
        caminho = self.dados / nome
        dado = json.loads(caminho.read_text())
        funcao(dado)
        caminho.write_text(json.dumps(dado))


class TestCenarioBase(Base):
    def test_retorno_um_com_pendencias(self):
        self.assertEqual(self.rodar(), 1)

    def test_contagem(self):
        self.rodar()
        r = self.relatorio()
        self.assertEqual((r["populacao_declarada"], r["no_escopo"], r["avaliaveis"]), (6, 5, 3))
        self.assertEqual(r["contagem"], {"atende": 1, "desvio": 2, "inconclusivo": 2})

    def test_m06_fora_do_escopo(self):
        self.rodar()
        self.assertEqual(self.relatorio()["fora_do_escopo"], ["M06"])

    def test_m01_atende(self):
        self.rodar()
        self.assertEqual(self.estado("M01")["estado"], "atende")

    def test_m02_autoaprovacao_com_excecao_expirada(self):
        self.rodar()
        i = self.estado("M02")
        self.assertEqual((i["estado"], i["motivo"]), ("desvio", "autoaprovacao"))
        self.assertTrue(i["excecao"]["valida_no_evento"])
        self.assertFalse(i["excecao"]["vigente_na_avaliacao"])

    def test_m03_ordem_temporal_com_excecao_vigente(self):
        self.rodar()
        i = self.estado("M03")
        self.assertEqual((i["estado"], i["motivo"]), ("desvio", "ordem_temporal"))
        self.assertTrue(i["excecao"]["vigente_na_avaliacao"])

    def test_m04_ausencia(self):
        self.rodar()
        self.assertEqual(self.estado("M04")["motivo"], "ausencia_de_evidencia")

    def test_m05_vinculo(self):
        self.rodar()
        self.assertEqual(self.estado("M05")["motivo"], "vinculo_divergente")

    def test_excecao_nao_muda_o_estado(self):
        self.rodar()
        self.assertEqual(self.estado("M03")["estado"], "desvio")

    def test_proporcao_usa_avaliaveis(self):
        self.rodar()
        self.assertAlmostEqual(self.relatorio()["proporcao_atende_entre_avaliaveis"], 1 / 3)


class TestCriterios(Base):
    def test_check_falho_e_desvio(self):
        self.editar_evidencia("M01", checks={"testes": "failure", "segredos": "success"})
        self.rodar()
        self.assertEqual(self.estado("M01")["motivo"], "check_falho_ou_ignorado")

    def test_check_ignorado_e_desvio(self):
        self.editar_evidencia("M01", checks={"testes": "skipped", "segredos": "success"})
        self.rodar()
        self.assertEqual(self.estado("M01")["estado"], "desvio")

    def test_checks_vazios_sao_inconclusivos(self):
        self.editar_evidencia("M01", checks={})
        self.rodar()
        self.assertEqual(self.estado("M01")["motivo"], "checks_ausentes")

    def test_aprovacao_no_mesmo_instante_e_desvio(self):
        self.editar_evidencia("M01", aprovado_em="2026-10-02T15:00:00Z")
        self.rodar()
        self.assertEqual(self.estado("M01")["motivo"], "ordem_temporal")

    def test_coleta_anterior_a_implantacao(self):
        self.editar_evidencia("M01", coletado_em="2026-10-01T00:00:00Z")
        self.rodar()
        self.assertEqual(self.estado("M01")["motivo"], "coleta_anterior_a_implantacao")

    def test_servico_divergente_e_vinculo(self):
        self.editar_evidencia("M01", servico="outro")
        self.rodar()
        self.assertEqual(self.estado("M01")["motivo"], "vinculo_divergente")

    def test_escopo_vazio_retorna_um(self):
        self.assertEqual(self.rodar(servico="inexistente"), 1)
        self.assertIsNone(self.relatorio()["proporcao_atende_entre_avaliaveis"])

    def test_tudo_atendido_retorna_zero(self):
        self.assertEqual(self.rodar(inicio="2026-10-02T00:00:00Z", fim="2026-10-03T00:00:00Z"), 0)

    def test_excecao_de_outro_desvio_nao_se_aplica(self):
        self.editar("excecoes.json", lambda d: d["excecoes"][1].update(desvio="autoaprovacao"))
        self.rodar()
        self.assertNotIn("excecao", self.estado("M03"))


class TestIntegridadeECaminhos(Base):
    def falha(self, **kw):
        with self.assertRaises(g.FalhaExecucao):
            self.rodar(**kw)
        self.assertFalse((self.dir / "saida").exists())

    def test_bytes_alterados_retornam_dois(self):
        with (self.dados / "evidencias" / "M01.json").open("a") as f:
            f.write(" ")
        self.assertEqual(g.main([str(self.dados), "--saida", str(self.dir / "s"),
                                 "--servico", "pedidos", "--inicio", ARGS["inicio"],
                                 "--fim", ARGS["fim"], "--avaliado-em", ARGS["avaliado_em"]]), 2)
        self.assertFalse((self.dir / "s").exists())

    def test_arquivo_do_manifesto_ausente(self):
        (self.dados / "evidencias" / "M06.json").unlink()
        self.falha()

    def test_caminho_absoluto_recusado(self):
        self.editar("manifesto.json", lambda d: d["evidencias"][0].update(caminho="/etc/passwd"))
        self.falha()

    def test_travessia_recusada(self):
        self.editar("manifesto.json", lambda d: d["evidencias"][0].update(caminho="../fora.json"))
        self.falha()

    def test_barra_invertida_recusada(self):
        self.editar("manifesto.json", lambda d: d["evidencias"][0].update(caminho="evidencias\\M01.json"))
        self.falha()

    @unittest.skipUnless(hasattr(os, "symlink"), "sem suporte a links")
    def test_link_simbolico_recusado(self):
        alvo = self.dados / "evidencias" / "M01.json"
        shutil.move(alvo, self.dir / "real.json")
        os.symlink(self.dir / "real.json", alvo)
        self.falha()

    def test_change_id_duplicado(self):
        self.editar("populacao.json", lambda d: d["mudancas"].append(dict(d["mudancas"][0])))
        self.falha()

    def test_schema_desconhecido(self):
        self.editar("populacao.json", lambda d: d.update(schema="outro"))
        self.falha()

    def test_campo_extra_recusado(self):
        self.editar("populacao.json", lambda d: d["mudancas"][0].update(extra=1))
        self.falha()

    def test_data_sem_fuso(self):
        self.editar("populacao.json", lambda d: d["mudancas"][0].update(implantado_em="2026-10-02T15:00:00"))
        self.falha()

    def test_saida_existente_recusada(self):
        (self.dir / "saida").mkdir()
        with self.assertRaises(g.FalhaExecucao):
            self.rodar()


class TestSaidas(Base):
    def test_manifesto_de_saida(self):
        self.rodar()
        pasta = self.dir / "saida"
        manifesto = json.loads((pasta / "concluido.json").read_text())
        for nome, esperado in manifesto.items():
            self.assertEqual(hashlib.sha256((pasta / nome).read_bytes()).hexdigest(), esperado)

    def test_painel_tem_cinco_linhas(self):
        self.rodar()
        self.assertEqual((self.dir / "saida" / "painel.html").read_text().count("<tr data-e="), 5)

    def test_gerador_recusa_sobrescrever(self):
        with self.assertRaises(FileExistsError):
            dados_demo.gerar(self.dados)

    def test_instante_converte_para_utc(self):
        self.assertEqual(g.instante("2026-10-01T00:00:00-03:00"),
                         datetime(2026, 10, 1, 3, tzinfo=timezone.utc))


if __name__ == "__main__":
    unittest.main()
