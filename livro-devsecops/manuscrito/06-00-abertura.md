# MÓDULO 06 – Segurança de IA e Ameaças Emergentes

### Abertura do módulo

Uma equipe que já protege código, infraestrutura e identidade pode introduzir um novo caminho de risco ao conectar um modelo de linguagem a dados internos e ferramentas. O modelo deixa de apenas completar texto: passa a influenciar consultas, preparar mudanças e orientar decisões. A pergunta de segurança precisa acompanhar esse deslocamento de autoridade.

Inteligência artificial, ou IA, não designa uma arquitetura única. Um classificador de imagens, um modelo de linguagem e um agente que chama ferramentas possuem superfícies diferentes. Este módulo distingue os componentes antes de discutir controles. Segurança de IA integra os fundamentos dos módulos anteriores e acrescenta atenção a dados de treinamento, comportamento probabilístico, contexto recuperado e avaliação contínua.

O diferencial estratégico está em conectar três planos: segurança do sistema que executa IA, segurança do comportamento e dos dados do modelo, e governança do uso. Uma organização precisa saber o que está sendo implantado, em que decisões participa e quem responde quando o resultado está errado ou uma ação precisa ser interrompida.

### Visão geral e objetivos de aprendizagem

Os seis capítulos percorrem modelos de linguagem, ataques adversários, pipelines de aprendizado de máquina, dados e modelos como ativos, governança e ameaças emergentes. Ao final, o leitor deverá:

- Identificar fronteiras entre instruções, documentos, identidades e ações.

- Diferenciar injeção de prompt, alucinação, vazamento e autorização indevida.

- Projetar recuperação de documentos com isolamento e controle de acesso.

- Distinguir ataques de evasão, envenenamento, inferência de participação e extração.

- Preservar rastreabilidade de dados, modelos, índices e avaliações.

- Definir condições para ferramentas e aprovação humana.

- Relacionar NIST AI RMF, ISO/IEC 42001 e obrigações legais ao contexto de uso.

- Avaliar resultados com denominadores, limitações e critérios de interrupção.

### Importância no mercado e competências

Assistentes de desenvolvimento, pesquisa interna, atendimento e operações conectam capacidade de geração a ambientes profissionais. O benefício depende de acesso adequado, qualidade das fontes e limites de decisão. Uma resposta convincente pode acelerar trabalho e também esconder uma inferência sem evidência.

A competência profissional não é conhecer uma lista de prompts. É traduzir um caso de uso em arquitetura, permissões, testes e responsabilidades. Desenvolvedores, profissionais de segurança, especialistas de dados, produto e responsáveis pelo processo precisam avaliar juntos os efeitos possíveis.

### Premissas e laboratório

O laboratório usa Python 3.12, dados fictícios e nenhuma dependência externa. Não chama um LLM, não acessa a rede e não executa ferramentas. Ele exercita uma fronteira determinística de autorização: propostas não confiáveis são comparadas a uma sessão e a um catálogo considerados confiáveis no contrato local.

Uma leitura autorizada devolve texto marcado como dado não confiável; uma proposta de ticket exige aprovação e permanece sem execução. Esse comportamento demonstra separação de responsabilidades. Não demonstra imunidade a injeção de prompt de um modelo real. A integração com autenticação, aprovação e execução de produção é discutida como arquitetura e permanece fora do código do exercício.
