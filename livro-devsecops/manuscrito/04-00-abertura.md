# MÓDULO 04 – Operações de Segurança e Monitoramento

### Abertura do módulo

Os primeiros módulos organizaram decisões de desenvolvimento, infraestrutura e aplicação. Mesmo com esses cuidados, um serviço em produção recebe mudanças, entradas inesperadas e tentativas de abuso. A segurança precisa continuar depois da publicação, com capacidade de observar, investigar, responder e aprender.

Operações de segurança, ou SecOps, transforma sinais em decisões. O trabalho não se resume a reunir logs ou manter um painel aberto. É necessário saber o que foi observado, o que faltou, por que uma condição merece atenção e quem possui autoridade para agir. Um evento isolado pode ter várias explicações; uma ação precipitada pode interromper usuários legítimos ou destruir evidências.

Este módulo acompanha o serviço fictício de pedidos. Em vez de coletar dados de sistemas reais, usaremos uma amostra controlada de autenticação para exercitar qualidade de dados, correlação temporal, triagem e comunicação. O objetivo é produzir evidências verificáveis e reconhecer onde ainda existe incerteza.

### Visão geral

Os seis capítulos apresentam SIEM, análise de logs, resposta a incidentes, automação com Python, dashboards e fadiga de alertas. A sequência parte da fonte de dados e chega à decisão organizacional. Ferramentas comerciais e de código aberto aparecem como opções; o laboratório usa apenas a biblioteca padrão do Python para tornar o raciocínio inspecionável.

A prática não instala um SIEM de produção. Implementa um replay em lote que normaliza eventos, separa rejeições e duplicatas, identifica candidatos por uma regra temporal e gera evidências JSON, SQLite e um painel HTML local. Ele não envia mensagens, bloqueia contas, revoga tokens nem modifica a API dos módulos anteriores.

### Objetivos de aprendizagem

- Explicar o papel do SIEM e sua dependência de coleta, qualidade e contexto.

- Distinguir evento, alerta, caso e incidente.

- Formular uma hipótese de detecção com dados, janela e limitações explícitos.

- Interpretar timestamps, duplicação, atraso e lacunas de coleta.

- Organizar triagem, contenção, recuperação e aprendizagem com autoridade definida.

- Construir uma automação defensiva com entrada validada e efeitos limitados.

- Apresentar métricas que sustentem decisões sem esconder incerteza.

- Reduzir ruído preservando cobertura e rastreabilidade.

### Importância no mercado e competências desenvolvidas

Equipes operam identidades, aplicações e infraestrutura em múltiplos ambientes. Eventos chegam por fontes diferentes e nem sempre possuem a mesma semântica ou qualidade. O volume pode crescer mais rapidamente que a capacidade humana de investigar. A resposta precisa combinar engenharia de dados, conhecimento do serviço e coordenação entre funções.

Ao concluir o módulo, o leitor deverá conseguir especificar uma fonte de eventos, testar uma regra com controles, produzir um registro de triagem e explicar um painel de forma executiva. Também deverá reconhecer quando uma automação pode agir sozinha e quando apenas deve preparar contexto para decisão humana.

### Premissas dos laboratórios

Os comandos utilizam Python 3.12, Bash e arquivos locais. Não exigem credenciais, assinatura de nuvem ou serviços externos. Os endereços IPv4 pertencem aos intervalos de documentação, e os sujeitos são aliases fictícios. Os horários foram escolhidos para reprodução, não descrevem um incidente real.

O schema do exercício é próprio e mínimo. Não é uma implementação completa de Elastic Common Schema, Open Cybersecurity Schema Framework ou qualquer formato de fornecedor. Não se afirma que os logs atuais da API do Módulo 03 já produzam os eventos deste módulo: a instrumentação de autenticação e o transporte seriam integrações adicionais.

A regra usa tempo do evento em um recorte finito. Não oferece processamento distribuído, tolerância completa a atraso, estado entre execuções ou garantia de entrega de alertas. Essas diferenças serão discutidas para evitar que uma demonstração pequena seja promovida silenciosamente a um detector de produção.
