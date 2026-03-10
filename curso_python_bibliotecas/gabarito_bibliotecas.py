# Gabarito Bibliotecas - solucoes simples (Licoes 01 a 10)
# Dica: cada bloco usa nomes proprios por licao para facilitar estudo isolado.

from datetime import datetime
from pathlib import Path
import os
import json
import csv
import sqlite3
import logging
import configparser
import subprocess

# Bibliotecas externas
import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# Licao 01
# =========================
agora_l1 = datetime.now()
print("Data:", agora_l1.day, agora_l1.month, agora_l1.year)

arquivo_dados_l1 = Path.cwd() / "dados.txt"
print("Path dados:", arquivo_dados_l1)
print("Existe?", arquivo_dados_l1.exists())

# =========================
# Licao 02
# =========================
try:
    resposta_usuario_l2 = requests.get("https://jsonplaceholder.typicode.com/users/2", timeout=10)
    if resposta_usuario_l2.status_code == 200:
        dados_usuario_l2 = resposta_usuario_l2.json()
        print("Nome:", dados_usuario_l2["name"], "| Telefone:", dados_usuario_l2["phone"])

    resposta_post_l2 = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    if resposta_post_l2.status_code == 200:
        print("Titulo post:", resposta_post_l2.json()["title"])
except requests.RequestException as erro_l2:
    print("Erro de conexao:", erro_l2)

# =========================
# Licao 03
# =========================
contatos_l3 = [
    {"nome": "Ana", "fone": "1111"},
    {"nome": "Bruno", "fone": "2222"},
    {"nome": "Carla", "fone": "3333"},
]

with open("contatos.json", "w", encoding="utf-8") as arquivo:
    json.dump(contatos_l3, arquivo, ensure_ascii=False, indent=2)

with open("contatos.json", "r", encoding="utf-8") as arquivo:
    dados_contatos_l3 = json.load(arquivo)

for contato_l3 in dados_contatos_l3:
    print(contato_l3["nome"])

with open("alunos.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["nome", "nota"])
    escritor.writerow(["Ana", 8.5])
    escritor.writerow(["Bruno", 6.0])

# =========================
# Licao 04
# =========================
arr_l4 = np.array([4, 8, 15, 16, 23])
print("Menor:", np.min(arr_l4))
print("x2:", arr_l4 * 2)
print("Desvio padrao:", np.std(arr_l4))

# =========================
# Licao 05
# =========================
df_l5 = pd.DataFrame({"nome": ["Ana", "Bruno", "Carla"], "nota": [8.5, 5.0, 9.0]})
df_l5["turma"] = "A"
print(df_l5[df_l5["nota"] < 6])
df_l5.to_csv("alunos_pandas.csv", index=False)

# =========================
# Licao 06
# =========================
meses_l6 = ["Jan", "Fev", "Mar", "Abr"]
vendas_l6 = [100, 140, 120, 160]
plt.bar(meses_l6, vendas_l6)
plt.title("Vendas por mes - barras")
plt.show()

# =========================
# Licao 07
# =========================
con_l7 = sqlite3.connect("escola.db")
cur_l7 = con_l7.cursor()
cur_l7.execute("CREATE TABLE IF NOT EXISTS clientes (id INTEGER PRIMARY KEY, nome TEXT, email TEXT)")
cur_l7.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", ("Ana", "ana@email.com"))
cur_l7.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", ("Bruno", "bruno@email.com"))
con_l7.commit()

cur_l7.execute("SELECT id, nome, email FROM clientes ORDER BY nome")
for linha_l7 in cur_l7.fetchall():
    print(linha_l7)
con_l7.close()

# =========================
# Licao 08
# =========================
logging.basicConfig(filename="app_bibliotecas.log", level=logging.INFO)
logging.error("Exemplo de erro registrado")

cfg_l8 = configparser.ConfigParser()
cfg_l8["DATABASE"] = {"host": "localhost", "porta": "5432"}
with open("config_exemplo.ini", "w", encoding="utf-8") as arquivo:
    cfg_l8.write(arquivo)

cfg_lido_l8 = configparser.ConfigParser()
cfg_lido_l8.read("config_exemplo.ini", encoding="utf-8")
print("DB host:", cfg_lido_l8["DATABASE"]["host"])
print("DB porta:", cfg_lido_l8["DATABASE"]["porta"])

# =========================
# Licao 09
# =========================
# Dica: argparse normalmente e testado pela linha de comando.
print("Listando arquivos da pasta atual via subprocess:")
cmd_l9 = ["cmd", "/c", "dir"] if os.name == "nt" else ["ls"]
try:
    resultado_l9 = subprocess.run(cmd_l9, capture_output=True, text=True, check=True)
    print(resultado_l9.stdout[:500])
except subprocess.CalledProcessError as erro_l9:
    print("Falha no comando externo:", erro_l9)

# =========================
# Licao 10
# =========================
df_vendas_l10 = pd.DataFrame(
    {
        "mes": ["Jan", "Fev", "Mar", "Abr"],
        "valor": [100, 140, 120, 160],
    }
)

df_vendas_l10.to_csv("vendas.csv", index=False)

df_lido_l10 = pd.read_csv("vendas.csv")
total_l10 = float(df_lido_l10["valor"].sum())
media_l10 = float(df_lido_l10["valor"].mean())

print("Total vendas:", total_l10)
print("Media vendas:", media_l10)

plt.plot(df_lido_l10["mes"], df_lido_l10["valor"], marker="o")
plt.title("Vendas")
plt.show()

resumo_l10 = {"total": total_l10, "media": media_l10}
with open("resumo_vendas.json", "w", encoding="utf-8") as arquivo:
    json.dump(resumo_l10, arquivo, ensure_ascii=False, indent=2)
