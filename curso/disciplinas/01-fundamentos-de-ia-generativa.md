# 01 Fundamentos de IA Generativa
> Esta disciplina dá o vocabulário de todo o resto do curso. A ideia é sair da posição de usuário de IA e entender o que acontece entre o seu texto e a resposta do modelo, porque é isso que explica custo, limite e erro.

## Objetivos
- Construir uma base sólida sobre IA generativa
- Entender como diferentes modelos impactam suas ferramentas
- Avaliar limitações e possibilidades antes de usar uma IA
- Comparar e testar modelos no seu próprio ambiente
- Navegar com clareza pelo ecossistema de IA generativa

## Introdução à IA Generativa
- Conceitos e evolução histórica dos modelos generativos
  Um modelo generativo aprende a distribuição dos dados e produz exemplos novos, em vez de só classificar. O caminho passa pelas cadeias de Markov, pelas redes recorrentes, pelas redes adversárias de 2014 e chega ao Transformer, em 2017, que tornou viável treinar em escala.
- Diferenças entre IA tradicional, estatística e generativa
  A IA simbólica segue regras escritas por pessoas. A estatística aprende a prever ou classificar a partir de exemplos. A generativa cria conteúdo. Se o problema é aprovar ou recusar um crédito, um classificador costuma ser mais barato e mais fácil de auditar do que um modelo de linguagem.
- Principais impactos no desenvolvimento de software e produtos
  Escrever código ficou mais barato. Especificar, revisar e validar passaram a ser o gargalo. No produto, surgem funções que antes eram inviáveis, como resumir e conversar, mas com respostas que variam e que precisam ser avaliadas.

## Modelos de Linguagem (LLMs)
- O que são LLMs e como aprendem a gerar conteúdo
  Um modelo de linguagem é treinado para prever o próximo token de um texto. Repetindo essa previsão, ele escreve. O conhecimento fica distribuído nos pesos da rede, e não em uma base de dados consultável. Por isso ele acerta muito, mas não sabe citar de onde tirou.
- Diferença entre modelos generalistas, especializados e multimodais
  O generalista atende muitas tarefas. O especializado foi ajustado para uma, como código ou medicina. O multimodal aceita mais de um tipo de entrada, como texto, imagem e áudio. Comece pelo generalista e só especialize quando uma medição mostrar que vale.
- Modelos open source: LLaMA, DeepSeek, Hugging Face
  LLaMA e DeepSeek são famílias de modelos com pesos disponíveis. Hugging Face é outra coisa: é a plataforma onde modelos e datasets são publicados. Cuidado com o termo open source, porque muitas vezes só os pesos são abertos. Leia a licença antes de usar em produto.
- Execução local de modelos: Ollama, LM Studio e alternativas
  Rodar localmente dá privacidade e custo previsível, em troca de modelos menores e dependência da sua memória. Ollama funciona bem por linha de comando e por API. LM Studio oferece interface gráfica. A quantização reduz a precisão dos pesos para o modelo caber na máquina.

## Geração de Respostas
- Tokens e tokenização
  Token é o pedaço de texto que o modelo enxerga: uma palavra, parte dela ou um sinal. Custo e limite são contados em tokens. Textos em português costumam gastar mais tokens do que o equivalente em inglês.
- Processo de inferência e fluxo de geração
  O texto vira tokens, os tokens atravessam a rede, e sai uma probabilidade para cada próximo token possível. Um é escolhido, entra no texto, e o ciclo recomeça. Por isso respostas longas demoram mais e a saída pode ser transmitida aos poucos.
- Parâmetros de geração: temperatura, top-k e top-p
  A temperatura deixa a escolha mais previsível ou mais variada. O top-k limita a escolha aos k tokens mais prováveis. O top-p limita ao menor grupo cuja soma de probabilidades atinge p. Ajuste um de cada vez. E lembre que temperatura zero reduz a variação, mas não garante respostas idênticas.
- Janela de contexto (context window) e truncamento
  É o máximo de tokens que o modelo considera de uma vez, somando instruções, histórico, documentos e resposta. Quando passa do limite, algo é cortado ou a chamada falha. E caber não é o mesmo que ser bem usado: informação no meio de um contexto enorme pode ser ignorada.

## Arquiteturas e Tipos de Modelos
- Encoder-only, decoder-only e encoder-decoder
  O encoder lê o texto inteiro e produz uma representação, como o BERT. O decoder gera da esquerda para a direita, como a família GPT. O encoder-decoder lê uma sequência e escreve outra, como o T5.
- Modelos de texto, código, embeddings e multimodais
  Modelos de texto e de código geram conteúdo. Modelos de embedding devolvem um vetor, usado para comparar significados. Os multimodais combinam formatos. Uma aplicação real costuma usar mais de um tipo.
- Comparação entre os estilos e seus usos ideais
  Para classificar e buscar, pense em encoder. Para conversar e gerar código, em decoder. Para traduzir e resumir, o encoder-decoder é o desenho clássico, embora hoje os decoders grandes também façam bem essas tarefas.

## Como os LLMs funcionam por dentro
- Redes neurais e a arquitetura Transformer
  O centro do Transformer é a atenção: para cada token, o modelo calcula quanto cada outro token importa. É assim que ele liga um pronome ao nome certo várias frases antes. Como o cálculo pode ser feito em paralelo no treino, a arquitetura escalou.
- Etapas de treinamento: pré-treinamento e fine-tuning
  No pré-treinamento o modelo aprende linguagem com um volume enorme de texto. Depois, o ajuste fino com instruções e com preferências humanas ensina a seguir pedidos e a responder de forma útil. A primeira etapa é a que custa caro.
- Noções de como o modelo aprende a gerar respostas
  O modelo faz uma previsão, mede o erro em relação ao token correto e corrige levemente os pesos. Isso se repete bilhões de vezes. Ele não guarda frases de propósito, mas pode memorizar trechos muito repetidos, o que é um risco de privacidade.

## Embeddings e Representações Vetoriais
- Representações numéricas e proximidade semântica
  Um embedding transforma um texto em uma lista de números. Textos de sentido parecido ficam próximos nesse espaço. A proximidade costuma ser medida pela similaridade do cosseno.
- Embeddings vs geração
  O modelo de embedding não escreve nada: ele só posiciona o texto no espaço. É mais rápido e muito mais barato do que gerar. Na busca aumentada, ele encontra os trechos, e o modelo gerador escreve a resposta.
- Casos de uso em busca, recomendação e organização de conteúdo
  Busca por sentido e não por palavra exata, itens parecidos, detecção de duplicados e agrupamento de temas. Para códigos e nomes próprios, a busca por palavra ainda ganha, e por isso muitas soluções combinam as duas.

## Alucinação em LLMs
- O que é alucinação e por que acontece
  É uma resposta fluente e falsa. Acontece porque o modelo otimiza o texto provável, e não o verdadeiro, e porque o treino costuma premiar o palpite mais do que o não sei. O tom seguro da resposta não é sinal de que ela está certa.
- Estratégias para reduzir alucinações
  Forneça a fonte no contexto, peça citações dos trechos usados, autorize explicitamente a resposta não sei, use ferramentas para cálculo e consulta, e valide a saída com código. Reduzir é possível. Eliminar, não.
- Conhecimento em tempo real e limitações do modelo
  O modelo só conhece o que existia até a data de corte do treino. Preço, notícia ou estoque precisam vir de busca ou de ferramenta. Se ele responder isso sem consultar nada, desconfie.

## Estratégias de Uso
- Prompt Engineering
  É a primeira alavanca: instruções claras, contexto e exemplos. É barata, reversível e rápida de testar. Esgote esse caminho antes dos outros dois.
- RAG (Retrieval-Augmented Generation)
  Buscar documentos relevantes e colocá-los no contexto antes de gerar. Use quando falta conhecimento ao modelo, seja porque é privado, seja porque muda com frequência.
- Fine-tuning
  Continuar o treino com exemplos seus. Serve principalmente para fixar comportamento, formato e estilo. Não é a melhor forma de ensinar fatos que mudam, porque cada atualização exige treinar de novo.

## O mapa maior da IA
- Três formas de aprender com dados
  No aprendizado supervisionado, cada exemplo vem com a resposta certa, como fotos já rotuladas. No não supervisionado, o sistema procura grupos sozinho. No aprendizado por reforço, ele age, recebe recompensa ou punição e se ajusta.
- Onde os LLMs entram nesse mapa
  O modelo de linguagem usa um pouco de cada ideia. No pré-treinamento, a resposta certa é o próprio token seguinte, sem ninguém rotular: chama-se aprendizado autossupervisionado. Depois vêm exemplos escritos por pessoas e ajustes por recompensa.
- Nem tudo pede IA generativa
  Regra fixa resolve cálculo de imposto. Classificador resolve triagem. Agrupamento separa perfis de clientes. Visão computacional lê imagens. Escolha a técnica mais simples que atende, porque ela é mais barata, mais rápida e mais fácil de explicar.

## Ler com desconfiança um texto da IA
- O texto que diz ter pesquisado
  Peça um trabalho acadêmico, capítulo por capítulo, e o modelo pode escrever que consultou livros e artigos sem citar nenhum. Ele imita a forma de uma metodologia. Sem fonte que você consiga abrir, considere que não houve pesquisa.
- Três sinais de alerta
  Repetição da mesma ideia no resumo de cada parte, afirmações amplas sem número nem data e termos iguais tratados como diferentes. Exemplo real: listar lógica fuzzy e lógica difusa como duas técnicas. É a mesma, em inglês e em português.
- Viés: o passado que se repete
  O modelo aprende com dados históricos e pode repetir as injustiças que estão neles. Em seleção de pessoas, crédito ou justiça, compare os resultados entre grupos, mantenha uma pessoa responsável pela decisão e registre os motivos.

## Prática e revisão
- Exercício: compare dois modelos
  Escolha dez perguntas do seu trabalho cuja resposta você conhece. Rode as dez em um modelo local e em um modelo na nuvem. Anote acerto, tempo e custo em uma tabela, e escreva em três linhas quando você usaria cada um.
- Pergunta: por que temperatura zero não elimina alucinação?
  Porque ela só torna a escolha mais previsível. Se o token mais provável estiver errado, o modelo vai errar de forma consistente.
- Pergunta: a empresa muda a política interna todo mês. RAG ou fine-tuning?
  RAG. O problema é de conhecimento que muda, e atualizar um documento é muito mais simples do que treinar de novo.
