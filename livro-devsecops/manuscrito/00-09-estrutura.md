# Mapa do percurso

### Módulo 01: construir a cadeia de confiança

O capítulo 1.1 define cultura, fluxo e responsabilidade; 1.2 ensina a formular cenários de risco; 1.3 prepara estação e ferramentas; 1.4 organiza rastreabilidade e revisão; 1.5 automatiza verificações; 1.6 associa controles às fases do ciclo de vida. O resultado prático será uma política de autorização com testes, documentação e workflow de CI.

### Módulo 02: proteger o ambiente de execução

O capítulo 2.1 compara responsabilidades em AWS, Azure e GCP; 2.2 trata Terraform, estado e revisão de mudanças; 2.3 separa segurança de imagem, build e execução; 2.4 apresenta identidades e isolamento no Kubernetes; 2.5 organiza segmentação, tráfego e exposição; 2.6 conecta menor privilégio, federação e revisão de acessos. O mini projeto previsto será uma arquitetura de implantação com limites, custos e critérios de limpeza explícitos.

### Módulo 03: transformar riscos em verificações de aplicação

O capítulo 3.1 usa o OWASP Top 10 com edição explicitamente identificada; 3.2 implementa padrões de codificação; 3.3 explica fontes, limites e triagem de SAST; 3.4 examina descoberta, autenticação e escopo do DAST; 3.5 trabalha inventário, dependências e atualização; 3.6 organiza revisão humana baseada em risco. O mini projeto previsto será uma avaliação controlada da aplicação, com correções verificáveis e achados contextualizados.

### Módulo 04: observar, investigar e recuperar

O capítulo 4.1 estrutura coleta e correlação no SIEM; 4.2 transforma hipóteses em detecções; 4.3 organiza coordenação e resposta; 4.4 automatiza tarefas com Python e limites de ação; 4.5 constrói painéis orientados a decisões; 4.6 trabalha qualidade e priorização de alertas. O mini projeto previsto será um exercício com eventos sintéticos, investigação e relatório de melhoria.

### Módulo 05: demonstrar responsabilidade e controle

O capítulo 5.1 diferencia certificação ISO/IEC 27001, relatório SOC 2 e obrigações legais do GDPR, contextualizando também a LGPD brasileira; 5.2 formaliza cenários e tratamento; 5.3 transforma diretrizes em políticas executáveis; 5.4 qualifica evidências; 5.5 examina fornecedores; 5.6 liga indicadores a decisões. O mini projeto previsto será um conjunto de controles e evidências com escopo, período, responsáveis e limitações.

**Módulo 06: governar sistemas que aprendem e usam ferramentas**

O capítulo 6.1 diferencia injeção direta, indireta e vazamento; 6.2 trata ataques adversários e avaliação; 6.3 protege dados, treinamento e distribuição; 6.4 analisa envenenamento e extração; 6.5 estabelece supervisão, inventário e prestação de contas; 6.6 examina agentes, multimodalidade e riscos emergentes. O mini projeto previsto será o desenho e a avaliação de um assistente com recuperação autorizada, ferramentas limitadas e aprovação humana para efeitos relevantes.

Esse módulo é o diferencial estratégico do percurso. Os controles de IA precisam combinar avaliações probabilísticas com autorização determinística fora do modelo. Uma instrução de sistema, por si só, não é fronteira de segurança para dados ou ações.

**Módulo 07: fechar o ciclo em um serviço único**

O capítulo 7.1 leva o requisito de autorização do primeiro módulo até um endpoint em execução; 7.2 cerca esse serviço com os controles de plataforma e verifica suas propriedades dentro do processo; 7.3 trata a telemetria que o serviço realmente emite e o que um contrato de eventos precisa conter para sustentar uma regra de detecção; 7.4 liga a evidência de mudança a um commit real; 7.5 submete o assistente a um modelo de linguagem em execução, medindo proposta, contenção e efeito separadamente. O encerramento traz o registro de validação do ciclo inteiro.

Esse módulo existe porque a soma dos laboratórios anteriores não é o ciclo. Cada módulo define o próprio contrato e o cumpre; aqui os contratos precisam encaixar, e é no encaixe que aparecem os problemas que nenhum laboratório isolado revela.
