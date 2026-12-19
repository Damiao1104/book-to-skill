# Introdução geral

### Software como sistema sociotécnico

Um serviço digital inclui código, infraestrutura, bibliotecas, identidades, dados, fornecedores, pessoas e rotinas operacionais. Uma falha em qualquer elo pode produzir consequências nos demais. A aplicação pode verificar senhas corretamente e ainda permitir consulta indevida porque não valida a propriedade de um pedido. Um código revisado pode ser distribuído por um pipeline que aceita alterações privilegiadas sem controle.

DevSecOps trata esses elementos como um sistema sociotécnico: decisões humanas e mecanismos técnicos influenciam o resultado em conjunto. A segurança acompanha o ciclo de vida, e informações da operação retornam ao planejamento. A organização aprende quando transforma incidentes, achados e dificuldades de desenvolvimento em alterações verificáveis.

### Cinco dimensões que precisam conversar

| Dimensão | Pergunta orientadora | Evidência possível |
|---|---|---|
| Desenvolvimento | O comportamento atende ao requisito e resiste ao abuso? | Código revisado e testes positivos e negativos |
| Segurança | Que cenário de dano o controle reduz? | Modelo de ameaças e resultado de verificação |
| Operações | Como detectar, conter e recuperar? | Telemetria, runbook e ensaio de recuperação |
| Governança | Quem decide e com qual autoridade? | Responsabilidades e exceções com validade |
| IA | Que dados e ações o modelo pode alcançar? | Avaliações, controles de acesso e registros de decisões |

: Tabela 1

A integração dessas dimensões evita decisões isoladas. Uma restrição de acesso sem experiência de uso adequada pode estimular atalhos. Uma automação sem possibilidade de recuperação pode ampliar um erro. Um controle declarado em uma política precisa corresponder a uma prática observável.

### O fio condutor: um serviço de pedidos

Usaremos um serviço fictício de pedidos. No primeiro módulo, implementaremos apenas uma política local de autorização, sem rede, credenciais reais ou dados pessoais. Nos módulos seguintes, o mesmo raciocínio poderá orientar API, infraestrutura, monitoração e governança. Essa continuidade torna visível a relação entre requisito, código, teste, pipeline, implantação e evidência.

O laboratório inicial é deliberadamente pequeno. Seu objetivo é permitir compreender cada decisão e verificar uma propriedade de segurança de ponta a ponta. Ele não representa uma aplicação pronta para produção.
