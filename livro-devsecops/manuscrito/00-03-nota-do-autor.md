# Nota do autor

Escrevi este livro para responder a uma pergunta que me acompanha desde que passei a trabalhar nas duas pontas do problema: como demonstrar que uma entrega de software é defensável, sem reduzir segurança a uma lista de ferramentas instaladas. Daí vem o princípio que organiza a obra inteira — **evidência tem escopo**. Um scanner sem achados não demonstra ausência de segredos; um teste aprovado valida uma condição, não um sistema; um hash confere bytes, não origem.

Três decisões de método sustentam essa escolha, e prefiro declará-las antes que o leitor comece.

**Primeira: cada conclusão carrega seu limite.** Quase toda tabela do livro tem uma coluna que diz o que o mecanismo *não* demonstra. Não é excesso de cautela: é a diferença entre saber usar uma ferramenta e saber interpretar o que ela provou. Ao final de cada módulo registro o que executei, com qual versão, e também o que falhou ou não cheguei a executar.

**Segunda: o laboratório é pequeno de propósito.** Um serviço fictício de pedidos atravessa os seis primeiros módulos, começando como uma política de autorização de poucas linhas e reaparecendo como API, como alvo de telemetria, como objeto de auditoria e como recurso protegido por uma fronteira determinística diante de um assistente de IA. Laboratórios pequenos permitem inspecionar cada decisão; não constituem uma plataforma pronta para produção, e digo isso em cada capítulo em que o risco de confusão existe.

Terceira: não inventar validação. O Módulo 06 não executa um LLM; o Módulo 07 registra uma avaliação com modelo real, delimitada na página seguinte.

O Módulo 06 valida uma fronteira determinística. O Módulo 07 registra trinta execuções com llama3.2:3b em 26 de outubro de 2026. Essa execução não foi refeita na revisão 1.1. A extensão Kubernetes do Módulo 02 tem registro posterior em cluster dedicado. Comandos não exercitados continuam identificados como referência de fluxo.

O leitor encontrará resultados registrados no original, verificações executadas nesta revisão e roteiros propostos. Os capítulos novos ampliam autenticação, políticas como código, triagem, ASVS, recuperação, maturidade e MCP. O Apêndice B consolida a situação; o Apêndice C identifica os materiais e as limitações de reprodução.

**Créditos e nota editorial**

DevSecOps em Profundidade. Da entrega segura à governança de sistemas e inteligência artificial. Autoria: Damião dos Santos — graduado em Análise e Desenvolvimento de Sistemas pela UCB, engenheiro de software e pós-graduado em Segurança da Informação. Primeira edição, revisão técnica e editorial 1.1.

Esta revisão 1.1 reúne sete módulos, 41 capítulos principais e um caderno complementar com 17 capítulos, além de quatro apêndices. Preserva capa, autoria, exemplos e recursos visuais da edição recebida. Acrescenta sete capítulos, extensões operacionais e materiais reproduzíveis. O texto corrido mantém o projeto gráfico do original; código, tabelas e referências recebem tratamento próprio. As convenções de apresentação adotadas não constituem declaração de conformidade integral com normas ABNT. A revisão técnica e editorial tem data de referência de 30 de outubro de 2026.

Os cenários e as limitações de validação permanecem descritos no texto. Resultados de laboratório não equivalem a certificação, parecer jurídico ou comprovação de segurança de produção. Confirme versões, licenças, requisitos e referências antes de usar exemplos em ambientes profissionais.

Esta edição não declara editora comercial, ISBN ou ficha catalográfica. Esses elementos não foram fornecidos para a obra.
