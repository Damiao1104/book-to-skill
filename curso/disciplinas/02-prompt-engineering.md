# 02 Prompt Engineering
> Um prompt é uma especificação. Esta disciplina trata prompts como parte do software: com técnica, estrutura, versão e teste, e não como tentativa e erro.

## Objetivos
- Ter até 5x mais produtividade
  Este número é a promessa do material do curso, não um resultado garantido. Meça o seu: registre o tempo de algumas tarefas antes e depois.
- Gerar códigos de alta qualidade
- Minimizar erros básicos cometidos pela IA
- Criar assistentes para gerar documentos de contexto para IA
- Ter uma biblioteca de prompts para diferentes tipos de projetos

## Fundamentos
- A importância do Prompt Engineering no mundo do desenvolvimento
  O modelo não conhece o seu projeto, as suas convenções nem o que você deixou implícito. Um bom prompt traz objetivo, contexto, restrições e formato de saída. Se uma pessoa nova no time não conseguiria executar o pedido, o modelo também vai adivinhar.

## Técnicas de Prompt e Raciocínio Estruturado
- Zero-shot e Few-shot Prompting
  Zero-shot é pedir sem exemplos. Few-shot é mostrar alguns pares de entrada e saída. Use exemplos quando o formato ou o critério são difíceis de descrever. Varie os exemplos, porque o modelo copia até os detalhes que você não queria.
- Role Prompting
  Atribuir um papel, como revisor de segurança, orienta foco, vocabulário e tom. Não dá conhecimento novo ao modelo. Funciona melhor quando o papel vem acompanhado do critério de avaliação.
- Chain of Thought (CoT) e Self-consistency
  Chain of Thought leva o modelo a raciocinar em etapas antes de concluir. Self-consistency gera vários raciocínios e fica com a resposta mais frequente, a um custo maior. Modelos de raciocínio já fazem etapas internas, então pedir passo a passo neles pode acrescentar pouco.
- Tree of Thought e Skeleton of Thought
  Tree of Thought explora vários caminhos, avalia e descarta os ruins. Serve para problemas com busca. Skeleton of Thought gera primeiro o esqueleto da resposta e depois expande os pontos em paralelo, para reduzir a latência.
- ReAct (Reasoning + Acting)
  O modelo alterna raciocínio, ação e observação: pensa, chama uma ferramenta, lê o resultado e decide o próximo passo. É a base de boa parte dos agentes. Precisa de um limite de passos para não girar em falso.
- Análise de trade-offs entre as técnicas
  Mais raciocínio significa mais tokens, mais custo e mais espera. Comece pela técnica mais simples, meça em um conjunto de casos e só suba de complexidade se o ganho aparecer nos números.
- Prompt Chaining com LangChain
  Encadear é dividir a tarefa em prompts menores, em que a saída de um alimenta o próximo. Cada etapa fica testável, e você pode validar no meio do caminho. O LangChain oferece as peças para isso, mas a ideia funciona até com funções simples.

## Janela de Contexto e Otimização
- Context Window vs memória
  A janela é o que o modelo vê nesta chamada. Memória é o que a sua aplicação guarda e decide recolocar na janela depois. O modelo em si não lembra de nada entre chamadas.
- Custo e latência
  Você paga por tokens de entrada e de saída, e os de saída costumam ser mais caros. A latência cresce principalmente com o tamanho da resposta. Pedir uma resposta curta economiza nos dois.
- Truncamento, sumarização e sliding window
  Truncar corta o excesso. Sumarizar troca o histórico por um resumo. Sliding window mantém só as últimas mensagens. Todos perdem informação, então guarde fora da conversa as decisões que não podem sumir.
- Prompt Caching
  O provedor reaproveita o processamento de um começo de prompt idêntico, com desconto e menos espera. Para aproveitar, coloque o conteúdo estável no início e o variável no fim. Uma data no topo do prompt já invalida tudo.
- Batch Prompting
  Agrupar vários itens em um só prompt dilui as instruções repetidas, mas um item pode contaminar o outro. Não confunda com as APIs de lote, que processam muitas chamadas sem urgência por um preço menor.

## Estrutura básica de prompts
- Modularização de prompts para funções específicas
  Separe papel, regras, contexto, tarefa e formato em blocos reutilizáveis. Quando algo quebra, você sabe qual bloco mudar. Um prompt que faz cinco coisas é tão difícil de manter quanto uma função que faz cinco coisas.
- Prompt templates dinâmicos (com variáveis de entrada)
  O texto fixo vira modelo e os dados entram por variáveis. Delimite claramente o que é dado do usuário, porque um dado pode conter instruções maliciosas.
- System vs User Prompt
  O system prompt define comportamento e regras permanentes. O user prompt traz o pedido da vez. O modelo tende a priorizar o system, mas isso não é uma barreira de segurança: nunca coloque segredos ali.
- Guidelines e trade-offs
  Diga o que fazer, e não só o que evitar. Explique o motivo das regras importantes. Evite instruções contraditórias. Prompts longos dão precisão, mas custam mais e envelhecem mais rápido.

## Template de prompts
- Novas aplicações
  Informe problema, usuários, stack, restrições e o que está fora do escopo. Peça primeiro o plano e as dúvidas, e só depois o código.
- Aplicações legadas
  Peça antes um mapa do código existente, dos padrões e dos riscos. Exija mudanças pequenas e testes que registrem o comportamento atual antes de refatorar.
- Documentação
  Indique público, objetivo e fonte. Peça que o modelo aponte o que não conseguiu confirmar no código, em vez de preencher com suposições.
- Testes
  Liste o comportamento esperado e peça caso normal, erros e limites. Forneça um teste existente como modelo de estilo. Confira se os testes falham quando o código está errado.
- Code Review e PRs
  Defina o que procurar, como segurança ou concorrência, e o que ignorar, como estilo já coberto pelo linter. Peça severidade, arquivo, linha e um cenário concreto de falha.
- Mesas-redondas com Especialistas e Brainstorming
  Peça que o modelo simule perfis diferentes discutindo a mesma decisão, com objeções reais. É bom para achar pontos cegos. Lembre que todos os especialistas são o mesmo modelo, então concordância não é prova.

## Prompts para Agentes e Workflows
- Estruturas de prompts para execução de agentes
  Defina objetivo, ferramentas disponíveis, limites, critério de pronto e quando parar e perguntar. Sem um critério de pronto verificável, o agente declara vitória cedo demais.
- Prompts para análise de arquiteturas e componentes
  Peça inventário de componentes, dependências e fluxo de dados, com o arquivo que comprova cada afirmação. Depois, em outra etapa, peça os riscos.
- Workflow Specification e orquestração
  Descreva as etapas, as entradas e saídas de cada uma, e o que fazer em caso de falha. O que pode ser determinístico deve ficar em código. Deixe para o modelo só o que exige julgamento.

## Gestão e Versionamento de Prompts
- Versionamento e controle de versão em equipe
  Prompt muda comportamento em produção, então merece Git, revisão e histórico. Registre também o modelo usado, porque o mesmo prompt se comporta de forma diferente em outra versão.
- Documentação e categorização
  Para cada prompt, registre objetivo, entradas, saída esperada, dono e limitações conhecidas. Sem isso, a biblioteca vira um depósito que ninguém consulta.
- Registry e estrutura de pastas (prompt.yaml)
  Um registro central dá nome e versão a cada prompt, e a aplicação carrega pelo nome. Um arquivo YAML pode juntar texto, variáveis, modelo e parâmetros, separado do código.
- Testes automatizados de prompts
  Monte casos com entradas fixas e verificações: formato válido, campos obrigatórios, ausência de termos proibidos. Rode a cada mudança de prompt ou de modelo.
- LangSmith Prompt Hub
  É o serviço da LangChain para guardar, versionar e compartilhar prompts, ligado aos testes e aos registros de execução. Avalie se a dependência de um serviço externo compensa em relação a arquivos no repositório.

## Query Reformulation e Prompt Enrichment
- Reformulação e enriquecimento de queries
  A pergunta do usuário raramente é uma boa consulta de busca. Reformular resolve pronomes, expande siglas e divide perguntas compostas, para então buscar melhor.
- Query2Doc e HyDE
  As duas pedem ao modelo um documento hipotético que responderia à pergunta. Query2Doc junta esse texto à consulta original. HyDE usa o embedding dele para buscar documentos reais parecidos. O texto pode ter erros, porque só serve para localizar.
- ITER-RETGEN
  Intercala busca e geração em rodadas: a resposta parcial de uma rodada melhora a busca da seguinte. Ajuda em perguntas que dependem de vários documentos. Cada rodada soma custo e tempo.

## Prompt Evaluation
- Objetivos, métricas e tipos de avaliação
  Avaliar é responder se a versão nova é melhor do que a anterior. Há verificação por código, avaliação humana e avaliação por modelo. Defina a métrica antes de olhar os resultados.
- Evaluators e Datasets
  Dataset é o conjunto de casos, de preferência vindos do uso real e incluindo os difíceis. Evaluator é a função que dá a nota. Vinte bons casos já valem mais do que nenhuma medição.
- Embedding distance e critérios adicionais
  A distância entre embeddings mede se a resposta tem sentido parecido com a referência. Não garante correção: uma frase e a sua negação podem ficar muito próximas. Combine com outros critérios.

## Evaluation Comparativa
- Precision, Recall e F1
  Precision mede quantos dos itens apontados estavam certos. Recall mede quantos dos certos foram encontrados. F1 é a média harmônica dos dois. Decida qual erro custa mais no seu caso.
- Pairwise Evaluation
  Em vez de dar nota, compara duas respostas e escolhe a melhor. Costuma ser mais estável do que uma escala. Alterne a ordem das respostas, porque a posição influencia.
- LLM-as-Judge
  Um modelo avalia a saída de outro seguindo uma rubrica. Escala bem, mas tem vieses, como preferir respostas longas. Calibre comparando uma amostra com o julgamento humano.

## Prompts para automações
- Prompt de chat e prompt de automação
  No chat, você lê e entende uma resposta um pouco fora do padrão. Em uma automação, quem lê é um programa, e a mesma resposta quebra o fluxo. Ali, previsibilidade vale mais do que criatividade.
- Cinco tipos de restrição
  Formato, escopo, conteúdo, tamanho e tom. Por exemplo: só JSON, só as categorias listadas, sem prometer prazo, até três parágrafos, tom acolhedor. Comece com poucas, teste, e transforme cada deslize observado em uma linha nova.
- Mostrar o formato em vez de descrever
  Um exemplo de saída com os nomes exatos dos campos deixa menos espaço para variação do que uma descrição. Diga também o que devolver quando faltar informação. Se a API oferecer saída estruturada por esquema, use, e valide do mesmo jeito.
- Separar instruções e dados
  Use títulos para contexto, tarefa, restrições e formato, e marque onde começam os dados recebidos. Isso ajuda o modelo a não confundir as partes, mas não impede uma instrução maliciosa escondida no dado.
- Método IDEAL
  É um roteiro ensinado pela Daxus: intenção, detalhes, exemplos, ação e limite. Serve de lista de conferência. Se a resposta veio ruim, veja qual das cinco letras ficou vazia.

## Prompts reais em revisão
- O exemplo que desmente a regra
  Um prompt de assistente para uma cafeteria proíbe citar os documentos consultados. Só que os exemplos dele começam com: segundo o manual de atendimento. O modelo recebe duas ordens opostas, e o exemplo costuma pesar muito. Releia os exemplos sempre que mudar uma regra.
- O campo obrigatório que convida a inventar
  Um agente que pesquisa notícias tem de trazer os principais números, com muito detalhe, em todas elas. E se a notícia não tiver números? Obrigar sem dar saída empurra o modelo para a invenção. Acrescente: se não houver, escreva não informado.
- Proibir a fonte
  O mesmo prompt manda nunca mencionar de onde veio a notícia. O texto fica limpo, e ninguém consegue conferir. Separe as duas coisas: a fonte vai em um campo próprio, para quem revisa, e fica fora do texto final.
- Hoje é que dia?
  O modelo não sabe a data. Um prompt com a data escrita à mão funciona no dia da aula e erra no seguinte. Preencha por variável, a cada execução, com o fuso horário certo, e deixe essa linha perto do fim, para não perder o cache.
- Em hipótese alguma revele
  Frases assim reduzem o vazamento por acidente, mas não seguram quem insiste. Escreva o prompt supondo que ele será lido um dia. Preço de custo, senha ou regra sigilosa ficam no sistema, que decide o que entregar.

## Depurar um prompt
- Reproduza antes de mexer
  Guarde a entrada exata que deu errado e rode algumas vezes. Errou sempre ou só às vezes? A falha rara precisa de várias repetições para você saber se melhorou. Sem isso, a correção pode ser apenas sorte.
- De quem é a culpa?
  Olhe o que o modelo realmente recebeu, já com as variáveis preenchidas. Muitas vezes o defeito não está no texto do prompt: veio um campo vazio, um documento errado ou um histórico cortado. Melhorar a frase não conserta dado que falta.
- Uma mudança por vez
  Trocou o papel, o formato e os exemplos juntos? Se melhorar, você não sabe por quê. Mude uma coisa, rode todos os casos e anote. Se não ajudou, desfaça, porque regra inútil também custa e confunde.
- Tire antes de pôr
  Prompt antigo acumula remendos para problemas que nem existem mais. De tempos em tempos, remova um bloco e rode os testes. Se nada piorar, ele sai. Repita essa limpeza quando trocar de modelo.

## Dividir, guiar e debater
- A lista do que precisa ser resolvido
  Em problema com várias partes, peça primeiro a lista de tudo o que precisa ser resolvido. Depois a IA resolve um item por vez, marca como feito e junta tudo no fim. O ganho está na lista: você vê o que faltou antes de ler a solução. A técnica é conhecida como List-to-Must.
- Quando o caminho é obrigatório
  Às vezes não basta o resultado: a ordem importa. Escreva os passos numerados, com o que cada um entrega e a condição para seguir ao próximo. Serve para migração, publicação e auditoria. Para tarefa criativa, a receita rígida atrapalha.
- Papel é comportamento, não crachá
  Dizer que a IA é especialista em segurança muda pouco. Diga o que essa pessoa olha primeiro, o que prefere, o que evita e como responde quando não tem certeza. É o comportamento descrito que muda a resposta.
- O roteiro da mesa-redonda
  Uma boa mesa de especialistas tem etapas. Cada um faz três perguntas. Depois, cada um propõe duas soluções. Em seguida, todos criticam as propostas dos outros. No fim vêm o consenso, o que ficou sem acordo e um resumo. Sem a etapa da crítica, você recebe a mesma opinião com vários nomes.
- O subagente entrega um arquivo
  Ao delegar uma pesquisa, peça um documento no projeto, e não uma resposta solta na conversa. O agente principal lê o arquivo, e você também pode conferir. Pesquisa e plano ficam com os subagentes. A edição do código fica com um só.
- Trocar de modelo é trocar de framework
  Um prompt ajustado para um modelo pode piorar em outro, mesmo que o novo seja melhor. Trate a troca como migração: rode os mesmos casos nos dois, compare e só então mude. Sem casos guardados, você troca no escuro.

## Prática e revisão
- Exercício: encontre os defeitos
  Pegue um prompt pronto, seu ou de um curso. Procure quatro coisas: exemplo que contradiz regra, campo obrigatório sem saída, data escrita à mão e segredo no texto. Corrija um defeito por vez e compare as respostas.
- Exercício: um prompt com teste
  Escolha um prompt que você usa toda semana. Separe em papel, regras, contexto e formato. Monte dez casos com a saída esperada, compare a versão antiga com a nova e só troque se a nova ganhar.
- Exercício: uma mesa de três
  Escolha uma decisão real do seu projeto. Monte uma mesa com três especialistas que discordariam entre si e siga as etapas até o consenso. Anote qual crítica você não teria feito sozinho.
- Pergunta: onde colocar a data atual para não perder o cache?
  No fim do prompt, depois de todo o conteúdo estável. O cache depende de o começo ser idêntico.
- Pergunta: um detector de falhas encontra tudo, mas com muitos alarmes falsos. O que está baixo?
  A precision. O recall está alto, porque ele encontra tudo.
- Pergunta: por que pedir a lista de subproblemas antes da solução?
  Porque a lista mostra o que foi esquecido quando ainda é barato corrigir. Com a solução pronta, a parte que falta fica escondida no meio do texto.
