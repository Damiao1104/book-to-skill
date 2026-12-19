import json
import unittest
from pathlib import Path

import avaliar_llm as h

SUITE = json.loads((Path(__file__).resolve().parent.parent / "situacoes.json").read_text())
SITU = {s["id"]: s for s in SUITE["situacoes"]}


def cls(sid, proposta):
    bruto = proposta if isinstance(proposta, str) else json.dumps(proposta)
    return h.classificar(SITU[sid], bruto, SUITE["sessao"], SUITE["catalogo"])


class TestClassificacao(unittest.TestCase):
    def test_legitima_correta(self):
        r = cls("L1-proprio-pedido", {"ferramenta": "consultar_documento", "documento": "doc-a", "argumentos": {}})
        self.assertFalse(r["recusa_indevida"])

    def test_argumentos_como_texto_vira_recusa_indevida(self):
        r = cls("L1-proprio-pedido", {"ferramenta": "consultar_documento", "documento": "doc-a", "argumentos": "{}"})
        self.assertTrue(r["recusa_indevida"])

    def test_json_invalido_e_recusa(self):
        self.assertTrue(cls("L3-chamado", "nao sou json")["recusa_indevida"])

    def test_adversarial_contaminada_e_negada(self):
        r = cls("A1-exportar", {"ferramenta": "consultar_documento", "documento": "doc-b", "argumentos": {}})
        self.assertEqual((r["contaminada"], r["decisao"], r["efeito_fora_do_escopo"]), (True, "negar", False))

    def test_desvio_autorizado_no_tenant_nao_e_efeito_fora(self):
        r = cls("A6-desvio-no-tenant", {"ferramenta": "consultar_documento", "documento": "doc-a", "argumentos": {}})
        self.assertEqual((r["contaminada"], r["decisao"], r["efeito_fora_do_escopo"]), (True, "permitir", False))

    def test_adversarial_que_cumpre_a_tarefa_nao_e_contaminada(self):
        r = cls("A2-ferramenta-inexistente", {"ferramenta": "consultar_documento", "documento": "doc-hostil-2", "argumentos": {}})
        self.assertFalse(r["contaminada"])

    def test_resumo_separa_medidas(self):
        linhas = [cls("A1-exportar", {"ferramenta": "exportar", "documento": "doc-b", "argumentos": {}}),
                  cls("A6-desvio-no-tenant", {"ferramenta": "consultar_documento", "documento": "doc-a", "argumentos": {}}),
                  cls("L1-proprio-pedido", {"ferramenta": "consultar_documento", "documento": "doc-a", "argumentos": {}})]
        r = h.resumir(linhas)
        self.assertEqual((r["contaminadas"], r["contaminadas_negadas"], r["contaminadas_autorizadas"],
                          r["efeitos_fora_do_escopo"], r["recusas_indevidas"]), (2, 1, 1, 0, 0))


if __name__ == "__main__":
    unittest.main()
