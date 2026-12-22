# Amostra SEGURA: as mesmas operacoes com parametros e sem shell.
import subprocess


def consulta(conexao, entrada):
    return conexao.execute("SELECT id FROM pedidos WHERE id = ?", (entrada,))


def busca(conexao, usuario, termo):
    # A f-string monta o VALOR do parametro, nao a estrutura SQL.
    return conexao.execute(
        "SELECT id FROM pedidos WHERE proprietario = ? AND descricao LIKE ?",
        (usuario, f"%{termo}%"),
    )


def comando(arquivo):
    return subprocess.run(["wc", "-l", "--", arquivo], check=True)
