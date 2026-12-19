# Módulo 7 — o ciclo completo

```bash
python3 -m unittest discover -s tests -v      # 16 testes
python3 exercicio_telemetria.py               # serviço real -> detector do Módulo 4
```

Avaliação com modelo local (requer Ollama em 127.0.0.1:11434 e o modelo baixado):

```bash
python3 avaliar_llm.py situacoes.json --modelo llama3.2:3b --repeticoes 3 --saida bruto.jsonl
```

`bruto.jsonl` contém respostas do modelo: guarde com acesso controlado.
`k8s/servico.yaml` reaproveita os controles do Módulo 2 no namespace `livro-m7`.
