# Módulo 5 — governança e evidência

```bash
python3 -m unittest discover -s tests -v      # 34 testes
python3 governanca.py dados --saida resultado-base --servico pedidos \
  --inicio 2026-10-01T00:00:00Z --fim 2026-10-08T00:00:00Z \
  --avaliado-em 2026-10-22T12:00:00Z          # retorno 1 esperado
```

Retorno 0: tudo no escopo atende ao critério local. Retorno 1: relatório concluído
com desvios, inconclusivos ou escopo vazio. Retorno 2: execução não concluída.
Os modelos em `modelos/` são para trabalho humano; o verificador não os consome.
