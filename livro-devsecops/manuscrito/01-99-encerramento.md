## Encerramento do Módulo 01

### Resumo do módulo

DevSecOps foi apresentado como um sistema de trabalho que une velocidade, proteção e responsabilidade. A mentalidade de segurança transformou ameaças em cenários verificáveis. O ambiente local foi tratado como parte da cadeia. Git ofereceu rastreabilidade de conteúdo, e a plataforma acrescentou revisão e autorização. O pipeline automatizou verificações distintas. O SDLC reuniu essas práticas da concepção à retirada.

O fio condutor foi a autorização de pedidos. O requisito surgiu antes do código, orientou o teste negativo e definiu o alcance da evidência. Esse movimento é mais importante do que qualquer ferramenta isolada.

### Checklist de aprendizado

- Explico DevSecOps como cultura, processo, engenharia e governança.

- Diferencio antecipação de controles e aprendizagem em execução.

- Distingo ativo, ameaça, vulnerabilidade, risco e evidência.

- Identifico a origem confiável da identidade e a propriedade do objeto.

- Preparo um ambiente sem credenciais ou dados reais.

- Verifico integridade sem desabilitar TLS ou checksums.

- Reviso o staged antes do commit.

- Distingo metadados de autoria, assinatura, revisão e implantação.

- Entendo o alcance e os limites de CODEOWNERS.

- Diferencio CI, entrega contínua e implantação contínua.

- Reconheço falha, achado, execução ignorada e ausência de cobertura.

- Associo atividades do SDLC a responsáveis e evidências.

- Registro uma exceção com autoridade e expiração.

- Incluo recuperação e retirada no planejamento.

### Perguntas de revisão

1. Por que instalar um scanner não é suficiente para caracterizar DevSecOps?

2. Qual é a relação entre shift-left e observação em produção?

3. Como uma falha de autorização se transforma em um cenário de risco?

4. Por que a identidade usada pela autorização não deve vir de um campo livre da requisição?

5. Que limites existem na proteção oferecida por `.gitignore` e por um ambiente virtual?

6. O que a verificação de checksum demonstra e de qual canal ela depende?

7. Como diferenciar conteúdo registrado, autoria verificada e mudança revisada?

8. Por que CODEOWNERS pode ser insuficiente para exigir aprovação de duas equipes?

9. Que diferenças existem entre um job aprovado, ignorado e executado sem testes?

10. Qual é o escopo da conclusão no log que informou quatro commits sem segredos?

11. Como distinguir artefato, SBOM, assinatura e proveniência?

12. Que informações tornam uma exceção revisável e governável?

### Exercícios de fixação

### Exercício 1 — Caso de abuso

Descreva um cliente tentando consultar o pedido de outro. Identifique ativo, fronteira de confiança, fraqueza, impacto e controles. Escreva uma premissa que o laboratório ainda não verifica. Critério de correção: o controle deve usar uma identidade autenticada por um componente confiável, não uma identidade declarada livremente pelo solicitante.

### Exercício 2 — Diagnóstico local

Produza uma tabela de dispositivo, identidade, ferramentas e projeto. Para cada item, registre controle, evidência possível e lacuna. Não copie credenciais nem informações internas. Critério de correção: diferencie isolamento de dependências e contenção de execução maliciosa.

### Exercício 3 — Revisão de workflow

Revise o workflow do capítulo 1.5 e explique cada permissão, cada referência fixada e o efeito de `fetch-depth: 0`. Proponha uma condição que não deveria receber segredos. Critério de correção: discuta código não confiável e preserve o resultado de falha das verificações.

### Exercício 4 — Decisão operacional

O scanner ficou indisponível durante uma correção urgente. Escreva um registro de exceção que permita decisão humana fundamentada. Critério de correção: inclua alternativas, controles compensatórios, autoridade e prazo; não apenas altere o workflow para ignorar o erro.

### Exercício 5 — Evidência e conclusão

Escreva duas frases: uma conclusão sustentada pelo resultado do Gitleaks descrito no capítulo 1.5 e uma conclusão que ele não permite. Critério de correção: a primeira deve limitar o resultado ao intervalo e à configuração analisados; a segunda pode mostrar que a ausência de achados não comprova segurança completa.

### Mini projeto prático — Política de autorização de pedidos

### Cenário, objetivo e limites

O objetivo é implementar uma regra de consulta de pedidos e verificar sua integração ao fluxo de trabalho. Usaremos identificadores fictícios, sem banco, rede ou credenciais. A identidade recebida é uma premissa da função; autenticação e integração HTTP serão responsabilidades futuras.

O código não pretende validar todo formato possível de identificador nem modelar pedidos de produção. Seu contrato é claro: negar identidade ausente, objeto inexistente, proprietário vazio e propriedade divergente; retornar o pedido quando a identidade corresponder ao proprietário.

### Estrutura de arquivos

```
devsecops-livro-lab/
  .github/workflows/ci.yml
  .gitignore
  README.md
  instalar-gitleaks.sh
  pedidos.py
  tests/test_pedidos.py
```

Use o `.gitignore` e o instalador do capítulo 1.3 e o workflow do capítulo 1.5. A pasta `modulo-01/` do repositório do livro contém todos esses arquivos prontos. Se for digitar, crie a pasta de testes com `mkdir -p tests`.

### Implementação: pedidos.py

<!-- lab: modulo-01/pedidos.py -->
```
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class Pedido:
    identificador: str
    proprietario: str


class AcessoNegado(PermissionError):
    pass


def consultar_pedido(
    usuario: str | None,
    pedido_id: str,
    pedidos: Mapping[str, Pedido],
) -> Pedido:
    if not usuario:
        raise AcessoNegado("Recurso indisponivel")
    pedido = pedidos.get(pedido_id)
    if (
        pedido is None
        or not pedido.proprietario
        or pedido.proprietario != usuario
    ):
        raise AcessoNegado("Recurso indisponivel")
    return pedido
```

A função nega por padrão. O caminho de sucesso exige um objeto existente e a correspondência de proprietário. A mensagem genérica evita uma distinção explícita entre objeto inexistente e objeto alheio, mas não elimina todos os canais de inferência, como diferenças de tempo. Também não substitui limites de requisição ou monitoramento de abuso.

### Testes: tests/test_pedidos.py

<!-- lab: modulo-01/tests/test_pedidos.py -->
```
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
```

### Execução e resultado esperado

Na raiz do laboratório, com o ambiente virtual ativo, execute:

```
python -m unittest discover -s tests -v
```

O resultado esperado é `Ran 9 tests` e `OK`. Observe que um resumo com zero testes não valida o laboratório. Se houver erro de importação, confira o diretório de trabalho e os nomes dos arquivos antes de alterar o caminho de módulos.

Para confirmar que o teste negativo protege uma propriedade real, faça uma cópia temporária fora do checkout e remova apenas nela a comparação entre proprietário e usuário. Os testes de acesso alheio devem falhar. Descarte a cópia; não publique uma implementação enfraquecida para obter esse resultado.

### Rastreabilidade e varredura

Após revisão dos arquivos e testes, registre a mudança:

```
git add pedidos.py tests/test_pedidos.py .github/workflows/ci.yml
git diff --staged --check
git diff --staged
git commit -m "feat: verifica propriedade antes de consultar pedido"
"$HOME/.local/bin/gitleaks" git --redact --no-banner --log-opts=--all .
```

O scanner de histórico precisa de pelo menos um commit para avaliar mudanças. Arquivos não commitados não são automaticamente cobertos por esse comando. Para verificar também o conteúdo atual da pasta, sem depender do histórico, use:

```
"$HOME/.local/bin/gitleaks" dir --redact --no-banner .
```

Escopos diferentes podem produzir resultados diferentes. Um segredo removido do arquivo pode continuar no histórico. Um arquivo novo pode existir na pasta e ainda não fazer parte de nenhum commit. Ambas as verificações devem ter sua conclusão descrita pelo escopo correto.

### Entregáveis e critérios de aceitação

| Entregável | Critério de aceitação |
|---|---|
| README | Explica propósito, premissas, comandos e limites |
| Modelo de ameaças curto | Identifica consulta indevida e origem confiável da identidade |
| Política Python | Nega por padrão e valida propriedade |
| Testes | Nove testes executados; mutação relevante provoca falha |
| Histórico | Mudança e evidência associáveis a um commit |
| Scanner | Varredura concluída com escopo e versão registrados |
| CI remoto | Jobs executados no GitHub; não apenas YAML criado |
| Governança | Responsável, regra de integração e modelo de exceção |

: Tabela 1

O mini projeto termina localmente com código e verificações reproduzíveis. Sua conclusão remota exige observar os jobs no GitHub. Não forneça segredos reais para provar que um scanner detecta credenciais; use amostras sintéticas em ambiente temporário, com saída redigida e sem publicação.

### Respostas orientadoras

Para a pergunta 1, espere cultura, responsabilidade e verificação integrada, além de ferramentas. Para 2, prevenção antecipada e aprendizagem operacional devem se complementar. Para 3 e 4, conecte propriedade do objeto a uma identidade autenticada e ao impacto da exposição. Para 5 e 6, destaque limites de isolamento, rastreamento e confiança no canal.

Nas perguntas 7 e 8, diferencie mecanismos de conteúdo e mecanismos de aprovação. Em 9 e 10, verifique execução real e preserve o escopo da conclusão. Em 11, separe produto, inventário, identidade e processo. Em 12, exija autoridade, compensação e expiração. Respostas diferentes são aceitáveis quando sustentadas por contexto técnico e evidência.

### Glossário do Módulo 01

| Termo | Definição |
|---|---|
| ADR | Registro de uma decisão arquitetural, contexto e consequências |
| Artefato | Resultado identificável de uma construção ou empacotamento |
| Ativo | Elemento com valor para a organização ou seus usuários |
| Autenticação | Verificação de uma identidade segundo um mecanismo de confiança |
| Autorização | Decisão sobre uma ação de uma identidade em um recurso |
| CI | Integração contínua com feedback automatizado sobre mudanças |
| Controle | Medida destinada a modificar um cenário de risco |
| DAST | Avaliação dinâmica de uma aplicação em execução |
| DevOps | Práticas culturais e técnicas de integração entre desenvolvimento e operações |
| DevSecOps | Integração contínua de segurança ao sistema de entrega e operação |
| Evidência | Informação que sustenta uma conclusão com escopo definido |
| Gate | Condição necessária para avançar em um fluxo |
| Guardrail | Restrição ou caminho que favorece decisões seguras |
| IAM | Gerenciamento de identidades e acessos |
| MFA | Autenticação com fatores de categorias distintas |
| Pipeline | Sequência orquestrada de etapas automatizadas |
| Proveniência | Registro de origem e processo de produção de um artefato |
| Pull request | Proposta de integração com contexto, revisão e verificações |
| RACI | Modelo de execução, autoridade, consulta e informação |

: Tabela 2

| Termo | Definição |
|---|---|
| Risco residual | Risco que permanece após os controles considerados |
| SARIF | Formato padronizado de intercâmbio de resultados de análise estática |
| SAST | Análise estática de código ou de suas representações |
| SBOM | Inventário estruturado de componentes de software |
| SCA | Análise de composição e dependências de software |
| SDLC | Ciclo de vida do software, da concepção à retirada |
| Shift-left | Antecipação de feedback e controles |
| Shift-right | Validação e aprendizagem com o sistema em execução |
| STRIDE | Técnica de categorização de ameaças |
| Vulnerabilidade | Fraqueza que pode contribuir para dano |

### Referências técnicas para consulta e manutenção

As fontes abaixo permitem aprofundar e revisar os exemplos. Sua indicação não representa certificação de conformidade normativa. Versões de ferramentas e edições de documentos devem ser registradas quando usadas em projetos profissionais.

- Git, documentação dos comandos: https://git-scm.com/docs

- Python 3.12, ambientes virtuais: https://docs.python.org/3.12/library/venv.html

- Python 3.12, unittest: https://docs.python.org/3.12/library/unittest.html

- Gitleaks, código e documentação: https://github.com/gitleaks/gitleaks

- Gitleaks, release usado no laboratório: https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1

- GitHub Actions, documentação: https://docs.github.com/en/actions

- Action checkout, código: https://github.com/actions/checkout

- Action setup-python, código: https://github.com/actions/setup-python

- OWASP, modelagem de ameaças: https://owasp.org/www-community/Threat_Modeling

- OWASP, requisitos de verificação de aplicações: https://owasp.org/www-project-application-security-verification-standard/

- NIST SP 800-218, Secure Software Development Framework: https://doi.org/10.6028/NIST.SP.800-218

- SLSA, especificações de integridade da cadeia: https://slsa.dev/spec/

### Ponte para o Módulo 02

O primeiro módulo construiu uma cadeia de raciocínio e evidência: contexto, requisito, ambiente, mudança, teste e integração. O próximo examinará a infraestrutura que executa o software. Identidades, redes, configuração e estado ampliarão a discussão para serviços de nuvem, Terraform, contêineres e Kubernetes.

O princípio permanece: antes de aplicar uma ferramenta, identifique a decisão de segurança e a forma de verificá-la. O Módulo 02, a seguir, aplica esse raciocínio à infraestrutura e à nuvem.
