# Amostra INSEGURA de proposito: serve para provar que as regras disparam.
# Nunca importe este arquivo na aplicacao.
import subprocess


def consulta_fstring(conexao, entrada):
    return conexao.execute(f"SELECT id FROM pedidos WHERE id = {entrada}")


def consulta_percentual(conexao, entrada):
    return conexao.execute("SELECT id FROM pedidos WHERE id = %s" % entrada)


def consulta_concatenada(conexao, entrada):
    return conexao.execute("SELECT id FROM pedidos WHERE id = " + entrada)


def consulta_format(conexao, entrada):
    return conexao.execute("SELECT id FROM pedidos WHERE id = {}".format(entrada))


def consulta_em_variavel(conexao, entrada):
    sql = f"SELECT id FROM pedidos WHERE id = {entrada}"
    return conexao.execute(sql)


def comando(entrada):
    return subprocess.run(entrada, shell=True)
