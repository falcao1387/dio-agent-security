"""Exemplo didático de autenticação vulnerável a SQL Injection.

Este arquivo existe para estudo e comparação com app_segura.py.
Não utilize esta implementação em aplicações reais ou em produção.
"""

import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    cursor = conexao.cursor()

    # Vulnerabilidade intencional: os dados são inseridos diretamente na SQL.
    query = f"SELECT * FROM usuario WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."
