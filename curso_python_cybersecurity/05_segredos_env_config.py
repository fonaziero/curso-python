# Modulo Cybersecurity - Licao 5: Segredos e variaveis de ambiente
# Objetivo: evitar senha/token hardcoded no codigo.

import os

# CONCEITOS PRATICADOS: variavel de ambiente, segredo fora do codigo, fallback seguro

api_key = os.getenv("API_KEY")

if api_key:
    print("API_KEY carregada da variavel de ambiente.")
else:
    print("API_KEY nao definida. Configure antes de usar em producao.")

# EXERCICIOS
# 1) Crie variavel DB_USER no ambiente e leia no script.
# 2) Leia DB_PASS com os.getenv e valide se existe.
# 3) Nao imprima senha completa; mostre apenas tamanho.
