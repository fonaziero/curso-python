# Modulo Bibliotecas - Licao 2: requests e API
# Objetivo: fazer requisicoes HTTP simples.

import requests

url = "https://jsonplaceholder.typicode.com/users/1"
resposta = requests.get(url, timeout=10)

print("Status:", resposta.status_code)

if resposta.status_code == 200:
    dados = resposta.json()
    print("Nome:", dados["name"])
    print("Email:", dados["email"])
else:
    print("Falha ao consultar API")

# CONCEITOS PRATICADOS: requests, HTTP GET, JSON de API
# EXERCICIOS
# 1) Consulte o usuario 2 e mostre nome e telefone.
# 2) Consulte /posts/1 e mostre titulo.
# 3) Trate erro de conexao com try/except.
