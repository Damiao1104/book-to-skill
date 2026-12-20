# Página de vendas — Hotmart

Texto para o editor de páginas da Hotmart (Hotmart Pages) ou para o campo de descrição do produto. Cada seção corresponde a um bloco da página. Os trechos entre colchetes são decisões suas.

---

## 1. Topo

**DevSecOps em Profundidade**
### Do pipeline seguro à IA confiável: proteja e comprove a segurança do seu software

Um scanner que não encontra nada não prova que o software é seguro. Um pipeline verde não prova que o controle funciona. Aprenda a escolher o controle certo, produzir evidência e saber o que ela não demonstra.

**[Botão] Quero o livro — R$ 49,90**

Ebook em PDF e EPUB · 452 páginas · 7 módulos, 60 capítulos · laboratórios executáveis

---

## 2. O problema

Você já viu isto acontecer:

- A ferramenta de SAST passou sem alertas, e a vulnerabilidade estava lá.
- O relatório de auditoria pediu evidência que o time não tinha como produzir.
- Uma dependência comprometida entrou pelo pipeline sem que ninguém percebesse.
- O assistente de IA ganhou acesso ao repositório, e ninguém definiu o que ele pode fazer.

O problema não é falta de ferramenta. É saber **qual risco você está tratando, que controle é proporcional a ele, que evidência mostra que funciona e o que essa evidência não prova**.

---

## 3. A proposta

Este livro não é um catálogo de produtos. É organizado por decisão: em cada capítulo você formula uma pergunta técnica, escolhe um controle, executa e lê o resultado com honestidade.

Cada módulo termina com perguntas de revisão, exercícios, um miniprojeto e critérios de aceitação para você comparar a sua evidência, com orientações de resposta no próprio livro.

---

## 4. O que você vai aprender

**Módulo 1 — Fundamentos.** Mentalidade de segurança, ciclo de vida seguro, Git e CI/CD, modelagem de ameaças além do STRIDE e como implantar DevSecOps como programa de melhoria.

**Módulo 2 — Infraestrutura e nuvem.** Terraform com varredura de IaC, contêineres endurecidos, Kubernetes, redes, IAM e OIDC, cadeia de suprimentos com SLSA, SBOM e assinatura, gestão de segredos, políticas como código, GitOps e detecção em tempo de execução.

**Módulo 3 — Aplicações e APIs.** OWASP Top 10 e API Security Top 10, codificação segura, SAST, DAST, dependências, revisão de código, autenticação e autorização, priorização com EPSS, KEV e VEX, e requisitos derivados do ASVS 5.0.

**Módulo 4 — Operações de segurança.** SIEM, análise de logs, resposta a incidentes, automação com Python, painéis, fadiga de alertas, detecção como código e recuperação de dados testada.

**Módulo 5 — Conformidade e governança.** ISO 27001, SOC 2, GDPR e LGPD, avaliação de riscos, políticas, auditoria e evidências, riscos de terceiros, métricas e o panorama regulatório com NIS2, DORA e Cyber Resilience Act.

**Módulo 6 — Segurança de IA.** Injeção de prompt, ataques adversários, pipelines de ML, envenenamento de dados, governança de IA (NIST AI RMF, ISO/IEC 42001, AI Act), incidentes em IA, guardrails, MCP e assistentes de código no ciclo de desenvolvimento.

**Módulo 7 — O ciclo completo.** Um único serviço, do requisito à telemetria e à evidência de mudança, executado de ponta a ponta. É onde as camadas precisam encaixar, e onde aparecem os problemas que nenhum capítulo isolado mostra.

---

## 5. Laboratórios de verdade

- **Código aberto no GitHub:** os laboratórios estão em um repositório público, sob licença MIT, com a versão do livro marcada como `v1.0`.
- **Testes automatizados:** um único roteiro valida todos os módulos, e o mesmo teste roda no GitHub Actions.
- **Comando e resultado esperado:** os capítulos práticos mostram o que executar e o que deve aparecer na tela.
- **Registro de validação:** um apêndice diz o que foi executado, com quais versões, e o que ficou de fora, como os passos que exigem conta em nuvem ou provedor de identidade real.

Nenhum resultado aparece no livro sem ter sido produzido.

---

## 6. Para quem é

**É para você se:**
- você é desenvolvedor, engenheiro de plataforma ou DevOps e quer incorporar segurança ao trabalho diário;
- você atua em segurança e quer falar a língua da engenharia e produzir evidência que se sustenta;
- você lidera times e precisa decidir quais controles valem o custo.

**Não é para você se:**
- você ainda não usa linha de comando, Git e Python básico. O livro não ensina programação do zero. O Capítulo 0 tem uma autoavaliação de meia hora para você verificar se tem a base;
- você procura um guia de uma ferramenta específica ou um preparatório para certificação.

---

## 7. O que você recebe

- **PDF:** a mesma diagramação do livro impresso, com marcadores e sumário clicável.
- **EPUB:** para ler no celular, no tablet ou em um leitor de ebooks.
- **Repositório de laboratórios:** acesso ao código no GitHub.
- **Atualizações:** [decida se promete atualizações gratuitas desta edição; só prometa se for cumprir].

**[Botão] Quero o livro — R$ 49,90**

---

## 8. Garantia

Você tem **[7] dias de garantia**. Se o livro não for o que você esperava, peça o reembolso pela própria Hotmart, sem precisar justificar.

---

## 9. Sobre o autor

**Damião dos Santos** é engenheiro de software, graduado em Análise e Desenvolvimento de Sistemas pela Universidade Católica de Brasília e pós-graduado em Segurança da Informação.

Trabalha entre duas salas que costumam conversar pouco: a da engenharia, que discute prazo, arquitetura e custo, e a da segurança, que discute risco, obrigação e a prova de que um controle funciona. Este livro nasceu desse lugar.

---

## 10. Perguntas frequentes

**Em que formato recebo o livro?**
PDF e EPUB, disponíveis para download na área do comprador da Hotmart logo após a confirmação do pagamento.

**Os laboratórios funcionam no Windows?**
Funcionam pelo WSL2. Também rodam em macOS e Linux ARM, com as adaptações do Apêndice A. O ambiente de referência é Bash em Linux x86-64 com Git e Python 3.12 ou mais recente.

**Preciso pagar ferramentas ou nuvem?**
Não, para a maior parte dos laboratórios. As ferramentas usadas são gratuitas e rodam localmente. Os passos que exigem conta em nuvem ou provedor de identidade são descritos como roteiro, e o livro avisa quais são.

**Os laboratórios são gratuitos no GitHub. Por que comprar o livro?**
O código mostra o que executar; o livro explica por que cada controle existe, como interpretar o resultado e o que ele não garante. Sem o texto, os laboratórios são só scripts.

**O livro está atualizado?**
A edição foi revisada em dezembro de 2026, e as versões das ferramentas usadas estão registradas no Apêndice B. Os trechos de código do livro são idênticos aos arquivos do repositório, marcados com a tag `v1.0`.

**Existe versão impressa?**
[Informe aqui se o livro impresso estará à venda na Amazon e em qual loja.]

**[Botão] Quero o livro — R$ 49,90**
