# Imagem da API: so os wheels do lockfile, usuario 10001, sem fixtures.
# Antes do build, baixe os wheels no host (veja o README):
#   python -m pip download --require-hashes --only-binary=:all: -r requirements.lock -d wheelhouse
ARG BASE_IMAGE
FROM ${BASE_IMAGE}
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /app
COPY requirements.lock /app/
COPY wheelhouse /wheelhouse
RUN python -m pip install --no-index --find-links=/wheelhouse \
      --require-hashes -r /app/requirements.lock
COPY --chown=10001:10001 app.py rodar-lab.py /app/
USER 10001:10001
ENV LAB_HOST=0.0.0.0 LAB_BANCO=/tmp/pedidos-lab.sqlite3
EXPOSE 18082
CMD ["python", "/app/rodar-lab.py"]
