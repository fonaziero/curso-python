# Modulo Cybersecurity - Licao 6: Requests com timeout e TLS
# Objetivo: fazer chamadas HTTP com timeout e tratamento de erro de forma segura.

import requests

# CONCEITOS PRATICADOS: timeout, tratamento de excecao HTTP, verificacao TLS padrao no requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    resposta = requests.get(url, timeout=8)
    resposta.raise_for_status()
    print("Status:", resposta.status_code)
    print("Titulo:", resposta.json()["title"])
except requests.RequestException as erro:
    print("Falha na requisicao:", erro)

# Nota: o requests verifica certificado TLS por padrao em URLs HTTPS.

# EXERCICIOS
# 1) Consulte outro endpoint e mostre 2 campos.
# 2) Trate timeout separadamente.
# 3) Registre erro em arquivo de log.
