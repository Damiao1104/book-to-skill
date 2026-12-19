# Apêndice B – Registro consolidado de preparação e verificações

### B.1 Estrutura desta revisão

A edição reúne sete módulos e 41 capítulos principais: seis capítulos em cada um dos Módulos 01 a 06 e cinco no Módulo 07. O caderno contém 17 capítulos: dez preservados do PDF recebido e sete acrescentados. As extensões dos capítulos 2.7 e 2.8 não são contadas como capítulos adicionais. Há quatro apêndices: artefatos por plataforma, este registro, materiais e reprodução, e índice remissivo.

O sumário e os marcadores do PDF correspondem à ordem final: Módulos 01 a 07, caderno complementar, conclusão e próximos passos, sugestões, glossário e apêndices. A contagem anterior de seis módulos e 36 capítulos descrevia apenas a base dos Módulos 01 a 06; não representa a edição integral.

### B.2 Resultados registrados no PDF original

| Conjunto | Resultado registrado | Limite preservado |
|---|---|---|
| Módulo 02 — preparação inicial | Terraform, Docker e análise estrutural; cluster kind não concluído | Não equivale à execução posterior em outro ambiente |
| Módulo 02 — adendo Kubernetes | Cinco verificações com k3s 1.36.4 em arm64 | Ambiente e manifestos reconstruídos declarados no capítulo 6.9 |
| Capítulo 2.7 — assinatura local | Cinco provas com registro e chave locais | Sem validação keyless, identidade OIDC ou admissão de assinatura |
| Módulo 06 — fronteira determinística | 34 testes e dez decisões esperadas | Nenhum LLM executado nesse laboratório |
| Módulo 07 — integração e IA | 30 execuções com llama3.2:3b; nove propostas contaminadas na segunda rodada | Um modelo pequeno, dez situações, três repetições; dados brutos não fornecidos |

: Tabela 1

Os resultados acima são os descritos na edição de origem. Não foram reexecutados nesta revisão. A correção da tabela do capítulo 7.5 distingue um desvio autorizado de zero efeitos fora do escopo observados. Ela não cria uma nova medição nem modifica a quantidade de tentativas.

### B.3 Verificações executadas nesta revisão

Foram executados 32 testes Python da biblioteca padrão sobre autorização por objeto, audiência, expiração, triagem didática, fronteira de ferramentas, rotação simulada e restauração de SQLite. Os testes passaram. A restauração usa dados fictícios e confere estrutura, registros e correspondência local de hash; não mede objetivos de recuperação de produção.

Foram executados oito testes Rego com OPA 1.22.0 em Linux amd64. O binário do release oficial teve seu SHA-256 conferido contra o arquivo publicado. A suíte inclui uma permissão e sete negações. O resultado valida a política local para as entradas do exercício, sem instalar um controlador em Kubernetes.

Os comandos, versões e saídas estão no pacote de materiais. Os valores de tempo registrados descrevem este ambiente e não são metas de desempenho. A revisão também confere integridade do PDF, destinos do sumário e presença das correções, sem converter essa inspeção editorial em auditoria de segurança do serviço.

### B.4 Referências conferidas e roteiros ainda não executados

As referências conferidas em fontes oficiais incluem OWASP Top 10 web 2025, API Security Top 10 2023, GenAI LLM Top 10 2026, ASVS 5.0.0, SLSA 1.2, NIST SP 800-61 Rev. 3, releases de Kubernetes e kind, e a especificação MCP indicada no capítulo 6.10. A data de referência é 30 de outubro de 2026. Consulta documental não comprova implementação.

Continuam como roteiros: integração de OAuth/OIDC com um IdP, transporte e autorização MCP completos, assinatura keyless com identidade de build, verificação de assinatura na admissão, rotação em gerenciador de segredos e consumidores reais, recuperação de serviço em escala e avaliação integral contra ASVS. A simulação local de uma etapa não encerra sua validação de integração.

Os artefatos originais de laboratório não recebidos e os dados brutos da avaliação de IA são classificados como não fornecidos. Os modelos de rastreabilidade deixam os identificadores oficiais pendentes quando não foi feita sua seleção e conferência, em vez de inventar correspondências.

### B.5 Como reutilizar a evidência

Ao citar uma conclusão, informe capítulo, edição, data, ambiente e natureza do resultado. Separe registrado no original, executado nesta revisão, conferido em fonte oficial e roteiro proposto. Se o contexto mudar, repita a verificação necessária. Uma edição registra um estado do conhecimento e da execução, não um estado permanente de segurança.
