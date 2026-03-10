# Modulo Bibliotecas - Licao 3: json e csv
# Objetivo: salvar e ler dados em formatos comuns.

import json
import csv

pessoa = {"nome": "Ana", "idade": 25}

with open("pessoa.json", "w", encoding="utf-8") as arquivo:
    json.dump(pessoa, arquivo, ensure_ascii=False, indent=2)

with open("pessoa.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

print("JSON lido:", dados)

with open("produtos.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["nome", "preco"])
    escritor.writerow(["Mouse", 89.9])
    escritor.writerow(["Teclado", 120.0])

print("Arquivo CSV criado.")

# CONCEITOS PRATICADOS: json, csv, leitura e escrita de arquivos
# EXERCICIOS
# 1) Crie um JSON com 3 contatos.
# 2) Leia o JSON e mostre so os nomes.
# 3) Crie um CSV de alunos com nome e nota.
