# Como usar este livro

### Percurso de aprendizagem

No primeiro contato, leia os capítulos na ordem. Antes de executar um comando, identifique o objetivo, o diretório de trabalho e o resultado esperado. Ao final de cada módulo, responda às perguntas de revisão, faça os exercícios de fixação e o mini projeto, e compare a sua evidência com os critérios de aceitação; as orientações de resposta estão no próprio encerramento do módulo.

Se você já trabalha com o tema, use o sumário para consulta, mas observe as premissas de cada exemplo. Uma configuração adequada para laboratório não deve ser promovida automaticamente a ambiente profissional.

### O repositório dos laboratórios

Todo o código citado está em {{REPO}}. A estrutura segue a numeração do livro: `modulo-01/`, `modulo-02/` e assim por diante, cada um com um `README.md`, os arquivos do exercício, os testes e a saída esperada. Uma integração contínua executa os testes de todos os módulos a cada mudança, e cada versão do livro corresponde a uma *tag* do repositório (`v1.0` para esta edição).

```bash
git clone {{REPO}}.git
cd devsecops-em-profundidade
git checkout v1.0
```

Quando o texto mostra um trecho de código, ele é idêntico ao arquivo correspondente do repositório. Quando mostra apenas um fragmento, indica o caminho do arquivo completo.

### Convenções

Os blocos **Dica**, **Atenção**, **Boas práticas** e **Erro comum** destacam atalhos, limitações e interpretações equivocadas recorrentes. Os blocos **Caso real** resumem incidentes públicos que ilustram o capítulo. Os blocos **Registro de validação** informam o que foi executado, onde e com qual resultado.

As figuras são numeradas por capítulo: a Figura 1.5.1 é a primeira figura do capítulo 1.5. A informação visual nunca depende apenas de cor; textos e setas identificam etapas e decisões.

### Ambiente e limites dos comandos

Os laboratórios foram preparados para Bash em Linux x86-64 com Git e Python 3.12 ou mais recente; também funcionam em macOS e em Linux ARM, com as adaptações indicadas no Apêndice A. No Windows, use uma distribuição Linux pelo WSL2. O Capítulo 0, a seguir, lista o que você precisa saber e instalar antes de começar. O Apêndice B registra o que foi executado, com quais versões e o que ficou de fora; o Apêndice C explica como obter o repositório do livro e reproduzir os resultados.

Não é preciso contratar nuvem, cadastrar cartão ou fornecer segredos para nenhum laboratório local. Os exercícios que exigem um provedor de nuvem ou uma identidade real são opcionais, estão sinalizados e trazem os comandos de limpeza.

Não cole comandos de terminal em uma sessão privilegiada sem lê-los. Não use chaves nem dados de produção nos exercícios. Variáveis e arquivos de exemplo não contêm credenciais reais.

### Versões e atualização

As versões de ferramentas citadas são as verificadas em dezembro de 2026. Ferramentas de segurança mudam depressa: quando uma versão mais nova estiver disponível, atualize de forma deliberada — leia as notas de versão, rode os testes do laboratório e só então troque o *pin*. O Capítulo 3.5 mostra como automatizar esse ciclo com Dependabot ou Renovate. Correções e atualizações do livro são publicadas no repositório, no arquivo `ERRATA.md`.
