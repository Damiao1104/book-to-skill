# MÓDULO 07 – O ciclo completo

Os seis primeiros módulos constroem percursos de autorização, infraestrutura, aplicação, telemetria, governança e fronteira determinística. Cada um tem seu contrato de verificação. Este módulo registra a integração em um serviço único e apresenta os resultados originais, com seus limites.

Este módulo fecha essa lacuna com uma aplicação só. O mesmo serviço de pedidos nasce com a política do Módulo 01, ganha a interface do Módulo 03, executa sob os controles do Módulo 02, emite a telemetria que o Módulo 04 consome, produz a evidência que o Módulo 05 confere e recebe, à frente, o assistente do Módulo 06 — desta vez diante de um modelo de linguagem real.

A diferença de método importa mais que a de escopo. Nos módulos anteriores, cada laboratório define seu próprio contrato e o cumpre. Aqui, os contratos precisam **encaixar**. É no encaixe que aparecem os problemas que nenhum laboratório isolado revela — e três deles, descritos adiante, só existem porque as peças foram postas juntas.

### Objetivos de aprendizagem

Construir um serviço que satisfaça, ao mesmo tempo, requisitos de autorização, de execução contida, de telemetria e de evidência. Reconhecer o que um contrato de telemetria precisa conter para sustentar uma regra de detecção. Distinguir identidade **alegada** e identidade **verificada**, e saber para que serve cada uma. Vincular evidência de mudança a um commit real, e não a um documento declarado. Avaliar um assistente diante de um modelo real, medindo proposta, contenção e efeito separadamente. Escrever uma definição de sucesso antes de medir — e reconhecer quando ela estava errada.

### Premissas do laboratório

Tudo foi executado em uma máquina só: Docker Desktop em `linux/arm64`, cluster k3s v1.36.4 criado por k3d, Python 3.12 e um modelo de linguagem local servido por Ollama. Nenhum serviço externo foi contatado, nenhuma credencial real foi usada e nenhum dado saiu do host. Os tokens são de laboratório e estão declarados no manifesto. Essa execução é de 26 de outubro de 2026. O código está na pasta `modulo-07/` do repositório do livro; em dezembro de 2026 repeti, em Linux x86-64, tudo o que não depende do cluster nem do modelo: os 16 testes e o exercício de telemetria, com os mesmos números. Cada capítulo indica qual das duas execuções sustenta o que afirma.
