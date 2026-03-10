# Modulo Bibliotecas - Licao 7: sqlite3 basico
# Objetivo: criar banco local simples com SQL.

import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS produtos (id INTEGER PRIMARY KEY, nome TEXT, preco REAL)")
cursor.execute("INSERT INTO produtos (nome, preco) VALUES (?, ?)", ("Mouse", 89.9))
cursor.execute("INSERT INTO produtos (nome, preco) VALUES (?, ?)", ("Teclado", 120.0))

conexao.commit()

cursor.execute("SELECT id, nome, preco FROM produtos")
linhas = cursor.fetchall()

for linha in linhas:
    print(linha)

conexao.close()

# CONCEITOS PRATICADOS: sqlite3, SQL basico, conexao e consulta
# EXERCICIOS
# 1) Crie tabela clientes (id, nome, email).
# 2) Insira 2 clientes.
# 3) Liste clientes ordenados por nome.
