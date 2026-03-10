# Modulo Bibliotecas - Licao 11: Projeto final (resolvido)
# Tema: Dashboard simples de despesas

import json
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

BANCO = "despesas_dashboard.db"
ARQUIVO_RESUMO = "resumo_dashboard.json"


def criar_tabela():
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS despesas (id INTEGER PRIMARY KEY, categoria TEXT, valor REAL)"
    )
    conexao.commit()
    conexao.close()


def inserir_despesa(categoria, valor):
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO despesas (categoria, valor) VALUES (?, ?)", (categoria, valor))
    conexao.commit()
    conexao.close()


def carregar_despesas_df():
    conexao = sqlite3.connect(BANCO)
    df = pd.read_sql_query("SELECT categoria, valor FROM despesas", conexao)
    conexao.close()
    return df


def mostrar_resumo(df):
    if df.empty:
        print("Sem dados para resumo")
        return

    print("Total geral:", df["valor"].sum())
    print("Media geral:", df["valor"].mean())
    print("Total por categoria:")
    print(df.groupby("categoria")["valor"].sum())


def gerar_grafico(df):
    if df.empty:
        return

    totais = df.groupby("categoria")["valor"].sum()
    totais.plot(kind="bar", title="Despesas por categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Valor")
    plt.tight_layout()
    plt.show()


def salvar_resumo_json(df):
    if df.empty:
        resumo = {"total": 0, "media": 0, "por_categoria": {}}
    else:
        por_categoria = df.groupby("categoria")["valor"].sum().to_dict()
        resumo = {
            "total": float(df["valor"].sum()),
            "media": float(df["valor"].mean()),
            "por_categoria": {k: float(v) for k, v in por_categoria.items()},
        }

    with open(ARQUIVO_RESUMO, "w", encoding="utf-8") as arquivo:
        json.dump(resumo, arquivo, ensure_ascii=False, indent=2)

    print("Resumo salvo em", ARQUIVO_RESUMO)


criar_tabela()

# Dados de exemplo
inserir_despesa("Alimentacao", 120.0)
inserir_despesa("Transporte", 80.0)
inserir_despesa("Alimentacao", 60.0)
inserir_despesa("Lazer", 150.0)

df = carregar_despesas_df()
print(df)

mostrar_resumo(df)
gerar_grafico(df)
salvar_resumo_json(df)
