# Módulo 4 — operações de segurança

```bash
python3 gerar-eventos.py
python3 -m unittest discover -s tests -v      # 42 testes
python3 secops.py eventos-ficticios.jsonl --saida resultado-base \
  --inicio 2026-10-22T10:00:00Z --fim 2026-10-22T10:20:00Z
python3 secops.py eventos-ficticios.jsonl --saida resultado-limiar6 \
  --inicio 2026-10-22T10:00:00Z --fim 2026-10-22T10:20:00Z --limiar 6
python3 executar_restauracao.py
sigma check regras/sigma/                     # opcional (sigma-cli)
```

Esperado no cenário-base: 19 linhas, 14 eventos únicos, 13 no recorte, 1 duplicata,
4 rejeições, 1 fora do período, 2 candidatos (P1 e P2). Com limiar 6, zero.
As regras Sigma usam correlação (`event_count`, `temporal_ordered`) do Sigma 2.0.
