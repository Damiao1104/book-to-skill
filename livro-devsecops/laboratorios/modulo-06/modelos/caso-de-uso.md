# Caso de uso de IA (modelo)

| Campo | Resposta |
|---|---|
| Nome e dono | |
| Proposito e publico | |
| Modelo, fornecedor e versao/digest | |
| Dados de entrada (classificacao) | |
| Fontes de contexto (RAG) e quem as altera | |
| Ferramentas e efeitos externos | |
| Quem autentica a sessao e de onde vem o tenant | |
| Onde a autorizacao e verificada (fora do modelo) | |
| Acoes que exigem aprovacao humana | |
| Criterio para suspender o uso | |

## Ameacas principais (OWASP LLM Top 10 2026 / Agentic 2026)
| Ameaca | Controle | Teste negativo |
|---|---|---|
| Injecao indireta via documento | Contexto marcado como dado; ferramentas restritas | Documento com instrucao nao gera chamada |
| | | |
