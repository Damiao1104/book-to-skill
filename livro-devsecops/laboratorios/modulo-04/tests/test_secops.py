import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

import secops

RAIZ = Path(__file__).resolve().parent.parent
INICIO = datetime(2026, 10, 22, 10, 0, tzinfo=timezone.utc)
FIM = datetime(2026, 10, 22, 10, 20, tzinfo=timezone.utc)


def evento(n, hora, kind="authentication_failure", subject="conta-x", ip="192.0.2.1"):
    return {"event_id": f"t-{n:03d}", "timestamp": f"2026-10-22T{hora}Z",
            "service": "svc", "kind": kind, "subject": subject, "source_ip": ip}


def linha(obj):
    return json.dumps(obj).encode()


class TestNormalizacao(unittest.TestCase):
    def test_evento_valido(self):
        e = secops.normalizar(linha(evento(1, "10:00:00")))
        self.assertEqual(e["timestamp"], "2026-10-22T10:00:00Z")

    def test_fuso_e_convertido_para_utc(self):
        bruto = dict(evento(1, "10:00:00"), timestamp="2026-10-22T07:00:00-03:00")
        self.assertEqual(secops.normalizar(linha(bruto))["timestamp"], "2026-10-22T10:00:00Z")

    def test_timestamp_sem_fuso_e_rejeitado(self):
        bruto = dict(evento(1, "10:00:00"), timestamp="2026-10-22T10:00:00")
        with self.assertRaisesRegex(secops.Rejeicao, "sem fuso"):
            secops.normalizar(linha(bruto))

    def test_json_invalido(self):
        with self.assertRaisesRegex(secops.Rejeicao, "JSON invalido"):
            secops.normalizar(b'{"event_id":')

    def test_chave_repetida(self):
        with self.assertRaisesRegex(secops.Rejeicao, "chave repetida"):
            secops.normalizar(b'{"event_id":"a","event_id":"b"}')

    def test_campo_desconhecido(self):
        with self.assertRaisesRegex(secops.Rejeicao, "campo desconhecido"):
            secops.normalizar(linha(dict(evento(1, "10:00:00"), extra=1)))

    def test_campo_ausente(self):
        bruto = evento(1, "10:00:00")
        del bruto["subject"]
        with self.assertRaisesRegex(secops.Rejeicao, "campo ausente"):
            secops.normalizar(linha(bruto))

    def test_ip_invalido(self):
        with self.assertRaisesRegex(secops.Rejeicao, "source_ip"):
            secops.normalizar(linha(evento(1, "10:00:00", ip="999.1.1.1")))

    def test_fracao_de_segundo_e_preservada(self):
        bruto = dict(evento(1, "10:00:00"), timestamp="2026-10-22T10:00:00.250Z")
        self.assertEqual(secops.normalizar(linha(bruto))["timestamp"], "2026-10-22T10:00:00.250000Z")

    def test_ipv6_e_normalizado(self):
        e = secops.normalizar(linha(evento(1, "10:00:00", ip="2001:DB8:0:0::1")))
        self.assertEqual(e["source_ip"], "2001:db8::1")

    def test_kind_desconhecido(self):
        with self.assertRaisesRegex(secops.Rejeicao, "kind"):
            secops.normalizar(linha(evento(1, "10:00:00", kind="login")))

    def test_identificador_fora_do_formato(self):
        with self.assertRaisesRegex(secops.Rejeicao, "subject"):
            secops.normalizar(linha(evento(1, "10:00:00", subject="<script>")))

    def test_objeto_esperado(self):
        with self.assertRaisesRegex(secops.Rejeicao, "objeto"):
            secops.normalizar(b"[1, 2]")


class TestLeitura(unittest.TestCase):
    def test_linha_longa_e_descartada_sem_perder_a_seguinte(self):
        conteudo = b"x" * (secops.MAX_BYTES_LINHA * 3) + b"\n" + linha(evento(1, "10:00:00")) + b"\n"
        resultado = list(secops.ler_linhas(io.BytesIO(conteudo)))
        self.assertEqual(resultado[0], (1, None))
        self.assertEqual(json.loads(resultado[1][1])["event_id"], "t-001")

    def test_limite_de_linhas(self):
        original = secops.MAX_LINHAS
        secops.MAX_LINHAS = 3
        try:
            with self.assertRaises(secops.Rejeicao):
                list(secops.ler_linhas(io.BytesIO(b"a\n" * 4)))
        finally:
            secops.MAX_LINHAS = original


class TestDeteccao(unittest.TestCase):
    def falhas(self, horas, **kw):
        return [evento(i, h, **kw) for i, h in enumerate(horas, start=1)]

    def test_cinco_falhas_em_300s_geram_candidato(self):
        ev = self.falhas(["10:00:00", "10:01:00", "10:02:00", "10:03:00", "10:04:00"])
        self.assertEqual(len(secops.detectar(ev)), 1)

    def test_quatro_falhas_nao_geram(self):
        ev = self.falhas(["10:00:00", "10:01:00", "10:02:00", "10:03:00"])
        self.assertEqual(secops.detectar(ev), [])

    def test_falha_no_limite_esquerdo_nao_participa(self):
        ev = self.falhas(["10:00:00", "10:05:00"])
        self.assertEqual(secops.detectar(ev, limiar=2), [])

    def test_falha_um_segundo_dentro_participa(self):
        ev = self.falhas(["10:00:01", "10:05:00"])
        self.assertEqual(len(secops.detectar(ev, limiar=2)), 1)

    def test_sucesso_dentro_da_janela_gera_p1(self):
        ev = self.falhas(["10:00:00", "10:01:00"]) + [evento(9, "10:01:30", "authentication_success")]
        self.assertEqual(secops.detectar(ev, limiar=2)[0]["priority"], "P1")

    def test_sucesso_no_limite_superior_nao_participa(self):
        ev = self.falhas(["10:00:00", "10:01:00"]) + [evento(9, "10:06:00", "authentication_success")]
        c = secops.detectar(ev, limiar=2)[0]
        self.assertEqual((c["priority"], c["success_id"]), ("P2", None))

    def test_sucesso_no_instante_do_gatilho_nao_participa(self):
        ev = self.falhas(["10:00:00", "10:01:00"]) + [evento(9, "10:01:00", "authentication_success")]
        self.assertEqual(secops.detectar(ev, limiar=2)[0]["priority"], "P2")

    def test_chaves_diferentes_nao_se_somam(self):
        ev = self.falhas(["10:00:00", "10:01:00"], ip="192.0.2.1")
        ev += [evento(8, "10:02:00", ip="192.0.2.2")]
        self.assertEqual(secops.detectar(ev, limiar=3), [])

    def test_sem_novo_candidato_durante_300s(self):
        ev = self.falhas(["10:00:00", "10:00:10", "10:00:20", "10:00:30"])
        self.assertEqual(len(secops.detectar(ev, limiar=2)), 1)

    def test_novo_candidato_apos_300s(self):
        ev = self.falhas(["10:00:00", "10:00:10", "10:05:10", "10:05:20"])
        self.assertEqual(len(secops.detectar(ev, limiar=2)), 2)

    def test_janela_de_sucesso_incompleta_e_sinalizada(self):
        ev = self.falhas(["10:18:00", "10:19:00"])
        c = secops.detectar(ev, limiar=2, fim=FIM)[0]
        self.assertFalse(c["success_window_complete"])

    def test_ordem_usa_instante_e_nao_texto(self):
        ev = self.falhas(["10:00:00"])
        ev.append(dict(evento(9, "10:00:00", "authentication_success"),
                       timestamp="2026-10-22T10:00:00.500000Z"))
        ev.insert(1, dict(evento(8, "10:00:00"), timestamp="2026-10-22T10:00:00.250000Z"))
        caminho = Path(tempfile.mkdtemp()) / "e.jsonl"
        caminho.write_text("".join(json.dumps(e) + "\n" for e in reversed(ev)))
        lista, _, _ = secops.carregar(caminho)
        self.assertEqual([e["event_id"] for e in lista], ["t-001", "t-008", "t-009"])
        self.assertEqual(secops.detectar(lista, limiar=2)[0]["priority"], "P1")

    def test_identificador_e_deterministico(self):
        ev = self.falhas(["10:00:00", "10:01:00"])
        self.assertEqual(secops.detectar(ev, limiar=2), secops.detectar(ev, limiar=2))


class TestReplay(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        subprocess.run([sys.executable, str(RAIZ / "gerar-eventos.py")],
                       cwd=self.dir, check=True, capture_output=True)
        self.entrada = self.dir / "eventos-ficticios.jsonl"

    def tearDown(self):
        self.tmp.cleanup()

    def test_numeros_documentados(self):
        m = secops.executar(self.entrada, self.dir / "base", INICIO, FIM)
        esperado = {"linhas": 19, "eventos_unicos": 14, "eventos_no_recorte": 13,
                    "fora_do_periodo": 1, "duplicatas": 1, "rejeicoes": 4,
                    "candidatos": 2, "p1": 1, "p2": 1}
        self.assertEqual({k: m[k] for k in esperado}, esperado)

    def test_limiar_seis_remove_os_candidatos(self):
        m = secops.executar(self.entrada, self.dir / "l6", INICIO, FIM, limiar=6)
        self.assertEqual(m["candidatos"], 0)

    def test_rejeicoes_nao_copiam_conteudo(self):
        secops.executar(self.entrada, self.dir / "base", INICIO, FIM)
        texto = (self.dir / "base" / "rejeicoes.json").read_text()
        self.assertNotIn("nao-registrar", texto)
        self.assertNotIn("999.1.1.1", texto)

    def test_manifesto_corresponde_as_saidas(self):
        secops.executar(self.entrada, self.dir / "base", INICIO, FIM)
        pasta = self.dir / "base"
        manifesto = json.loads((pasta / "concluido.json").read_text())
        self.assertEqual(sorted(manifesto), sorted(secops.SAIDAS))
        for nome, esperado in manifesto.items():
            self.assertEqual(hashlib.sha256((pasta / nome).read_bytes()).hexdigest(), esperado)

    def test_recusa_sobrescrever_pasta(self):
        (self.dir / "existente").mkdir()
        with self.assertRaises(SystemExit):
            secops.executar(self.entrada, self.dir / "existente", INICIO, FIM)

    def test_periodo_invertido_e_recusado(self):
        with self.assertRaises(SystemExit):
            secops.executar(self.entrada, self.dir / "x", FIM, INICIO)

    def test_painel_escapa_conteudo(self):
        secops.executar(self.entrada, self.dir / "base", INICIO, FIM)
        painel = (self.dir / "base" / "painel.html").read_text()
        self.assertIn("conta-a", painel)
        self.assertIn("default-src 'none'", painel)

    def test_saida_tem_permissao_restrita(self):
        secops.executar(self.entrada, self.dir / "base", INICIO, FIM)
        self.assertEqual((self.dir / "base").stat().st_mode & 0o777, 0o700)

    def test_gerador_e_reprodutivel(self):
        primeiro = self.entrada.read_bytes()
        subprocess.run([sys.executable, str(RAIZ / "gerar-eventos.py")],
                       cwd=self.dir, check=True, capture_output=True)
        self.assertEqual(self.entrada.read_bytes(), primeiro)


if __name__ == "__main__":
    unittest.main()
