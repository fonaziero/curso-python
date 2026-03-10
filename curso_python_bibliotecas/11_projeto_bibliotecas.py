# Modulo Bibliotecas - Licao 11: Projeto final (versao exercicio)
# Tema: Dashboard simples de despesas
# Objetivo: integrar pandas, sqlite3, matplotlib e json.
# CONCEITOS PRATICADOS: pandas, sqlite3, matplotlib, json, funcoes, pipeline de dados
#
# Importante:
# - Este arquivo esta sem a solucao pronta.
# - Complete os TODOs.
# - A versao resolvida esta em: 11_projeto_bibliotecas_resolvido.py

import json
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

BANCO = "despesas_dashboard.db"
ARQUIVO_RESUMO = "resumo_dashboard.json"


def criar_tabela():
    # TODO: criar tabela despesas (id, categoria, valor)
    pass


def inserir_despesa(categoria, valor):
    # TODO: inserir despesa no banco
    pass


def carregar_despesas_df():
    # TODO: retornar DataFrame com as despesas
    pass


def mostrar_resumo(df):
    # TODO: mostrar total, media e total por categoria
    pass


def gerar_grafico(df):
    # TODO: gerar grafico de barras por categoria
    pass


def salvar_resumo_json(df):
    # TODO: salvar resumo no arquivo JSON
    pass


# TODO:
# 1) criar tabela
# 2) inserir dados de exemplo
# 3) carregar DataFrame
# 4) mostrar resumo
# 5) gerar grafico
# 6) salvar resumo json
