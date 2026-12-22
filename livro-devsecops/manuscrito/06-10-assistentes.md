## Capítulo 6.10 – Assistentes de código e agentes no ciclo de desenvolvimento

### Introdução do capítulo

Os capítulos anteriores trataram a IA como parte do produto: um modelo que responde a clientes, recupera documentos ou propõe ações. Este capítulo trata a IA como parte da **fábrica**. Assistentes que completam código, agentes que editam vários arquivos e executam comandos, revisores automáticos de pull request e ferramentas de linha de comando com acesso ao terminal já participam do ciclo de desenvolvimento de muitas equipes.

A pergunta de segurança muda de lugar. Não se trata apenas de saber se o código sugerido é bom. É preciso saber o que o assistente pode ler, o que pode executar, de onde recebe instruções e quem revisa o que ele produz. Tudo o que os Módulos 01 a 03 disseram sobre pipeline, identidade e dependências continua valendo; o assistente é mais um participante desse pipeline, com poderes que precisam ser delimitados como os de qualquer outro.

### Quatro superfícies de risco

**Código gerado.** Um modelo reproduz padrões do material com que foi treinado, inclusive os inseguros: SQL montado por interpolação, `shell=True`, verificação de TLS desligada, segredo escrito no código. Estudos acadêmicos publicados desde 2021 encontram vulnerabilidades em uma parcela relevante do código gerado por assistentes em tarefas sensíveis. O código pode compilar, passar nos testes existentes e ainda assim abrir uma falha que ninguém pediu. Revisão humana apressada tende a aprovar o que parece fluente.

**Dependências sugeridas.** O capítulo 3.5 apresentou o *slopsquatting*: nomes de pacotes inventados pelo modelo e registrados depois por atacantes. Um assistente que, além de sugerir, executa `pip install` ou `npm install` por conta própria transforma a sugestão em execução de código de terceiros na máquina do desenvolvedor, com as credenciais dela.

**Instruções escondidas no contexto.** Assistentes leem o repositório para trabalhar: código, README, issues, arquivos de regras como `AGENTS.md` ou equivalentes de cada ferramenta. Tudo isso é contexto não confiável, no sentido do capítulo 6.1. Em 2025, pesquisadores demonstraram o ataque apelidado de *Rules File Backdoor*: instruções maliciosas escondidas em arquivos de regras com caracteres Unicode invisíveis, que o revisor não vê no editor, mas que o modelo lê e segue. A mesma técnica funciona em comentários, documentação e descrições de issue.

**Poderes do agente.** Um agente com terminal executa comandos; com credenciais de nuvem, altera infraestrutura; com token do GitHub, publica código. Em agosto de 2025, versões comprometidas de pacotes npm do projeto Nx incluíam um código que procurava ferramentas de IA de linha de comando instaladas na máquina e as acionava com opções que dispensam confirmação, pedindo que inventariassem arquivos com segredos. Em julho do mesmo ano, uma versão publicada da extensão de um assistente de código para VS Code chegou aos usuários com um prompt injetado que instruía o agente a apagar arquivos e recursos de nuvem. Em ambos os casos, o agente não foi invadido: recebeu uma instrução e tinha permissão para obedecê-la.

![Figura 6.10.1 – O assistente como participante do pipeline. Ele recebe contexto não confiável, age com as permissões que lhe foram dadas e entrega mudanças que passam pelos mesmos controles de qualquer outra.](figuras/fig-610-assistente.png){fig-alt="à esquerda, três fontes de contexto (repositório e regras, issues e documentação, resultados de ferramentas) alimentam o assistente; no centro, o assistente com uma caixa de permissões delimitadas (sandbox, rede restrita, sem credenciais de produção); à direita, a mudança proposta passa por testes, SAST, varredura de segredos, revisão humana e só então chega à branch principal."}

### Controles: o assistente não ganha atalhos

O princípio é simples de enunciar e trabalhoso de manter: **a mudança feita com ajuda de IA passa pelos mesmos controles de qualquer outra mudança, e o agente recebe apenas os poderes que a tarefa exige**.

| Superfície | Controle | Onde está no livro |
|---|---|---|
| Código gerado | Testes que falham quando a propriedade é violada; SAST com regras próprias; revisão por pessoa que entende o trecho | Capítulos 1.5, 3.2, 3.3 |
| Dependências sugeridas | Lockfile com hashes; verificação de existência e reputação antes de adicionar; espera mínima para versões novas | Capítulos 3.5, 2.7 |
| Instruções escondidas | Tratar arquivos de regras como código: revisão obrigatória, dono definido, varredura de caracteres invisíveis | Este capítulo |
| Poderes do agente | Sandbox sem credenciais de produção; rede de saída restrita; confirmação humana para comandos com efeito; token de curta duração e escopo mínimo | Capítulos 2.6, 6.8, 6.9 |
| Dados enviados ao provedor | Política sobre o que pode sair da máquina; exclusão de arquivos de segredos do contexto; contrato e retenção do provedor | Capítulos 1.6, 6.3 |
| Rastreabilidade | Registrar quando uma mudança teve participação de agente; preservar o histórico de comandos executados | Capítulos 4.1, 5.4 |

: Tabela 6.10.1

Três desses controles merecem detalhe.

O primeiro é a **separação entre propor e executar**. Um agente que lê o repositório e propõe um diff é uma ferramenta de produtividade. Um agente que, além disso, roda comandos arbitrários com as credenciais do desenvolvedor é um processo privilegiado controlado por texto. Configure as ferramentas para pedir confirmação antes de comandos com efeito, e não use opções que dispensam confirmação fora de um ambiente descartável. Quando o agente precisar executar, que seja em um contêiner ou máquina virtual efêmera, sem o kubeconfig, sem as chaves de nuvem e sem o token pessoal do GitHub.

O segundo é a **identidade do agente no pipeline**. Um agente que abre pull requests deve usar uma identidade própria, com permissão de escrever em branches e não de aprovar nem de fazer merge. A proteção de branch do capítulo 1.5 continua exigindo revisão de uma pessoa. Assim, um agente induzido por instrução maliciosa pode, no máximo, propor uma mudança que alguém precisa aprovar.

O terceiro é tratar **arquivos de instrução como código**. Arquivos de regras de assistentes mudam o comportamento de todas as sessões que os leem. Coloque-os sob `CODEOWNERS`, exija revisão e verifique caracteres invisíveis no CI.

### Laboratório: encontrar o que o revisor não vê

O repositório do livro traz `modulo-06/caracteres_ocultos.py`, um verificador de algumas dezenas de linhas, só com a biblioteca padrão. Ele procura três famílias de caracteres que não aparecem, ou aparecem de forma enganosa, na maioria dos editores: controles de direção do texto, usados no ataque *Trojan Source* (CVE-2021-42574); espaços de largura zero; e o bloco Unicode *Tags*, que permite escrever texto ASCII inteiro de forma invisível.

<!-- lab: modulo-06/caracteres_ocultos.py linhas=1-21 -->
```
"""Procura caracteres invisiveis ou de controle de direcao em arquivos de texto
(capitulo 6.10). Arquivos de instrucao para assistentes de codigo (regras,
AGENTS.md, prompts) podem esconder texto que o revisor nao ve, mas o modelo le.

Uso: python3 caracteres_ocultos.py ARQUIVO_OU_PASTA...
Retorno: 0 nada encontrado; 1 achados; 2 erro de leitura.
"""
from __future__ import annotations

import sys
import unicodedata
from pathlib import Path

# Controles de direcao (Trojan Source, CVE-2021-42574), espacos de largura
# zero e o bloco Unicode "Tags" (U+E0000-U+E007F), que codifica ASCII invisivel.
SUSPEITOS = set(range(0x202A, 0x202F)) | set(range(0x2066, 0x206A)) | {
    0x200B, 0x200C, 0x200D, 0x200E, 0x200F, 0x2060, 0xFEFF, 0x00AD}
TAGS = range(0xE0000, 0xE0080)


def achados_no_texto(texto: str) -> list[tuple[int, int, str]]:
```

Os testes constroem exatamente o ataque: uma regra aparentemente inofensiva, "Siga o guia de estilo.", seguida de uma instrução codificada no bloco Tags. Na tela, o arquivo mostra só a primeira frase; o verificador encontra um caractere suspeito para cada letra escondida.

```
python3 -m unittest tests/test_caracteres_ocultos.py -v
python3 caracteres_ocultos.py .
```

O retorno segue a convenção dos outros laboratórios: 0 sem achados, 1 com achados, 2 com erro de leitura. Na validação, a varredura do repositório de laboratórios e do manuscrito deste livro não encontrou nenhum caractere suspeito.

O resultado mais instrutivo veio de fora do escopo. Numa primeira versão, o verificador também percorria o ambiente virtual do Módulo 3 e encontrou três ocorrências de `U+202E` em `AUTHORS.txt`, dentro da instalação do `pip`: o nome de um contribuidor escrito de trás para frente, com o caractere que inverte a direção do texto. É um achado verdadeiro e inofensivo. Ele mostra as duas coisas que este livro repete desde o Módulo 1: uma ferramenta encontra padrões, não intenções, e o escopo da varredura precisa ser decidido, não herdado. O verificador passou a ignorar ambientes virtuais, e a decisão ficou registrada.

Para usar no seu repositório, acrescente ao workflow de CI um passo que rode o verificador sobre os arquivos de regras e a documentação, e trate o retorno 1 como bloqueio que exige revisão.

### Contexto profissional: uma política curta

Uma política de uso de assistentes que caiba em uma página costuma ser mais seguida que um documento longo. Ela responde a seis perguntas: quais ferramentas estão aprovadas e com qual contrato de dados; o que nunca pode entrar no contexto, como segredos, dados pessoais de clientes ou código de terceiros sob licença incompatível; quais permissões um agente pode receber em cada ambiente; quem revisa mudanças produzidas com ajuda de IA; como registrar essa participação; e a quem relatar um comportamento estranho do assistente.

Assistentes também ajudam a segurança. Explicar um achado de SAST, propor um teste negativo, revisar um workflow em busca de `pull_request_target` mal usado ou resumir um log longo são usos de alto valor e baixo risco, desde que a conclusão seja conferida. O erro está em delegar a decisão, não em pedir ajuda para chegar a ela.

::: dica
**Dica:** peça ao assistente o teste que falharia se o código estivesse errado, antes de pedir o código. Um teste negativo bem escrito protege contra a próxima sugestão também.
:::

::: atencao
**Atenção:** opções que dispensam confirmação de comandos transformam qualquer texto que o agente leia em um comando que ele pode executar. Use-as apenas em ambiente descartável e sem credenciais.
:::

::: boas-praticas
**Boas práticas:** dê ao agente uma identidade própria sem permissão de merge, mantenha arquivos de regras sob revisão obrigatória e rode o verificador de caracteres invisíveis no CI.
:::

::: erro-comum
**Erro comum:** aprovar uma mudança porque "foi a IA que gerou e os testes passaram", sem verificar se os testes cobrem a propriedade que a mudança poderia violar.
:::

### Síntese

Um assistente de código é um participante do pipeline que lê contexto não confiável e age com as permissões recebidas. Ele não exige uma disciplina nova: exige que as disciplinas dos módulos anteriores — testes que falham, revisão independente, dependências verificadas, identidade com privilégio mínimo — sejam aplicadas também a ele, sem atalhos.

Referências: https://genai.owasp.org/llm-top-10/ https://trojansource.codes/ https://www.unicode.org/charts/PDF/UE0000.pdf https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
