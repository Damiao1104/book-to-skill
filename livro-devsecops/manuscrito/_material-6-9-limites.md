# Capítulo 6.9 – Limites desta edição

### Introdução do capítulo

O percurso principal encerrou cada módulo com um registro de validação que declarava o que havia sido executado e o que não havia. Essa disciplina é a principal qualidade do livro e precisa alcançar também o material acrescentado. Este capítulo reúne, em um só lugar, o que esta edição afirma sem ter demonstrado. Os registros originais são preservados com data e ambiente. O Módulo 07 registra avaliação com modelo real; o Módulo 06 não a executa. O caderno ampliado combina arquitetura e exercícios locais. O Apêndice B separa resultados registrados, verificações desta revisão e integrações ainda não executadas.

### Adendo ao Módulo 02: a extensão Kubernetes, verificada depois

O registro de validação do Módulo 02, na página 104, declara que a criação do cluster local não foi concluída: a primeira tentativa encontrou ausência de suporte à configuração IPv6 do bridge e, em uma tentativa diagnóstica com rede IPv4 separada, o kubelet não ficou saudável. Não alterei proteções do host para contornar o problema e, por isso, aquele registro conclui que rollout, admissão server-side, RBAC em execução e enforcement de NetworkPolicy permaneciam não validados naquele ambiente.

Depois de fechar aquele registro, retomei o exercício em outro ambiente e obtive resultado. Este adendo não corrige o Módulo 02: o registro daquela página continua descrevendo com exatidão o que aconteceu no ambiente em que foi escrito. O que ele acrescenta é a execução que faltava, com seu próprio escopo declarado.

Em lugar do kind, usei k3d, que executa k3s em contêineres e traz um controlador de política de rede embutido — condição que o *networking* padrão do kind não oferece, como o próprio capítulo 2.4 adverte. As cinco verificações passaram.

| Verificação | Resultado observado | Evidência registrada |
|---|---|---|
| Rollout sob Pod Security restricted | Aprovado: o Deployment do capítulo 2.4 é aceito e executa | 1/1 réplica pronta, pod em Running |
| Admissão server-side | Aprovado: o objeto incompatível é recusado | Código de saída 1; mensagem violates PodSecurity “restricted:v1.31” citando privileged, allowPrivilegeEscalation, capacidades, runAsNonRoot e seccompProfile; objeto não persistido |
| RBAC em execução | Aprovado: 4/4 decisões conforme o capítulo 2.6 | yes para listar Pods no namespace como observador; no para ler Secrets, para listar Pods em default e para a identidade da aplicação |
| Token de ServiceAccount não montado | Aprovado | Caminho do token ausente e identidade uid=10001 gid=10001 |
| Enforcement de NetworkPolicy | Aprovado: antes da política os dois clientes alcançam a sonda; depois, apenas o autorizado | Cliente autorizado responde HTTP 200; o não autorizado recebe recusa de conexão, com o interpretador do próprio pod funcionando — a falha é de rede, não da aplicação |

: Tabela 1 Fonte: registro de validação desta edição, executado em 24 de outubro de 2026.

Três limites acompanham esse resultado e não devem ser omitidos. **Primeiro:** a execução ocorreu em `linux/arm64` sob Docker Desktop, e não no `linux x86-64` que o livro declara como ambiente de referência. **Segundo:** o cluster foi k3s v1.36.4 criado por k3d v5.9.0, e não o kind 0.26.0 com nó v1.31.4 indicado no capítulo 2.4 — a admissão honrou o `enforce- version: v1.31` fixado no manifesto mesmo em um servidor mais novo, o que é um resultado útil por si só. **Terceiro:** dois manifestos do pacote complementar não são impressos na obra, o de Pod inválido e o dos dois clientes; precisei reconstruí-los a partir da descrição dos capítulos, e eles estão assinalados como reconstruídos.

Há ainda uma observação de desenho que a execução tornou visível. No conjunto de políticas do capítulo 2.5, o mesmo label `acesso: saude` concede saída em `saida- cliente` e entrada em `entrada-saude`. O teste, portanto, exercita o par de regras, não cada uma isoladamente. Uma suíte mais rigorosa separaria os dois efeitos com um terceiro cliente.

### Adendo ao capítulo 2.7: a cadeia de assinatura, verificada em parte

O capítulo 2.7 descreve o fluxo que liga artefato, assinatura e atestação, e insiste em um ponto: verificar sem exigir *qual* identidade assinou confirma apenas que alguém assinou. Exercitei esse fluxo em laboratório e as cinco provas passaram.

| Prova | Esperado | Resultado observado |
|---|---|---|
| Imagem assinada, verificada com a chave correta | passar | Código 0; assinatura conferida contra a chave pública informada |
| Imagem não assinada, verificada com a chave correta | falhar | Código 10, no signatures found |
| Imagem assinada, verificada com outra chave | falhar | Código 1, accepted signatures do not match threshold, Found: 0, Expected 1 |
| Atestação CycloneDX sobre o digest assinado | passar | Código 0; inventário de 3.346 componentes gerado e vinculado ao digest |
| Atestação exigida sobre o digest não assinado | falhar | Código 1, no matching attestations |

: Tabela 2 Fonte: registro de validação, 24 de outubro de 2026.

Os dois códigos de saída distintos são o achado mais útil do exercício. **10** significa ausência de assinatura; **1**, assinatura que não corresponde à chave exigida. Uma automação que trate qualquer retorno diferente de zero como “bloqueado” perde essa diferença — e é justamente ela que separa um artefato sem procedência de um artefato assinado por quem não deveria.

Os limites, porém, atingem o centro do capítulo. Usei **par de chaves local**: não exercitei Fulcio, nem identidade OIDC, nem o log de transparência. O fluxo *keyless* exige autenticar uma identidade real e gravar em um log público e permanente, e não o executei. Como consequência, a política de identidade — o que o capítulo chama de elo decisivo — **permanece sem validação**. A verificação ainda precisou de `--insecure-ignore-tlog`, e o próprio cosign adverte que isso remove transparência e auditabilidade. O registro era local, em HTTP. E nenhum controlador de política de assinatura foi instalado: a verificação **na admissão** do Kubernetes continua não validada.

### O que continua sem validação

A segunda lacuna da parte textual permanece aberta, e é importante que não seja confundida com os capítulos complementares. O laboratório do Módulo 06 não executa um LLM e preserva dez casos e 34 testes determinísticos. O Módulo 07 registra trinta execuções com llama3.2:3b; seus resultados não foram refeitos nesta revisão. A configuração completa e os dados brutos não foram fornecidos. As taxas do capítulo 6.8 são definições; o capítulo 7.5 apresenta as medições originais.

**A identidade na cadeia de assinatura do capítulo 2.7.** O mecanismo foi exercitado, como o adendo acima registra, mas com chave local. Fulcio, identidade OIDC, log de transparência e verificação na admissão do Kubernetes continuam descritos como arquitetura, sem execução.

| Capítulo | Natureza do conteúdo | O que seria necessário para validar |
|---|---|---|
| 1.7 Modelagem | Método e comparação; não produz artefato executável | Aplicação a um sistema real, com registro de risco resultante |
| 2.7 Cadeia de suprimentos | Mecanismo exercitado com chave local; identidade e admissão não | Fluxo keyless com identidade OIDC e verificação aplicada na admissão |
| 2.8 Segredos | Hierarquia, limites e procedimento | Rotação executada de ponta a ponta, com consumidor migrado e credencial antiga revogada |
| 3.7 API Security | Taxonomia aplicada ao laboratório existente | Suíte de testes por categoria contra a API do Módulo 03, com duas identidades |
| 4.7 Detecção como código | Processo e esqueleto de regra não convertido | Conversão para um mecanismo real e reteste comparando conjuntos de resultado |
| 4.8 Pós-incidente e métricas | Modelo de análise e leitura de indicadores | Aplicação a um incidente real, com acompanhamento de recorrência por fator |
| 5.7 Panorama regulatório | Classificação de instrumentos para orientar perguntas | Análise de aplicabilidade por competência jurídica, caso a caso |
| 6.7 Incidentes de IA | Taxonomia e fluxo de resposta | Exercício de mesa completo e, idealmente, um incidente simulado com release versionada |
| 6.8 Guardrails e agentes | Comparação de camadas e padrões de isolamento | Ampliar a avaliação do Módulo 07, com novos casos e configuração reproduzível. |
| 6.9 Limites | Registro de escopo | Nada a validar; é a declaração em si |

: Tabela 3

### Por que o caderno foi publicado assim

Haveria duas alternativas. A primeira seria adiar o conteúdo até que cada item pudesse ser executado — o que manteria o livro sem tratar temas que o leitor encontra no primeiro dia de trabalho. A segunda seria apresentar resultados plausíveis como se tivessem sido obtidos, o que contradiz o princípio que organiza a obra inteira.

A escolha foi publicar como arquitetura declarada, com os comandos marcados como referência e com este capítulo delimitando o alcance. O leitor que executar qualquer um desses roteiros terá, ao final, mais evidência do que o livro oferece — e é exatamente isso que o capítulo 1.1 chama de trabalho técnico.

::: atencao
**Atenção:** Atenção: há execuções locais registradas nos adendos e nos exercícios desta revisão. Keyless, admissão de assinatura, IdP e MCP remoto continuam como roteiros. Os resultados de IA pertencem ao Módulo 07 original. Consulte o registro consolidado no Apêndice B.
:::
