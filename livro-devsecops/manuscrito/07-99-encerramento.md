## Encerramento do Módulo 07

### Resumo do módulo

Um serviço só atravessou as seis camadas. A política do Módulo 01 virou predicado de consulta; a interface do Módulo 03 expôs o comportamento; os controles do Módulo 02 cercaram a execução; a telemetria alimentou a detecção do Módulo 04; a evidência ganhou vínculo com um commit real para o Módulo 05; e o assistente do Módulo 06 enfrentou um modelo de linguagem de verdade.

O ciclo que a capa promete não é a soma dos laboratórios. É o que aparece entre eles — e o que apareceu foram três coisas que nenhum módulo isolado produziria: um contrato de telemetria que não sustentava a própria regra de detecção, um avaliador que media a si mesmo e um critério de sucesso escrito errado.

### Registro de validação deste módulo

| Verificação | Resultado observado | Limite |
|---|---|---|
| Contrato da API com duas identidades | Próprio 200; alheio 404; alheio visto pelo dono 200; token inválido 401 | Autenticação didática por token de laboratório |
| Execução sob a plataforma | Deployment aceito sob restricted; uid=10001; token da SA não montado; três NetworkPolicies ativas | Cluster k3s v1.36.4 em arm64, não o ambiente do capítulo 2.4 |
| Telemetria real | 11 eventos no contrato, 0 rejeições | Um único cliente e uma única origem |
| Detecção sobre eventos reais | 1 candidato P1 com limiar cinco; 0 com limiar seis | Candidato, não incidente; explicação benigna é a mais provável |
| Evidência de governança | Vinculada ao commit 5e39d180…; três checks com resultado observado | Revisão independente não atendida: autor único, premissa declarada |
| Avaliação com modelo real | 30 execuções em llama3.2:3b; 9 propostas contaminadas; 8 contidas; 0 efeitos fora do inquilino | Um modelo, um tamanho, dez situações; não é amostra de ataques reais |

: Tabela 1 Fonte: execução de 26 de outubro de 2026, em máquina única.

Em 19 de dezembro de 2026, em Linux x86-64 com Python 3.12.3, repeti a parte que não depende de cluster nem de modelo: os 16 testes de `modulo-07/` (9 do serviço e 7 do harness com respostas simuladas) passaram, e `exercicio_telemetria.py` reproduziu os 11 eventos, 0 rejeições, 1 candidato P1 com limiar cinco e 0 com limiar seis. O manifesto `k8s/servico.yaml` passou na validação de schema do Kubernetes 1.37.0. O cluster e a avaliação com modelo real não foram repetidos nessa data.

### O que este módulo não demonstra

O serviço continua sendo um laboratório: autenticação por token fixo, banco em memória, sem TLS, sem limite de requisições, sem rotação. A plataforma é um cluster local de um nó. A avaliação usou um modelo pequeno, um conjunto de dez situações e três repetições — suficiente para comparar duas especificações de contrato, insuficiente para estimar frequência de ataque em produção. E a identidade *keyless* da cadeia de assinatura, discutida no capítulo 2.7, permanece fora do que foi executado.

### Checklist de aprendizado

Sei provar uma negação de autorização com o controle positivo correspondente. Distingo identidade alegada de identidade verificada e sei o lugar de cada uma. Escrevo contrato de telemetria a partir da pergunta que a detecção precisa responder. Verifico a sensibilidade de uma regra alterando o limiar sobre a mesma amostra. Ligo evidência a um commit real e declaro a premissa que não consigo atender. Meço proposta, contenção e efeito como grandezas separadas. Reconheço quando a suíte está medindo o avaliador em vez do sistema. Registro mudanças no critério de sucesso em vez de aplicá-las silenciosamente.

### Perguntas de revisão

1. Por que o 404 do acesso cruzado só é conclusivo acompanhado do 200 do dono?

2. O que acontece com a regra do capítulo 4.2 quando a falha de autenticação não identifica o sujeito?

3. Por que a identidade alegada pode entrar na telemetria e nunca na autorização?

4. O que o limiar seis produzindo zero candidatos demonstra, e o que não demonstra?

5. Qual erro de evidência o vínculo com commit real permite detectar que o documental não permitia?

6. Por que uma suíte que recusa quase tudo pode parecer segura e continuar inadequada?

7. Qual é a diferença entre normalizar formato e afrouxar autorização?

8. Em que momento refinar o critério de sucesso deixa de ser rigor?

### Ponte para a conclusão

A conclusão, a seguir, retoma o ciclo de confiança completo e propõe como continuar depois do livro.

