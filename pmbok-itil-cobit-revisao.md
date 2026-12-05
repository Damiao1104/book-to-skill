# PMBOK x ITIL x COBIT — Revisão de 1 hora para concurso

> Foco: **diferenciar os três**, decorar números e siglas, e não cair nas pegadinhas.

---

## 1. Tabela comparativa (1 página)

| Critério | **PMBOK** | **ITIL** | **COBIT** |
|---|---|---|---|
| **Para que serve** | Gerenciar **projetos** (temporários, resultado único) | Gerenciar **serviços** de TI (operação contínua) | **Governança** e gestão **corporativa de TI** |
| **Dono / mantenedor** | **PMI** (Project Management Institute) | **AXELOS / PeopleCert** (origem: OGC, Reino Unido) | **ISACA** |
| **Natureza** | **Guia de boas práticas** (não é metodologia) | **Biblioteca** de boas práticas (não é norma) | **Framework** de governança (não é metodologia) |
| **Versões em prova** | **PMBOK 6** (2017) e **PMBOK 7** (2021) | **ITIL v3/2011** e **ITIL 4** (2019) | **COBIT 5** (2012) e **COBIT 2019** |
| **Palavra-chave da estrutura** | **Processos / Áreas de conhecimento** (v6)<br>**Princípios / Domínios de desempenho** (v7) | **Práticas** (ITIL 4) / **Processos** (v3) | **Objetivos de governança e gestão** |
| **Números-chave da versão atual** | **12** princípios + **8** domínios de desempenho | **34** práticas, **7** princípios orientadores, **4** dimensões, **6** atividades da cadeia de valor | **40** objetivos, **5** domínios, **6+3** princípios, **7** componentes, **11** fatores de design |
| **Números-chave da versão anterior** | **49** processos, **5** grupos, **10** áreas | **5** livros (ciclo de vida), **26** processos | **5** princípios, **7** habilitadores, **37** processos |
| **Nível de atuação** | **Tático** (projeto) | **Tático/operacional** (serviço) | **Estratégico** (conselho/alta direção) |
| **Pergunta que responde** | "**Como** entregar este projeto?" | "**Como** entregar e sustentar serviços de valor?" | "**O quê** deve ser feito e quem decide?" |
| **Governança x Gestão** | Só gestão | Tem governança, mas foco em gestão | **Separa explicitamente** governança de gestão |
| **Norma ISO relacionada** | ISO **21500 / 21502** | ISO/IEC **20000** | ISO/IEC **38500** (governança de TI) |
| **Certificação do framework?** | Não (certifica pessoas: PMP) | Não certifica empresa; a **ISO 20000** certifica | Não (certifica pessoas) |

**Frase-resumo para fixar:**
- **COBIT = o quê** (governança, direção, cobrança de resultado)
- **ITIL = como** (serviços, operação do dia a dia)
- **PMBOK = como** (projetos, entrega pontual com início e fim)

---

## 2. PMBOK

### 2.1 Conceito
- Guia do **PMI**, publicado como **ANSI standard**.
- **Projeto** = esforço **temporário** para criar produto/serviço/resultado **exclusivo**.
- Hierarquia: **Portfólio** > **Programa** > **Projeto** > Subprojeto.
- **Não é metodologia** — é **conjunto de boas práticas**; deve ser **adaptado (tailoring)**.

### 2.2 Estrutura — PMBOK 6 (ainda muito cobrado)
- **5 grupos de processos**: **Iniciação, Planejamento, Execução, Monitoramento e Controle, Encerramento**
- **10 áreas de conhecimento**: **Integração, Escopo, Cronograma, Custos, Qualidade, Recursos, Comunicações, Riscos, Aquisições, Partes Interessadas**
- **49 processos**, distribuídos assim:

| Grupo | Nº de processos |
|---|---|
| Iniciação | **2** |
| Planejamento | **24** |
| Execução | **10** |
| Monitoramento e Controle | **12** |
| Encerramento | **1** |
| **Total** | **49** |

- Mudanças de nome na 6ª ed.: **Tempo → Cronograma**; **Recursos Humanos → Recursos**.

### 2.3 Estrutura — PMBOK 7
- Virada de chave: de **processos** para **princípios** e **entrega de valor**.
- **12 princípios**: Zelo (*stewardship*), Equipe, Partes interessadas, **Valor**, Pensamento sistêmico, Liderança, **Adaptação (tailoring)**, Qualidade, Complexidade, Risco, Adaptabilidade e resiliência, Mudança.
- **8 domínios de desempenho**: Partes interessadas; Equipe; **Abordagem de desenvolvimento e ciclo de vida**; Planejamento; Trabalho do projeto; Entrega; Medição; **Incerteza**.
- Traz **Sistema de Entrega de Valor**, **Modelos, Métodos e Artefatos** e o portal **PMIstandards+**.

### 2.4 Pontos mais cobrados
- **Termo de Abertura do Projeto (TAP / *Project Charter*)**: **autoriza formalmente** o projeto; quem assina/emite é o **patrocinador** (*sponsor*), **não** o gerente de projetos.
- **Declaração do escopo** ≠ **TAP**; **EAP/WBS** decompõe entregas (não atividades) — menor nível = **pacote de trabalho**.
- **Linha de base** (escopo + cronograma + custos) = **plano aprovado**.
- **Caminho crítico** = caminho mais **longo**, folga **zero**.
- **Valor agregado (EVM)**:
  - **IDC (CPI)** = **VA / CR** (EV/AC) — custo
  - **IDP (SPI)** = **VA / VP** (EV/PV) — prazo
  - **< 1 = ruim**; **> 1 = bom**
  - **VC (CV)** = VA − CR; **VPR (SV)** = VA − VP
- **Encerramento tem 1 único processo**: *Encerrar o projeto ou fase*.
- Ciclos de vida: **preditivo, iterativo, incremental, adaptativo (ágil), híbrido**.

> **Atenção: banca adora cobrar** — trocar PMBOK 6 por 7. Se a questão falar de **49 processos / 10 áreas / 5 grupos** é **PMBOK 6**. Se falar de **12 princípios / 8 domínios de desempenho** é **PMBOK 7**. **O PMBOK 7 NÃO tem áreas de conhecimento nem os 49 processos.**

---

## 3. ITIL

### 3.1 Conceito
- Biblioteca de boas práticas para **gerenciamento de serviços de TI (GSTI / ITSM)**.
- **Serviço** = meio de **habilitar a cocriação de valor** (ITIL 4), e não "entregar valor" sozinho.
- **Valor = Utilidade (*fit for purpose*) + Garantia (*fit for use*)**.
- **Não é certificável para empresas** — quem certifica organização é a **ISO/IEC 20000**.

### 3.2 Estrutura — ITIL v3 / 2011 (ainda aparece)
- **5 livros / estágios do ciclo de vida**:
  1. **Estratégia** de Serviço
  2. **Desenho** de Serviço
  3. **Transição** de Serviço
  4. **Operação** de Serviço
  5. **Melhoria Contínua** de Serviço (**MCS / CSI**) — envolve todas as demais
- **26 processos** + 4 funções (Central de Serviços, Gerenciamento Técnico, de Aplicativos e de Operações de TI).

### 3.3 Estrutura — ITIL 4 (versão atual)
- **SVS — Sistema de Valor de Serviço** (o "guarda-chuva"), composto por: **Princípios orientadores, Governança, Cadeia de Valor de Serviço, Melhoria Contínua e Práticas**.
- **CVS — Cadeia de Valor de Serviço: 6 atividades** (não é sequencial, é flexível):
  **Planejar, Melhorar, Engajar, Desenho e Transição, Obter/Construir, Entregar e Suportar**
  - **Planejar** e **Melhorar** atuam sobre **todas** as outras.
- **7 princípios orientadores**:
  1. **Foco no valor**
  2. **Comece onde você está**
  3. **Progrida iterativamente com feedback**
  4. **Colabore e promova visibilidade**
  5. **Pense e trabalhe holisticamente**
  6. **Mantenha simples e prático**
  7. **Otimize e automatize**
- **4 dimensões** do gerenciamento de serviços:
  **Organizações e Pessoas; Informação e Tecnologia; Parceiros e Fornecedores; Fluxos de Valor e Processos**
- **34 práticas** (ITIL 4 trocou "processos" por **práticas**):
  - **14** práticas de **gerenciamento geral**
  - **17** práticas de **gerenciamento de serviço**
  - **3** práticas de **gerenciamento técnico**

### 3.4 Pontos mais cobrados
- **Incidente** = interrupção **não planejada** ou redução da qualidade de um serviço.
- **Problema** = **causa** (ou causa potencial) de **um ou mais incidentes**.
- **Erro conhecido** = problema **com causa raiz documentada** e solução de contorno (*workaround*).
- **Requisição de serviço** ≠ incidente (é demanda **normal e planejada** do usuário).
- **Gerenciamento de Mudança Habilitada** — 3 tipos: **padrão, normal, emergencial**.
  - ITIL 4 usa **autoridade de mudança**; o **CAB** é vocabulário do **v3**.
- **Acordos**: **SLA** (com o cliente), **OLA** (interno, entre áreas), **UC** (contrato de apoio com fornecedor externo).
- **Central de Serviços (*Service Desk*)**: **ponto único de contato (SPOC)** — no v3 é **função**, no ITIL 4 é **prática**.
- **Modelo de melhoria contínua — 7 passos**: Qual é a visão? Onde estamos agora? Onde queremos estar? Como chegamos lá? Agir. Chegamos lá? Como mantemos o impulso?
- **CMDB / SKMS**: base de configuração e base de conhecimento de serviço.

> **Atenção: banca adora cobrar** — chamar de "**processos**" o que no ITIL 4 são "**práticas**", e cobrar **estágios do ciclo de vida do v3** como se fossem **atividades da cadeia de valor do ITIL 4**. "**Estratégia de Serviço**" **NÃO** é atividade da cadeia de valor.

---

## 4. COBIT

### 4.1 Conceito
- Framework da **ISACA** para **governança e gestão de TI corporativa** (*Enterprise Governance of IT — EGIT*).
- Foco em **alinhar TI ao negócio**, **gerar valor** e **controlar riscos**; é **agnóstico** (não diz "como", diz "o quê").
- Público-alvo: **conselho de administração e alta direção**.
- Também **não é metodologia** — é **modelo de referência**.

### 4.2 Estrutura — COBIT 5 (cai por comparação)
- **5 princípios**:
  1. Atender às **necessidades das partes interessadas**
  2. Cobrir a organização **de ponta a ponta**
  3. Aplicar um **framework único e integrado**
  4. Permitir uma **abordagem holística**
  5. **Distinguir governança da gestão**
- **7 habilitadores**; **37 processos**; **17 metas corporativas** e **17 metas de TI**.
- Capacidade de processo baseada na **ISO/IEC 15504 (níveis 0 a 5)**.

### 4.3 Estrutura — COBIT 2019 (versão atual)
- **6 princípios do SISTEMA de governança**:
  1. **Fornecer valor** às partes interessadas
  2. **Abordagem holística**
  3. **Sistema de governança dinâmico**
  4. **Governança distinta da gestão**
  5. **Adaptado às necessidades da empresa**
  6. **Sistema de governança de ponta a ponta**
- **3 princípios do FRAMEWORK de governança**:
  1. Baseado em **modelo conceitual**
  2. **Aberto e flexível**
  3. **Alinhado a padrões principais** (ITIL, PMBOK, ISO, etc.)
- **7 componentes** do sistema de governança (antes "habilitadores"):
  **Processos; Estruturas organizacionais; Princípios, políticas e procedimentos; Informação; Cultura, ética e comportamento; Pessoas, habilidades e competências; Serviços, infraestrutura e aplicativos**
- **11 fatores de design** (*design factors*) — ex.: estratégia da empresa, metas, perfil de risco, questões de TI, modelo de sourcing, métodos de implementação de TI...
- **Áreas de foco** (*focus areas*): temas específicos — ex.: **DevOps, segurança cibernética, nuvem, pequenas e médias empresas, risco**.
- **40 objetivos de governança e gestão em 5 domínios**:

| Domínio | Significado | Nº de objetivos | Natureza |
|---|---|---|---|
| **EDM** | **A**valiar, **D**irigir e **M**onitorar (*Evaluate, Direct, Monitor*) | **5** | **GOVERNANÇA** |
| **APO** | **A**linhar, **P**lanejar e **O**rganizar | **14** | Gestão |
| **BAI** | **C**onstruir, **A**dquirir e **I**mplementar (*Build, Acquire, Implement*) | **11** | Gestão |
| **DSS** | **E**ntregar, **S**erviços e **S**uporte (*Deliver, Service, Support*) | **6** | Gestão |
| **MEA** | **M**onitorar, **A**valiar e **A**nalisar (*Monitor, Evaluate, Assess*) | **4** | Gestão |
| **Total** | — | **40** | 5 gov. + 35 gestão |

- **Cascata de objetivos (*goals cascade*)** no COBIT 2019: **necessidades das partes interessadas → 13 metas corporativas → 13 metas de alinhamento → objetivos de governança e gestão**.
- Medição:
  - **Níveis de capacidade (0 a 5)** → por **objetivo/processo** (base **CMMI**)
  - **Níveis de maturidade (0 a 5)** → por **área de foco** (conjunto de processos)
- Lema conceitual: **governança = EDM** (avalia, dirige, monitora); **gestão = PBRM** (planeja, constrói, executa, monitora).

### 4.4 Pontos mais cobrados
- Diferença **governança x gestão** (é a questão campeã): **governança decide e monitora (conselho)**; **gestão planeja, constrói, executa e monitora (executivos)**.
- **Só o EDM é governança.** Os outros 4 domínios são gestão.
- Contagem de objetivos por domínio: **5 / 14 / 11 / 6 / 4 = 40**.
- COBIT 2019 **não** é certificável para a organização.
- **COBIT trata de controle e direção; ITIL trata de execução de serviços** — são **complementares**, não concorrentes.

> **Atenção: banca adora cobrar** — misturar **COBIT 5** com **COBIT 2019**: **5 princípios / 7 habilitadores / 37 processos** é **COBIT 5**; **6+3 princípios / 7 componentes / 40 objetivos / 11 fatores de design** é **COBIT 2019**.

---

## 5. Tabela de pegadinhas — o que a banca troca para confundir

| # | Pegadinha | Como a banca escreve (ERRADO) | Correto |
|---|---|---|---|
| 1 | Natureza do framework | "PMBOK é uma **metodologia** de gerenciamento de projetos" | É **guia de boas práticas** (ITIL e COBIT também **não** são metodologias) |
| 2 | Finalidade trocada | "O **ITIL** é um framework de **governança** corporativa de TI" | Governança = **COBIT**; ITIL = **serviços** |
| 3 | Finalidade trocada | "O **COBIT** define processos de **gerenciamento de serviços** de TI" | Serviços = **ITIL**; COBIT = **governança** |
| 4 | Vocabulário da estrutura | "**áreas de conhecimento** do ITIL" / "**práticas** do PMBOK" | **Áreas de conhecimento = PMBOK 6**; **práticas/dimensões = ITIL 4**; **domínios/componentes = COBIT** |
| 5 | Versão do PMBOK | "O PMBOK **7** possui 49 processos e 10 áreas de conhecimento" | Isso é **PMBOK 6**. O 7 tem **12 princípios e 8 domínios de desempenho** |
| 6 | Processos por grupo | "Planejamento tem **10** processos e Execução **24**" | **Planejamento 24**, **Execução 10** (invertido!) |
| 7 | Encerramento | "O grupo Encerramento possui **2** processos" | Possui **1** |
| 8 | Quem autoriza o projeto | "O **gerente de projetos** emite o termo de abertura" | Emite/autoriza o **patrocinador**; o GP é **nomeado** nele |
| 9 | ITIL: processo x prática | "O ITIL 4 define **26 processos**" | **26 processos = v3**. ITIL 4 = **34 práticas** |
| 10 | Cadeia de valor x ciclo de vida | "Estratégia de Serviço é atividade da **cadeia de valor**" | Cadeia de valor (ITIL 4): **Planejar, Melhorar, Engajar, Desenho e Transição, Obter/Construir, Entregar e Suportar** |
| 11 | Incidente x problema | "**Incidente** é a **causa** de um ou mais **problemas**" | Invertido: **problema** é a causa de **incidentes** |
| 12 | Requisição x incidente | "Pedido de novo acesso é um **incidente**" | É **requisição de serviço** (demanda planejada) |
| 13 | SLA x OLA x UC | "**OLA** é o acordo firmado com o **cliente**" | **SLA** = cliente; **OLA** = interno; **UC** = fornecedor externo |
| 14 | Valor no ITIL 4 | "O serviço **entrega** valor ao cliente" | **Cocria** valor (provedor + consumidor) |
| 15 | Governança x gestão (COBIT) | "O domínio **MEA** é de governança" | **Só EDM é governança**. MEA é **gestão** |
| 16 | Siglas EDM x MEA | "EDM = Monitorar, Avaliar e Analisar" | **EDM = Avaliar, Dirigir e Monitorar**; **MEA = Monitorar, Avaliar e Analisar** |
| 17 | Versão do COBIT | "O COBIT **2019** possui **5 princípios** e **37 processos**" | Isso é **COBIT 5**. O 2019 tem **6+3 princípios** e **40 objetivos** |
| 18 | Habilitadores x componentes | "Os **7 habilitadores** do COBIT 2019" | COBIT 2019 = **7 componentes**; habilitadores = **COBIT 5** |
| 19 | Contagem de objetivos | "APO tem **13** objetivos" (número do COBIT 5) | COBIT 2019: **APO = 14** e **MEA = 4** |
| 20 | Certificação | "Organizações podem se certificar em **ITIL**" | Quem certifica organização é a **ISO/IEC 20000**; ITIL certifica **pessoas** |
| 21 | Nº de princípios | Trocar os três | **PMBOK 7 = 12**; **ITIL 4 = 7**; **COBIT 2019 = 6** (sistema) **+ 3** (framework) |
| 22 | ISO relacionada | "COBIT se relaciona à ISO **20000**" | **COBIT → ISO/IEC 38500**; **ITIL → ISO/IEC 20000**; **PMBOK → ISO 21500/21502** |

---

## 6. 10 questões estilo concurso

### PMBOK

**1. (C/E)** O Guia PMBOK, em sua 6ª edição, organiza **49 processos** distribuídos em **5 grupos de processos** e **10 áreas de conhecimento**, sendo o grupo de Planejamento o que concentra o maior número de processos.

( ) Certo  ( ) Errado

---

**2.** Assinale a alternativa que **NÃO** corresponde a uma área de conhecimento do Guia PMBOK 6ª edição:

a) Gerenciamento da Integração do Projeto
b) Gerenciamento do Cronograma do Projeto
c) Gerenciamento dos Recursos do Projeto
d) Gerenciamento dos Serviços do Projeto
e) Gerenciamento das Partes Interessadas do Projeto

---

**3.** O Guia PMBOK 7ª edição promoveu mudança significativa de abordagem em relação à edição anterior. Essa edição está estruturada em:

a) 5 grupos de processos e 10 áreas de conhecimento
b) 12 princípios de gerenciamento de projetos e 8 domínios de desempenho
c) 7 princípios orientadores e 4 dimensões
d) 6 princípios do sistema de governança e 40 objetivos
e) 49 processos e 12 princípios

---

### ITIL

**4.** Segundo o ITIL 4, a Cadeia de Valor de Serviço é composta por seis atividades. Assinale a opção que **NÃO** é uma dessas atividades:

a) Planejar
b) Engajar
c) Estratégia de Serviço
d) Obter/Construir
e) Entregar e Suportar

---

**5. (C/E)** De acordo com o ITIL, um **incidente** é definido como a causa, ou causa potencial, de um ou mais **problemas**.

( ) Certo  ( ) Errado

---

**6.** As quatro dimensões do gerenciamento de serviços, segundo o ITIL 4, são:

a) Estratégia, Desenho, Transição e Operação
b) Organizações e Pessoas; Informação e Tecnologia; Parceiros e Fornecedores; Fluxos de Valor e Processos
c) Processos; Estruturas Organizacionais; Informação; Cultura
d) Pessoas, Processos, Produtos e Parceiros
e) Utilidade, Garantia, Valor e Resultado

---

### COBIT

**7.** No COBIT 2019, os objetivos de governança e gestão estão distribuídos em cinco domínios. O domínio que agrupa os objetivos de **governança** é:

a) APO — Alinhar, Planejar e Organizar
b) BAI — Construir, Adquirir e Implementar
c) DSS — Entregar, Serviços e Suporte
d) MEA — Monitorar, Avaliar e Analisar
e) EDM — Avaliar, Dirigir e Monitorar

---

**8. (C/E)** O COBIT 2019 substituiu a nomenclatura dos **7 habilitadores** do COBIT 5 pela de **7 componentes** do sistema de governança, mantendo a quantidade de elementos.

( ) Certo  ( ) Errado

---

**9.** O COBIT 2019 define **40 objetivos de governança e gestão**. A distribuição correta por domínio é:

a) EDM 5, APO 13, BAI 10, DSS 6, MEA 3
b) EDM 5, APO 14, BAI 11, DSS 6, MEA 4
c) EDM 4, APO 14, BAI 11, DSS 7, MEA 4
d) EDM 5, APO 14, BAI 10, DSS 7, MEA 4
e) EDM 6, APO 13, BAI 11, DSS 6, MEA 4

---

**10.** Sobre os princípios do COBIT 2019, é correto afirmar que o framework apresenta:

a) 5 princípios do sistema de governança e 7 do framework de governança
b) 6 princípios do sistema de governança e 3 do framework de governança
c) 7 princípios orientadores e 4 dimensões
d) 12 princípios e 8 domínios de desempenho
e) 3 princípios do sistema de governança e 6 do framework de governança

---

## Gabarito comentado

**1 — CERTO.**
PMBOK 6: **49 processos**, **5 grupos**, **10 áreas**. Distribuição: Iniciação **2**, Planejamento **24**, Execução **10**, Monitoramento e Controle **12**, Encerramento **1**. Planejamento é de fato o maior.
> *Pegadinha evitada:* a banca inverte Planejamento (24) com Execução (10), ou troca para PMBOK 7.

---

**2 — Letra D.**
Não existe "Gerenciamento dos **Serviços** do Projeto". As 10 áreas são: **Integração, Escopo, Cronograma, Custos, Qualidade, Recursos, Comunicações, Riscos, Aquisições, Partes Interessadas**.
> *"Serviços" é vocabulário de **ITIL**, inserido para confundir. Lembre também: na 6ª ed., **Tempo → Cronograma** e **RH → Recursos**.*

---

**3 — Letra B.**
PMBOK 7 = **12 princípios** + **8 domínios de desempenho**, com foco em **entrega de valor**.
- (a) é PMBOK **6**
- (c) é **ITIL 4**
- (d) é **COBIT 2019**
> **Atenção: banca adora cobrar** a diferença PMBOK 6 x 7. O 7 **abandonou** áreas de conhecimento e os 49 processos.

---

**4 — Letra C.**
"**Estratégia de Serviço**" é **estágio do ciclo de vida do ITIL v3**, não atividade da cadeia de valor.
As **6 atividades** do ITIL 4: **Planejar, Melhorar, Engajar, Desenho e Transição, Obter/Construir, Entregar e Suportar**.
> *Mnemônico:* **PM-E-DOE** → **P**lanejar, **M**elhorar, **E**ngajar, **D**esenho e transição, **O**bter/construir, **E**ntregar e suportar.

---

**5 — ERRADO.**
Está **invertido**. O **problema** é a causa (ou causa potencial) de um ou mais **incidentes**. O **incidente** é a interrupção **não planejada** de um serviço ou a redução de sua qualidade.
> *Quando a causa raiz está documentada com solução de contorno, tem-se um **erro conhecido**.*

---

**6 — Letra B.**
**4 dimensões**: **Organizações e Pessoas; Informação e Tecnologia; Parceiros e Fornecedores; Fluxos de Valor e Processos**.
- (a) são os **5 estágios do v3** (falta Melhoria Contínua)
- (c) são **componentes do COBIT 2019**
> *Mnemônico:* **O-I-P-F** → **O**rganizações, **I**nformação, **P**arceiros, **F**luxos.

---

**7 — Letra E.**
**EDM (Avaliar, Dirigir e Monitorar)** é o **único** domínio de **governança**, com **5** objetivos. APO, BAI, DSS e MEA são de **gestão** (**35** objetivos).
> *Pegadinha clássica:* oferecer **MEA** por conter "Monitorar" e "Avaliar". Governança = **EDM**; o MEA é gestão.

---

**8 — CERTO.**
COBIT 5 tinha **7 habilitadores**; COBIT 2019 renomeou para **7 componentes do sistema de governança** (processos; estruturas organizacionais; princípios, políticas e procedimentos; informação; cultura, ética e comportamento; pessoas, habilidades e competências; serviços, infraestrutura e aplicativos). A **quantidade (7) se manteve**.
> *Se a questão disser "**7 habilitadores do COBIT 2019**", está **errada** — é vocabulário do COBIT 5.*

---

**9 — Letra B.**
**EDM 5 + APO 14 + BAI 11 + DSS 6 + MEA 4 = 40**.
> A letra (a) é a distribuição do **COBIT 5** (**37 processos**: EDM 5, APO 13, BAI 10, DSS 6, MEA 3). **Memorize os dois conjuntos** — a banca mistura.

---

**10 — Letra B.**
COBIT 2019: **6 princípios do sistema de governança** + **3 princípios do framework de governança**.
- (a) e (e) invertem os números
- (c) é **ITIL 4**
- (d) é **PMBOK 7**
> *Os 6 do sistema:* valor às partes interessadas; abordagem holística; sistema dinâmico; **governança distinta da gestão**; adaptado às necessidades; ponta a ponta.

---

## Checklist final — "Se você souber isso, está pronto"

- [ ] **1.** Dizer em uma frase para que serve cada um: **COBIT = governança (o quê)**, **ITIL = serviços (como operar)**, **PMBOK = projetos (como entregar)** — e que **nenhum dos três é metodologia**.
- [ ] **2.** **PMBOK 6**: **5 grupos / 10 áreas / 49 processos**, com Planejamento **24** e Encerramento **1** — contra **PMBOK 7**: **12 princípios / 8 domínios de desempenho**.
- [ ] **3.** As **10 áreas de conhecimento** do PMBOK 6 de cor, e que o **TAP é emitido pelo patrocinador**.
- [ ] **4.** **ITIL 4**: **34 práticas (14 geral + 17 serviço + 3 técnico)**, **7 princípios orientadores**, **4 dimensões**, **6 atividades da cadeia de valor** — contra **v3**: **5 livros / 26 processos**.
- [ ] **5.** Distinguir **incidente x problema x erro conhecido x requisição**, e **SLA x OLA x UC**.
- [ ] **6.** **COBIT 2019**: **6 + 3 princípios**, **7 componentes**, **11 fatores de design**, **40 objetivos** em **EDM 5 / APO 14 / BAI 11 / DSS 6 / MEA 4** — contra **COBIT 5**: **5 princípios / 7 habilitadores / 37 processos**.
- [ ] **7.** Que **somente o EDM é governança** e que **EDM = Avaliar, Dirigir e Monitorar**, enquanto **MEA = Monitorar, Avaliar e Analisar** (gestão).
