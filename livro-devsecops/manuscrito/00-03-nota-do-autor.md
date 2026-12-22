# Nota do autor

Escrevi este livro para responder a uma pergunta que me acompanha desde que passei a trabalhar nas duas pontas do problema: como demonstrar que uma entrega de software é defensável, sem reduzir segurança a uma lista de ferramentas instaladas? Daí vem o princípio que organiza a obra inteira — **evidência tem escopo**. Um scanner sem achados não demonstra ausência de segredos; um teste aprovado valida uma condição, não um sistema; um hash confere bytes, não origem.

Três decisões de método sustentam essa escolha, e prefiro declará-las antes que você comece.

**Primeira: cada conclusão carrega seu limite.** Muitas tabelas do livro têm uma coluna que diz o que o mecanismo *não* demonstra. Não é excesso de cautela: é a diferença entre saber usar uma ferramenta e saber interpretar o que ela provou. Ao final de cada módulo há um registro de validação com o que foi executado, em qual ambiente e com qual versão — inclusive o que falhou na primeira tentativa e como foi resolvido.

**Segunda: o laboratório é pequeno de propósito.** Um serviço fictício de pedidos atravessa o livro inteiro. Ele começa como uma política de autorização de poucas linhas e reaparece como API, como alvo de telemetria, como objeto de auditoria e como recurso protegido diante de um assistente de IA. Laboratórios pequenos permitem inspecionar cada decisão; não constituem uma plataforma pronta para produção, e digo isso sempre que o risco de confusão existe.

**Terceira: não inventar validação.** Quando um procedimento depende de algo que um laboratório local não oferece — uma identidade OIDC real, um provedor de nuvem, um log de transparência público —, o livro apresenta o roteiro completo e os critérios de aceitação, e diz claramente que aquele passo é seu para executar. Nenhum resultado aparece no texto sem ter sido observado.

Todo o código dos laboratórios está no repositório do livro ({{REPO}}), organizado por capítulo e com integração contínua. Você não precisa digitar nada a partir das páginas: clone, leia, execute e compare o que observou com o que o livro registra.

Damião dos Santos
