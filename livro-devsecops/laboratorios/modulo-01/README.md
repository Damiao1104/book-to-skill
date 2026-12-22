# Módulo 1 — política de autorização de pedidos

```bash
python3 -m unittest discover -s tests -v          # esperado: Ran 9 tests ... OK
bash instalar-gitleaks.sh "$HOME/.local/bin"      # baixa a v8.30.1 e confere o SHA-256
"$HOME/.local/bin/gitleaks" git --redact --no-banner --log-opts=--all .
"$HOME/.local/bin/gitleaks" dir --redact --no-banner .
```

Premissa: a identidade recebida por `consultar_pedido` já foi autenticada.
Fora do escopo: autenticação, HTTP, limites de requisição, canais laterais de tempo.
Para usar o CI, copie esta pasta para a raiz de um repositório seu.
