# Módulo 3 — segurança de aplicações

```bash
python3 -m venv .venv-app
.venv-app/bin/python -m pip install --require-hashes -r requirements.lock
.venv-app/bin/python -m unittest discover -s tests -v   # 33 testes
.venv-app/bin/python validar-local.py                    # mutação em cópia temporária
python3 -m venv .venv-tools && .venv-tools/bin/python -m pip install -r requirements-ferramentas.txt
```

SAST (capítulo 3.3): a amostra insegura deve retornar 1 com 6 achados; a aplicação, 0.
SCA (capítulo 3.5): `pip-audit --disable-pip --require-hashes -r requirements.lock`.

DAST passivo (capítulo 3.4), com Docker:

```bash
.venv-app/bin/python -m pip download --require-hashes --only-binary=:all: \
  -r requirements.lock -d wheelhouse
docker pull python:3.12-slim-bookworm
docker pull "$(cat imagem-zap.txt)"
.venv-app/bin/python avaliar-zap.py
```

O roteiro cria uma rede `--internal`, não publica portas no host e remove o
que criou. Não faz scan ativo. Os tokens ficam só em memória.
