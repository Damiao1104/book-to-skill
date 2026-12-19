# Mapa do percurso

O livro tem sete módulos. Cada um termina com um mini projeto e um registro de validação; o último junta tudo em um único serviço executado de ponta a ponta.

### Módulo 01: construir a cadeia de confiança

O capítulo 1.1 define cultura, fluxo e responsabilidade; 1.2 ensina a formular cenários de risco; 1.3 prepara estação e ferramentas; 1.4 organiza rastreabilidade e revisão; 1.5 automatiza verificações; 1.6 associa controles às fases do ciclo de vida; 1.7 amplia a modelagem de ameaças para além do STRIDE; 1.8 mostra como implantar DevSecOps como programa de melhoria. O resultado prático é uma política de autorização com testes, documentação e workflow de CI.

### Módulo 02: proteger o ambiente de execução e a cadeia de suprimentos

O capítulo 2.1 compara responsabilidades em AWS, Azure e GCP; 2.2 trata Terraform, estado, revisão de planos e escaneamento de IaC; 2.3 separa segurança de imagem, build e execução; 2.4 apresenta identidades, admissão e isolamento no Kubernetes; 2.5 organiza segmentação, tráfego e exposição; 2.6 conecta menor privilégio e federação de identidade, com um laboratório de OIDC entre o GitHub Actions e a nuvem; 2.7 torna a cadeia de suprimentos verificável com SBOM, SLSA, proveniência e assinatura, a partir de ataques reais; 2.8 governa segredos e rotação; 2.9 transforma regras em políticas testáveis com OPA e Kyverno; 2.10 fecha o módulo com GitOps e segurança em tempo de execução.

### Módulo 03: transformar riscos em verificações de aplicação

O capítulo 3.1 usa o OWASP Top 10:2025; 3.2 implementa padrões de codificação; 3.3 explica fontes, limites e triagem de SAST; 3.4 examina descoberta, autenticação e escopo do DAST; 3.5 trabalha inventário, dependências e atualização automatizada; 3.6 organiza revisão humana baseada em risco; 3.7 aplica o OWASP API Security Top 10; 3.8 trata autenticação, sessões e autorização de APIs; 3.9 prioriza vulnerabilidades com EPSS, KEV e VEX; 3.10 transforma o ASVS 5.0 em requisitos e evidências.

### Módulo 04: observar, investigar e recuperar

O capítulo 4.1 estrutura coleta e correlação no SIEM; 4.2 transforma hipóteses em detecções; 4.3 organiza coordenação e resposta; 4.4 automatiza tarefas com Python e limites de ação; 4.5 constrói painéis orientados a decisões; 4.6 trabalha qualidade e priorização de alertas; 4.7 trata detecção como código; 4.8 transforma incidentes em aprendizado e métricas de entrega; 4.9 ensaia a recuperação de dados.

### Módulo 05: demonstrar responsabilidade e controle

O capítulo 5.1 diferencia certificação ISO/IEC 27001, relatório SOC 2 e obrigações legais do GDPR e da LGPD; 5.2 formaliza cenários e tratamento de riscos; 5.3 transforma diretrizes em políticas executáveis; 5.4 qualifica evidências para auditoria; 5.5 examina fornecedores; 5.6 liga indicadores a decisões; 5.7 apresenta o panorama regulatório que afeta software e IA.

### Módulo 06: governar sistemas que aprendem e usam ferramentas

O capítulo 6.1 diferencia injeção direta, indireta e vazamento à luz do OWASP LLM Top 10 2026; 6.2 trata ataques adversários e avaliação; 6.3 protege dados, treinamento e distribuição; 6.4 analisa envenenamento e extração; 6.5 estabelece supervisão, inventário e prestação de contas; 6.6 examina agentes, multimodalidade e riscos emergentes; 6.7 organiza a resposta a incidentes de IA; 6.8 compara guardrails, avaliação e isolamento de agentes; 6.9 aplica tudo isso ao Model Context Protocol (MCP); 6.10 trata a segurança dos assistentes de programação com IA que a sua equipe já usa.

Esse módulo é o diferencial do percurso. Os controles de IA precisam combinar avaliações probabilísticas com autorização determinística fora do modelo. Uma instrução de sistema, por si só, não é fronteira de segurança para dados ou ações.

### Módulo 07: fechar o ciclo em um serviço único

O capítulo 7.1 leva o requisito de autorização do primeiro módulo até um endpoint em execução; 7.2 cerca esse serviço com os controles de plataforma; 7.3 trata a telemetria que o serviço realmente emite e o que um contrato de eventos precisa conter para sustentar uma regra de detecção; 7.4 liga a evidência de mudança a um commit real; 7.5 submete o assistente a um modelo de linguagem em execução, medindo proposta, contenção e efeito separadamente.

Esse módulo existe porque a soma dos laboratórios anteriores não é o ciclo. Cada módulo define o próprio contrato e o cumpre; aqui os contratos precisam encaixar, e é no encaixe que aparecem os problemas que nenhum laboratório isolado revela.
