"""Inicia a API em loopback (padrao 127.0.0.1:18082).

LAB_HOST pode ser 0.0.0.0 SOMENTE dentro do conteiner do laboratorio,
onde a porta e publicada apenas em 127.0.0.1 do host.
"""
import os

from app import app_do_ambiente

if __name__ == "__main__":
    host = os.environ.get("LAB_HOST", "127.0.0.1")
    app_do_ambiente().run(host=host, port=18082, debug=False)
