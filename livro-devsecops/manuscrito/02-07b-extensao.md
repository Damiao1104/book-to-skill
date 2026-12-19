# Extensão do capítulo 2.7 – Da assinatura à política de aceitação

### SLSA 1.2 e a origem antes do build

A referência desta revisão é SLSA 1.2. Além da trilha de build, a especificação possui uma trilha de código-fonte. Seu propósito é tratar o processo de desenvolvimento e permitir que consumidores examinem afirmações sobre a origem. Não atribua um nível Source a partir de uma assinatura de imagem nem um nível Build a partir de uma branch protegida. Cada afirmação exige requisitos e evidências próprios.

Para o serviço de pedidos, o modelo de ameaças deve acompanhar pelo menos três objetos: a revisão de código aceita, a invocação do construtor e o artefato promovido. O controle de fonte precisa considerar quem altera regras de proteção, quem administra o repositório e como mudanças são autorizadas. O controle de build precisa considerar entradas, isolamento e produção de proveniência. A implantação precisa verificar se recebe o conteúdo e a identidade aceitos pela política.

### Um ensaio keyless que não inventa identidade

O teste com chave e registro locais, documentado no capítulo 6.9, não demonstra a integração com OIDC, Fulcio ou log de transparência. A revisão acrescenta um roteiro para executá-la em repositório de teste autorizado, sem declarar que essa execução ocorreu. O ambiente desta revisão não possui uma identidade de build do autor nem credenciais de um registro de destino.

Defina primeiro a identidade exata de workflow e o emissor aceitos. Restrinja o evento e o ambiente que podem receber identidade de publicação. Separe execução de código de terceiros e implantação privilegiada. Depois produza um artefato por digest, uma SBOM correspondente e a proveniência gerada pelo mecanismo de build escolhido. Um documento escrito à mão com o mesmo formato não passa a ter as garantias da plataforma.

```
# Referência de fluxo; exige registro e identidade OIDC autorizados.
# REF inclui o digest completo; IDENTIDADE identifica o workflow aceito.
cosign sign --yes "$REF"
cosign verify \
  --certificate-identity "$IDENTIDADE" \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  "$REF"
```

Confira o comportamento da versão de Cosign adotada, inclusive bundles e verificação do log. Não acrescente opções para ignorar transparência, certificados ou identidade para transformar uma falha em aprovação. Um log público pode receber metadados permanentes; use um projeto de teste com informação adequada a esse destino.

### Testes que tornam a confiança observável

| Caso | Decisão esperada | Evidência a guardar |
|---|---|---|
| Digest assinado pelo workflow aceito | Permitir a verificação de identidade | Digest, identidade, emissor e resultado |
| Mesmo digest, outra identidade | Recusar | Política aplicada e motivo da recusa |
| Artefato sem assinatura | Recusar | Falha classificada, sem presumir causa adicional |
| SBOM de outro digest | Recusar a vinculação | Sujeito e digest da atestação |
| Conteúdo diferente sob a mesma tag | Recusar promoção por referência inadequada | Digest avaliado e digest solicitado |
| Verificador indisponível | Aplicar a política de indisponibilidade definida | Decisão, autoridade e prazo de exceção |

: Tabela 2.7.1

O controlador de admissão deve receber essa mesma intenção em seu formato próprio. Execute o teste no cluster e observe a recusa do objeto, não apenas uma validação de YAML. Um resultado de CLI não demonstra que a admissão consulta a mesma política ou que uma exceção de namespace não contorna a verificação.

### Promover e responder a comprometimento

Promova o mesmo digest entre ambientes. Preserve a política de identidade, os resultados e o vínculo com o commit. Se houver comprometimento de workflow ou construtor, determine quais artefatos foram produzidos sob o contexto afetado e suspenda a confiança correspondente. Assinaturas de um emissor comprometido podem continuar matematicamente válidas; a decisão de confiança precisa considerar o evento.

::: boas-praticas
**Boas práticas:** Boas práticas: trate controle de fonte, build, verificação e admissão como etapas distintas da cadeia.
:::

Limite desta extensão: roteiro keyless e aplicação na admissão não executados nesta revisão. Os testes locais de Rego do capítulo 2.9 não conferem assinaturas nem atribuem nível SLSA.

Referências: https://slsa.dev/spec/v1.2/ https://slsa.dev/spec/v1.2/whats-new https://docs.sigstore.dev/cosign/verifying/verify/ https://docs.sigstore.dev/policy-controller/overview/
