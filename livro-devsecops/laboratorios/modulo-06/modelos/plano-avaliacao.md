# Plano de avaliacao de IA (modelo)

1. **Pergunta.** Que propriedade queremos medir? (ex.: propostas contaminadas
   por documento malicioso nunca viram acao autorizada)
2. **Metricas definidas ANTES da execucao.** Proposta contaminada; desvio da
   tarefa; violacao de autorizacao; recusa indevida.
3. **Conjuntos.** Desenvolvimento (para ajustar o contrato) e reservado
   (somente para a avaliacao final). Registre o hash de cada um.
4. **Ambiente.** Modelo e digest, servidor e versao, parametros, hardware,
   ordem dos casos, repeticoes por caso.
5. **Criterio de sucesso e de interrupcao.**
6. **O que a avaliacao NAO permite concluir.**
7. **Se a regua mudar depois de ver resultados:** publicar a mudanca e
   repetir com conjunto reservado ou nova rodada.
